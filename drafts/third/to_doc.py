"""Build a Docs batchUpdate that loads the third draft into the empty
'Third draft' tab of Oliveppu_C_V1. Used once for the first load; after
that, approved paragraphs are appended one at a time."""
import json, os, sys

TAB = "t.q2i8vwbkuxc5"
D = os.path.dirname(os.path.abspath(__file__))
FILES = ["00-prologue.md", "01-shelby.md"]
PART_BEFORE = {"01-shelby.md": "PART ONE: THE PRICE OF A ROAD"}

paras = []  # (text, style)
for f in FILES:
    if f in PART_BEFORE:
        paras.append((PART_BEFORE[f], "HEADING_1"))
    for block in open(os.path.join(D, f), encoding="utf-8").read().strip().split("\n\n"):
        b = block.strip()
        if b == "OLIVEPPU":
            paras.append((b, "TITLE"))
        elif b == "PROLOGUE":
            paras.append((b, "HEADING_1"))
        elif b == "Marayoor, 1977":
            paras.append((b, "SUBTITLE"))
        elif b.isdigit():
            paras.append((b, "HEADING_2"))
        else:
            paras.append((b, "NORMAL_TEXT"))

def u16(s):
    return len(s.encode("utf-16-le")) // 2

text = "\n".join(p for p, _ in paras)
reqs = [{"insertText": {"text": text, "location": {"index": 1, "tabId": TAB}}}]
total = u16(text)
reqs.append({"updateTextStyle": {"range": {"startIndex": 1, "endIndex": 1 + total, "tabId": TAB},
             "textStyle": {"weightedFontFamily": {"fontFamily": "Georgia"}, "fontSize": {"magnitude": 12, "unit": "PT"}},
             "fields": "weightedFontFamily,fontSize"}})
reqs.append({"updateParagraphStyle": {"range": {"startIndex": 1, "endIndex": 1 + total, "tabId": TAB},
             "paragraphStyle": {"lineSpacing": 130, "spaceBelow": {"magnitude": 10, "unit": "PT"}},
             "fields": "lineSpacing,spaceBelow"}})
pos = 1
for p, style in paras:
    n = u16(p)
    if style != "NORMAL_TEXT":
        reqs.append({"updateParagraphStyle": {"range": {"startIndex": pos, "endIndex": pos + n, "tabId": TAB},
                     "paragraphStyle": {"namedStyleType": style, "alignment": "CENTER" if style in ("TITLE", "SUBTITLE", "HEADING_2") else "START"},
                     "fields": "namedStyleType,alignment"}})
    pos += n + 1
json.dump(reqs, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(paras), "paragraphs", total, "utf16", len(reqs), "requests")
