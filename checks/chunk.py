"""Split a plain-text novel into numbered chunks of about N words at paragraph breaks.
Usage: python3 -I chunk.py <book.txt> <outdir> [words_per_chunk]"""
import os
import re
import sys

src, outdir = sys.argv[1], sys.argv[2]
target = int(sys.argv[3]) if len(sys.argv) > 3 else 22000
os.makedirs(outdir, exist_ok=True)
text = open(src, encoding="utf-8").read()
paras = [p for p in re.split(r"\n\s*\n", text)
         if p.strip() and not re.fullmatch(r"\s*([0-9]+|[ivxlc]+)\s*", p)]
chunks, cur, n = [], [], 0
for p in paras:
    w = len(p.split())
    if n + w > target and cur:
        chunks.append("\n\n".join(cur))
        cur, n = [], 0
    cur.append(p)
    n += w
if cur:
    chunks.append("\n\n".join(cur))
total = len(chunks)
for i, c in enumerate(chunks, 1):
    path = os.path.join(outdir, f"part-{i:02d}-of-{total:02d}.txt")
    open(path, "w", encoding="utf-8").write(c)
    print(path, len(c.split()), "words")
