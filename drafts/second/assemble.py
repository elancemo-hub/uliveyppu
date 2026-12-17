#!/usr/bin/env python3
"""Join the second-draft chapter files into one text, in reading order.

Usage: python3 -I drafts/second/assemble.py > drafts/second/oliveppu-second-draft.md

Split chapters (06a/06b, 21a/21b) are joined under one number with a scene
break between the halves; the second half's own number line is dropped.
"""
import os, re, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = {1: "PART ONE: THE PRICE OF A ROAD", 11: "PART TWO: TWO DAYS",
         14: "PART THREE: AT SEA", 21: "PART FOUR: THE EVE",
         24: "PART FIVE: THE HOUSE NEXT DOOR"}


def key(p):
    m = re.match(r"(\d+)([ab]?)-", os.path.basename(p))
    return (int(m.group(1)), m.group(2))


def main():
    files = sorted(glob.glob(os.path.join(HERE, "[0-9][0-9]*-*.md")), key=key)
    out = ["OLIVEPPU", ""]
    last = None
    for p in files:
        n, half = key(p)
        text = open(p, encoding="utf-8").read().strip()
        text = re.sub(r"(?m)^PART [A-Z]+:[^\n]*\n?", "", text).strip()
        lines = text.split("\n")
        if re.fullmatch(r"\d+", lines[0].strip()):
            body = "\n".join(lines[1:]).strip()
        else:
            body = text
        if n == 0:
            body = re.sub(r"^OLIVEPPU\s*\n+", "", body)
            if not body.startswith("PROLOGUE"):
                body = "PROLOGUE\n\n" + body
            out += [body, ""]
            continue
        if n in PARTS and half in ("", "a"):
            out += ["", PARTS[n], ""]
        if half == "b" and last == (n, "a"):
            out += ["", "*", "", body, ""]
        else:
            out += [str(n), "", body, ""]
        last = (n, half)
    sys.stdout.write("\n".join(out).rstrip() + "\n")


if __name__ == "__main__":
    main()
