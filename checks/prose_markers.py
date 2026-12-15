"""Prose markers for a plain-text novel: sentence rhythm, openings,
clause habits, paragraph endings, set-piece patterns, repeated phrases.
Usage: python3 -I prose_markers.py <book.txt> [--json]
Prints a Markdown block headed by the file name. Stdlib only.
Every rate is per 10,000 words unless the label says otherwise.
Sentence and paragraph segmentation is copied from prose_stats.py."""
import json
import os
import re
import statistics as st
import sys
from collections import Counter

# ---------------------------------------------------------------- segmentation
# Paragraphs: blank-line separated; bare page or chapter numerals dropped.
PARA_SPLIT = re.compile(r"\n\s*\n")
NUMERAL_PARA = re.compile(r"\s*([0-9]+|[ivxlc]+)\s*")
# Sentences: split on . ! ? … (optionally followed by a closing quote or
# bracket) then whitespace then an opening quote/bracket or capital/digit.
SENT_RE = re.compile(
    r"(?:(?<=[.!?…])|(?<=[.!?…][\"'”’)\]]))\s+(?=[\"'“‘(\[]?[A-Z0-9])")

# ---------------------------------------------------------------- word lists
PRONOUNS = {"he", "she", "it", "they", "i", "we", "you"}
ARTICLES = {"the", "a"}
SUBORDINATORS = {"when", "as", "because", "after", "although", "while", "if",
                 "before", "since"}
# -ing openers: common nouns and short verbs in -ing that are not participles.
NOT_PARTICIPLE = {"thing", "nothing", "something", "anything", "everything",
                  "morning", "evening", "during", "king", "ring", "sing",
                  "bring", "wing", "spring", "string", "thing"}
EMOTION = ("felt feel feeling sad sadness afraid fear happy happiness anger "
           "angry love loved grief shame ashamed lonely loneliness relief hope "
           "hopeless guilt guilty").split()
WEATHER = "light shadow shadows rain sun sunlight dark darkness wind cloud clouds sky".split()
STOP = set("""the a an and of to in on at for with was were is are be been had
has have he she it they his her their him them that this there as by from or
not but so if then than when what which who i you we my your our me us did do
does would could should said out up down into over""".split())

# ---------------------------------------------------------------- regexes
# Between-word gap that does not cross a sentence end.
GAP = r"[^\w.!?]+"
# Emotion word anywhere, as a whole word.
EMOTION_RE = re.compile(r"\b(" + "|".join(EMOTION) + r")\b", re.I)
# "not"/"n't" then up to eight words then "but": the small negation-turn.
NOT_BUT_RE = re.compile(
    r"(?:\bnot|n't)\b(?:" + GAP + r"\w+){0,8}" + GAP + r"but\b", re.I)
# Whole-text not-X-but-Y: (not|n't|never) ... (but|rather) within eight words.
# Proxy for the antithesis move, the sentence that corrects itself.
NOT_X_BUT_Y_RE = re.compile(
    r"(?:\bnot|n't|\bnever)\b(?:" + GAP + r"\w+){0,8}" + GAP +
    r"(?:but|rather)\b", re.I)
# Lists of three: "word, word(,) and word". Conservative; misses lists of
# phrases longer than one word. Proxy for the triadic cadence.
LIST3_RE = re.compile(r"\b\w+, \w+,? and \w+\b")
# Participial clause proxy: comma, space, word in -ing ("..., turning away").
PARTICIPLE_RE = re.compile(r", (\w+ing)\b")
# Nominalisation proxy: abstract-noun suffixes. Catches "moment", "city",
# "fence" too, so it is a ceiling, not a count of true nominalisations.
NOMINAL_RE = re.compile(r"\b\w{3,}(?:tion|sion|ment|ness|ity|ance|ence)s?\b", re.I)
# Weather-light similes: a weather or light word within six words of
# "like" or "as", either order. "as" is noisy ("as the light faded"), so
# the like-only figure is also given.
WEATHER_ALT = r"\b(?:" + "|".join(WEATHER) + r")\b"
SIMILE_AFTER = re.compile(
    WEATHER_ALT + r"(?:" + GAP + r"\w+){0,5}" + GAP + r"(like|as)\b", re.I)
SIMILE_BEFORE = re.compile(
    r"\b(like|as)\b(?:" + GAP + r"\w+){0,5}" + GAP + WEATHER_ALT, re.I)
# A paragraph that opens with a quotation mark is taken as speech.
QUOTE_OPEN_RE = re.compile(r"^[\"“‘']")
# First word of a sentence, with any leading quote or bracket stripped.
FIRST_WORD_RE = re.compile(r"^[\"'“‘(\[]*([^\W\d_][\w'’-]*)")
# A word, with an internal apostrophe allowed; accented letters kept.
TOKEN_RE = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")


