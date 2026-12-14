"""Sentence and paragraph statistics for a plain-text novel.
Usage: python3 -I prose_stats.py <book.txt>
Prints a Markdown block. Stdlib only."""
import re
import statistics as st
import sys

text = open(sys.argv[1], encoding="utf-8").read()
paras = [p.strip() for p in re.split(r"\n\s*\n", text)
         if p.strip() and not re.fullmatch(r"\s*([0-9]+|[ivxlc]+)\s*", p)]
text = "\n\n".join(paras)
words = text.split()

# sentences: split on . ! ? followed by space/quote/newline; keep it simple
sent_re = re.compile(r"(?:(?<=[.!?…])|(?<=[.!?…][\"'”’)\]]))\s+(?=[\"'“‘(\[]?[A-Z0-9])")
sents = []
for p in paras:
    for s in sent_re.split(p):
        s = s.strip()
        if s:
            sents.append(s)
slens = [len(s.split()) for s in sents]
plens = [len(p.split()) for p in paras]

quote_chars = text.count("“") + text.count('"') // 2 if "“" in text else text.count('"') // 2
dialogue_paras = [p for p in paras if re.match(r"^[\"“‘']", p)]
dialogue_words = sum(len(p.split()) for p in dialogue_paras)

one_word = sum(1 for n in slens if n <= 3)
short = sum(1 for n in slens if n <= 8)
long_ = sum(1 for n in slens if n >= 30)
vlong = sum(1 for n in slens if n >= 50)
frag = sum(1 for s in sents if not re.search(r"\b(is|are|was|were|be|been|has|have|had|do|does|did|[a-z]+ed|[a-z]+s)\b", s))

# a short sentence (<=8) directly after a long one (>=25)
turns = sum(1 for a, b in zip(slens, slens[1:]) if a >= 25 and b <= 8)

# person / tense rough proxies
first = len(re.findall(r"\b(I|me|my|mine|we|our|us)\b", text))
third = len(re.findall(r"\b(he|she|his|her|him|they|their|them)\b", text))
present = len(re.findall(r"\b(is|are|am|says|doesn't|don't|isn't|aren't)\b", text))
past = len(re.findall(r"\b(was|were|said|didn't|wasn't|weren't|had)\b", text))

def pct(a, b):
    return f"{100*a/b:.1f}%" if b else "n/a"

print(f"- words: {len(words):,}")
print(f"- paragraphs: {len(paras):,}; median words per paragraph {int(st.median(plens))}, mean {st.mean(plens):.1f}; paragraphs of one sentence: {pct(sum(1 for p in paras if len(sent_re.split(p))==1), len(paras))}")
print(f"- sentences: {len(sents):,}; mean length {st.mean(slens):.1f} words, median {int(st.median(slens))}, longest {max(slens)}")
print(f"- sentences of 3 words or fewer: {pct(one_word, len(sents))}; of 8 or fewer: {pct(short, len(sents))}; of 30 or more: {pct(long_, len(sents))}; of 50 or more: {pct(vlong, len(sents))}")
print(f"- short sentence (<=8) straight after a long one (>=25): {turns:,} times, {pct(turns, len(sents))} of sentences")
print(f"- paragraphs that open with a quotation mark: {pct(len(dialogue_paras), len(paras))}; words inside them: {pct(dialogue_words, len(words))}")
print(f"- first-person pronouns {first:,} vs third-person {third:,}; present-tense markers {present:,} vs past {past:,}")
print(f"- semicolons {text.count(';'):,}; colons {text.count(':'):,}; dashes {text.count('—')+text.count(' - '):,}; exclamation marks {text.count('!'):,}; question marks {text.count('?'):,}; ellipses {text.count('…')+text.count('...'):,}")
print(f"- italics or emphasis cannot be seen in plain text")
