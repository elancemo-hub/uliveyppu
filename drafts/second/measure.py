#!/usr/bin/env python3
"""Measure a second-draft chapter against the merged story.

Usage: python3 -I drafts/second/measure.py drafts/second/07-shelby.md [...]

Prints words, sentences, and how many narration sentences are identical
(case and punctuation ignored) to a sentence of
research/story/merged-version-16dec.md. Spoken lines (starting with a
quotation mark) are counted apart, because they are canon and carry over.
"""
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
MERGED = os.path.join(HERE, "..", "..", "research", "story", "merged-version-16dec.md")


def sents(t):
    t = t.replace("\n", " ")
    parts = re.split(r"(?<=[.!?…])\s+(?=[A-Z‘“'\"])", t)
    return [re.sub(r"\s+", " ", p).strip() for p in parts if len(p.split()) >= 4]


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower())


def main(paths):
    ms = set(norm(s) for s in sents(open(MERGED, encoding="utf-8").read()))
    for p in paths:
        t = open(p, encoding="utf-8").read()
        ss = sents(t)
        same = [s for s in ss if norm(s) in ms]
        spoken = [s for s in same if s[0] in "‘\"'“"]
        narr = len(same) - len(spoken)
        print(f"{os.path.basename(p)}: {len(t.split())} words, {len(ss)} sentences, "
              f"narration identical {narr} ({100*narr//max(1,len(ss))}%), spoken identical {len(spoken)}")


if __name__ == "__main__":
    main(sys.argv[1:])
