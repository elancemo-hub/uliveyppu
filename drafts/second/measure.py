#!/usr/bin/env python3
"""Measure a second-draft chapter against the merged story.

Usage: python3 -I drafts/second/measure.py drafts/second/07-shelby.md [...]

Speech (anything inside ‘…’, '…' or "…") is stripped out before the
narration is split into sentences, because the spoken lines are canon and
carry over. Then: how many narration sentences (four words or more) are
identical, case and punctuation ignored, to a narration sentence of
research/story/merged-version-16dec.md; and how many spoken spans are
identical to a spoken span there.
"""
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
MERGED = os.path.join(HERE, "..", "..", "research", "story", "merged-version-16dec.md")
# A ’ between two letters (that’s, he’ll) is an apostrophe, not a closing quote.
QUOTE = re.compile(r"‘(?:[^’]|(?<=[A-Za-z])’(?=[A-Za-z]))*’|“[^”]*”|\"[^\"]*\"|(?<![A-Za-z])'(?:[^'\n]|(?<=[A-Za-z])'(?=[A-Za-z]))*'(?![A-Za-z])")


def split(t):
    t = t.replace("\n", " ")
    parts = re.split(r"(?<=[.!?…])\s+(?=[A-Z])", t)
    return [re.sub(r"\s+", " ", p).strip() for p in parts if len(p.split()) >= 4]


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower())


def parts(t):
    speech = [norm(q) for q in QUOTE.findall(t) if len(q.split()) >= 3]
    narr = split(QUOTE.sub(" ", t))
    return speech, narr


def main(paths):
    m_speech, m_narr = parts(open(MERGED, encoding="utf-8").read())
    m_speech, m_narr = set(m_speech), set(norm(s) for s in m_narr)
    for p in paths:
        t = open(p, encoding="utf-8").read()
        speech, narr = parts(t)
        same_n = sum(1 for s in narr if norm(s) in m_narr)
        same_s = sum(1 for s in speech if s in m_speech)
        print(f"{os.path.basename(p)}: {len(t.split())} words; narration {len(narr)} sentences, "
              f"identical {same_n} ({100*same_n//max(1,len(narr))}%); speech {len(speech)} spans, identical {same_s}")


if __name__ == "__main__":
    main(sys.argv[1:])
