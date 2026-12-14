"""EPUB to plain text, spine order, paragraphs separated by blank lines.
Usage: python3 -I epub2txt.py <in.epub> <out.txt>
Stdlib only."""
import re
import sys
import zipfile
import posixpath
from html.parser import HTMLParser
from xml.etree import ElementTree as ET

BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "blockquote",
         "br", "tr", "section", "article", "aside", "header", "footer", "hr"}
SKIP = {"script", "style", "head", "title"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.out.append("\n\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.out.append("\n\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def main(src, dst):
    z = zipfile.ZipFile(src)
    ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
    cont = ET.fromstring(z.read("META-INF/container.xml"))
    opf_path = cont.find(".//c:rootfile", ns).get("full-path")
    opf = ET.fromstring(z.read(opf_path))
    base = posixpath.dirname(opf_path)
    tag = lambda e: e.tag.split("}")[-1]
    manifest = {}
    for item in opf.iter():
        if tag(item) == "item":
            manifest[item.get("id")] = (item.get("href"), item.get("media-type", ""))
    order = [it.get("idref") for it in opf.iter() if tag(it) == "itemref"]
    parts = []
    for idref in order:
        href, mt = manifest.get(idref, (None, ""))
        if not href or ("html" not in mt and "xml" not in mt):
            continue
        path = posixpath.normpath(posixpath.join(base, href)) if base else href
        try:
            raw = z.read(path).decode("utf-8", errors="replace")
        except KeyError:
            continue
        p = Text()
        p.feed(raw)
        txt = "".join(p.out)
        txt = re.sub(r"[ \t ]+", " ", txt)
        txt = re.sub(r" *\n *", "\n", txt)
        txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
        if txt:
            parts.append(txt)
    text = "\n\n".join(parts)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    print(dst, len(text.split()), "words")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
