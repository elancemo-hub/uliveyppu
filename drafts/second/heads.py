#!/usr/bin/env python3
"""Narration rhythm per head, speech stripped, so the voices can be compared.

Usage: python3 -I drafts/second/heads.py
Groups the chapter files by the head in their file name and prints, for the
narration alone: words, median and mean sentence length, share of sentences
of eight words or fewer, share of forty or more, "and" chains (three or more
" and " in one sentence) per hundred sentences, "the way" similes, "as if".
"""
import os, re, glob, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import QUOTE, split  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    heads = {}
    for p in sorted(glob.glob(os.path.join(HERE, "[0-9][0-9]*-*.md"))):
        head = re.match(r"\d+[ab]?-(\w+)\.md", os.path.basename(p)).group(1)
        heads.setdefault(head, []).append(open(p, encoding="utf-8").read())
    print(f"{'head':10}{'words':>7}{'median':>7}{'mean':>6}{'<=8':>6}{'>=40':>6}{'chains':>7}{'the way':>8}{'as if':>6}")
    for head, texts in heads.items():
        narr = []
        for t in texts:
            narr += split(QUOTE.sub(" ", t))
        lens = [len(s.split()) for s in narr]
        if not lens:
            continue
        chains = sum(1 for s in narr if s.count(" and ") >= 3)
        joined = " ".join(narr)
        print(f"{head:10}{sum(lens):>7}{statistics.median(lens):>7.0f}{statistics.mean(lens):>6.1f}"
              f"{100*sum(1 for l in lens if l<=8)/len(lens):>5.0f}%{100*sum(1 for l in lens if l>=40)/len(lens):>5.0f}%"
              f"{100*chains/len(lens):>7.1f}{len(re.findall(r'\bthe way\b', joined)):>8}{len(re.findall(r'\bas if\b', joined)):>6}")


if __name__ == "__main__":
    main()