def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "n/a"


def per10k(n, words):
    return 10000 * n / words if words else 0.0


def measure(path):
    text = open(path, encoding="utf-8").read()
    paras = [p.strip() for p in PARA_SPLIT.split(text)
             if p.strip() and not NUMERAL_PARA.fullmatch(p)]
    text = "\n\n".join(paras)
    words = text.split()
    nwords = len(words)

    para_sents = []
    for p in paras:
        ss = [s.strip() for s in SENT_RE.split(p) if s.strip()]
        para_sents.append(ss)
    sents = [s for ss in para_sents for s in ss]
    slens = [len(s.split()) for s in sents]
    nsent = len(sents)
    d = {"file": os.path.basename(path), "words": nwords, "sentences": nsent,
         "paragraphs": len(paras)}

    # 1. sentence length
    mean = st.mean(slens)
    d["mean"] = mean
    d["median"] = st.median(slens)
    d["share_le8"] = sum(1 for n in slens if n <= 8) / nsent
    d["share_ge30"] = sum(1 for n in slens if n >= 30) / nsent
    d["cv"] = st.pstdev(slens) / mean

    # 2. rolling median, windows of 20; runs of 6..20-word sentences
    W = 20
    if nsent >= W:
        meds = [st.median(slens[i:i + W]) for i in range(nsent - W + 1)]
        d["roll_min"], d["roll_max"] = min(meds), max(meds)
    else:
        d["roll_min"] = d["roll_max"] = d["median"]
    runs = []
    start = None
    for i, n in enumerate(slens + [0]):
        if 6 <= n <= 20:
            if start is None:
                start = i
        elif start is not None:
            runs.append((i - start, start))
            start = None
    runs.sort(reverse=True)
    d["runs"] = [(length, " ".join(sents[s].split()[:6]))
                 for length, s in runs[:3]]

    # 3. openings
    firsts = []
    for s in sents:
        m = FIRST_WORD_RE.match(s)
        firsts.append(m.group(1).lower() if m else "")
    fc = Counter(f for f in firsts if f)
    d["top_first"] = fc.most_common(10)
    d["open_pronoun"] = sum(1 for f in firsts if f in PRONOUNS) / nsent
    d["open_article"] = sum(1 for f in firsts if f in ARTICLES) / nsent
    d["open_ing"] = sum(1 for f in firsts if f.endswith("ing")
                        and len(f) > 4 and f not in NOT_PARTICIPLE) / nsent
    d["open_sub"] = sum(1 for f in firsts if f in SUBORDINATORS) / nsent

    # 4. clause proxies
    d["participle_rate"] = per10k(len(PARTICIPLE_RE.findall(text)), nwords)
    d["nominal_rate"] = per10k(len(NOMINAL_RE.findall(text)), nwords)

    # 5. paragraph endings
    lasts = [ss[-1] for ss in para_sents if ss]
    npara = len(lasts)
    d["end_le8"] = sum(1 for s in lasts if len(s.split()) <= 8) / npara
    d["end_emotion"] = sum(1 for s in lasts if EMOTION_RE.search(s)) / npara
    d["end_notbut"] = sum(1 for s in lasts if NOT_BUT_RE.search(s)) / npara

    # 6. whole-text rates
    d["notbut_rate"] = per10k(len(NOT_X_BUT_Y_RE.findall(text)), nwords)
    d["list3_rate"] = per10k(len(LIST3_RE.findall(text)), nwords)
    sim_after = SIMILE_AFTER.findall(text)
    sim_before = SIMILE_BEFORE.findall(text)
    d["simile_rate"] = per10k(len(sim_after) + len(sim_before), nwords)
    d["simile_like_rate"] = per10k(
        sum(1 for m in sim_after if m.lower() == "like")
        + sum(1 for m in sim_before if m.lower() == "like"), nwords)

    speech = [p for p in paras if QUOTE_OPEN_RE.match(p)]
    narr = [p for p in paras if not QUOTE_OPEN_RE.match(p)]
    sp_words = sum(len(p.split()) for p in speech)
    na_words = sum(len(p.split()) for p in narr)
    d["speech_para_share"] = len(speech) / len(paras)
    # Tenths of the book with no speech paragraph at all: a book that
    # switches quotation marks on and off shows up here.
    n = len(paras)
    bounds = [(n * k // 10, n * (k + 1) // 10) for k in range(10)]
    tenth_shares = [
        sum(1 for p in paras[a:b] if QUOTE_OPEN_RE.match(p)) / max(1, b - a)
        for a, b in bounds]
    d["tenth_shares"] = tenth_shares
    # A tenth with under a fifth of the book's overall speech share is
    # taken as a stretch where the author has turned the marks off.
    d["empty_tenths"] = sum(
        1 for s in tenth_shares if s < 0.2 * (len(speech) / n))
    d["emotion_total_rate"] = per10k(len(EMOTION_RE.findall(text)), nwords)
    if d["speech_para_share"] < 0.03:
        d["speech_measurable"] = False
        d["emotion_narr_rate"] = d["emotion_total_rate"]
        d["emotion_speech_rate"] = None
    else:
        d["speech_measurable"] = True
        d["emotion_narr_rate"] = per10k(
            sum(len(EMOTION_RE.findall(p)) for p in narr), na_words)
        d["emotion_speech_rate"] = per10k(
            sum(len(EMOTION_RE.findall(p)) for p in speech), sp_words)

    # 7. repeated 4-grams, within sentences, dropping all-stopword runs
    grams = Counter()
    for s in sents:
        toks = TOKEN_RE.findall(s.lower().replace("’", "'"))
        for i in range(len(toks) - 3):
            g = toks[i:i + 4]
            if all(t in STOP for t in g):
                continue
            grams[" ".join(g)] += 1
    d["top_4grams"] = grams.most_common(15)
    return d


def render(d):
    out = []
    w = d["words"]
    out.append(f"## {d['file']}")
    out.append(f"- words {w:,}; sentences {d['sentences']:,}; paragraphs {d['paragraphs']:,}")
    out.append("")
    out.append("**1. Sentence length**")
    out.append(f"- mean {d['mean']:.1f}, median {d['median']:.0f}; "
               f"sentences of 8 words or fewer {pct(d['share_le8'], 1)}, "
               f"of 30 or more {pct(d['share_ge30'], 1)}; "
               f"coefficient of variation {d['cv']:.2f}")
    out.append("")
    out.append("**2. Rolling median (windows of 20 sentences)**")
    out.append(f"- lowest window median {d['roll_min']:.0f}, highest {d['roll_max']:.0f}")
    out.append("- longest runs of consecutive sentences all 6 to 20 words:")
    for length, opening in d["runs"]:
        out.append(f"  - {length} sentences, from \"{opening}…\"")
    out.append("")
    out.append("**3. Sentence openings**")
    out.append("- ten most frequent first words: " + ", ".join(
        f"{wd} {n:,}" for wd, n in d["top_first"]))
    out.append(f"- open with a pronoun {pct(d['open_pronoun'], 1)}; with The/A "
               f"{pct(d['open_article'], 1)}; with an -ing word {pct(d['open_ing'], 1)}; "
               f"with a subordinator {pct(d['open_sub'], 1)}")
    out.append("")
    out.append("**4. Clause proxies (per 10,000 words)**")
    out.append(f"- participial clause proxy (comma + -ing word) {d['participle_rate']:.1f}; "
               f"nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) {d['nominal_rate']:.1f}")
    out.append("")
    out.append("**5. Paragraph endings**")
    out.append(f"- last sentence of 8 words or fewer {pct(d['end_le8'], 1)}; "
               f"last sentence with an emotion word {pct(d['end_emotion'], 1)}; "
               f"last sentence with not/n't then but within eight words {pct(d['end_notbut'], 1)}")
    out.append("")
    out.append("**6. Whole-text rates (per 10,000 words)**")
    out.append(f"- not-X-but-Y {d['notbut_rate']:.1f}; lists of three {d['list3_rate']:.1f}; "
               f"weather-light similes {d['simile_rate']:.1f} "
               f"(with \"like\" only {d['simile_like_rate']:.1f})")
    if d["speech_measurable"]:
        note = ""
        if d["empty_tenths"]:
            note = (f"; quotation marks near-absent in {d['empty_tenths']} of 10 "
                    f"tenths of the book, so some speech is counted as narration")
        out.append(f"- emotion words in narration {d['emotion_narr_rate']:.1f}, "
                   f"inside quoted speech {d['emotion_speech_rate']:.1f} "
                   f"(speech paragraphs {pct(d['speech_para_share'], 1)} of paragraphs{note})")
    else:
        out.append(f"- emotion words overall {d['emotion_total_rate']:.1f}; "
                   f"narration against speech cannot be measured: only "
                   f"{pct(d['speech_para_share'], 1)} of paragraphs open with a quotation mark")
    out.append("")
    out.append("**7. Most repeated 4-word sequences**")
    out.append("- " + "; ".join(f"\"{g}\" {n}" for g, n in d["top_4grams"]))
    return "\n".join(out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    d = measure(args[0])
    if "--json" in sys.argv:
        print(json.dumps(d))
    else:
        print(render(d))
