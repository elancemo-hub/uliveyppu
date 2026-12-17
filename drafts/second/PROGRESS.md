# Second draft: progress

Mo, 17 December 2026: "yes, can you complete the full draft?" after the
three test chapters. Rules for every chapter are in
`../../voice/voices/README.md` (with the outside reader's two notes),
the head's sheet in `../../voice/voices/`, and `../../voice/charter.md`.
The story is `../../research/story/merged-version-16dec.md`; the map is
`../../research/story/birds-eye.md`.

How a chapter is written: the events, their order, the sums and the
spoken lines come from the merged text and are canon. The narration is
written new, from inside the head, in that head's cadence and lexicon,
with the joke in a mouth and no rule-making sentence. Then it is measured
with `measure.py` against the merged text (speech stripped first, so the
figure is narration alone); narration identical to the merged text should
be under a tenth of the chapter's sentences. `assemble.py` joins the files
in reading order into `oliveppu-second-draft.md`; `heads.py` prints the
narration rhythm head by head.

File names: `NN-head.md`. Where the merged chapter has two heads the file
is split: `06a-shelby.md`, `06b-theresa.md`; `21a-chorus.md`,
`21b-anu.md`.

## The full draft, 17 December

All twenty-nine chapters written, 81,201 words with the prologue. Written
by one writer per head (Shelby in two halves, Bastin, Arun, Anu, Theresa
with the chorus and Biju, Bombay with Merlin), each from the sheets, then
a cut pass on the "the way X does Y" simile (one per chapter at most) and
on the four phrases that recurred across the whole draft ("and looked at
the", "did not look at", "the size of a", "for a long time": at most once a
chapter now). In the Google Doc "Oliveppu_C_V3".

| Ch | Head(s) | File | Words | Narration identical |
|---|---|---|---|---|
| P | Bastin at five | 00-prologue.md | 735 | Mo's own, kept |
| 1 | Shelby | 01-shelby.md | 3,975 | 5% |
| 2 | Bastin | 02-bastin.md | 4,058 | 2% |
| 3 | Arun | 03-arun.md | 2,485 | 5% |
| 4 | Arun | 04-arun.md | 2,168 | 2% |
| 5 | Kayal | 05-kayal.md | 2,060 | 12% (the show's lines and the clinic's rate card) |
| 6 | Shelby; Theresa | 06a-shelby.md, 06b-theresa.md | 1,402; 1,376 | 1%; 7% |
| 7 | Shelby | 07-shelby.md | 2,574 | 3% |
| 8 | Shelby | 08-shelby.md | 1,869 | 2% |
| 9 | Bastin | 09-bastin.md | 1,989 | 1% |
| 10 | Shelby | 10-shelby.md | 1,843 | 0% |
| 11 | Shelby | 11-shelby.md | 3,410 | 3% |
| 12 | Theresa | 12-theresa.md | 3,713 | 0% |
| 13 | Anu | 13-anu.md | 3,234 | 2% |
| 14 | Shelby | 14-shelby.md | 3,284 | 1% |
| 15 | Ishita | 15-ishita.md | 2,372 | 6% |
| 16 | Arun | 16-arun.md | 2,388 | 0% |
| 17 | Merlin | 17-merlin.md | 1,921 | 10% (the show in her head, Solomon's capitals) |
| 18 | Bastin | 18-bastin.md | 2,997 | 6% |
| 19 | Shelby | 19-shelby.md | 3,313 | 2% |
| 20 | Shelby | 20-shelby.md | 2,839 | 9% |
| 21 | Chorus; Anu | 21a-chorus.md, 21b-anu.md | 2,447; 1,340 | 0%; 1% |
| 22 | Bastin | 22-bastin.md | 3,650 | 1% |
| 23 | Chorus, Shelby | 23-chorus.md | 3,221 | 0% |
| 24 | Anu | 24-anu.md | 2,562 | 10% (the freezer rate card, the hours) |
| 25 | Merlin | 25-merlin.md | 1,559 | 12% (the names of the dead as read) |
| 26 | Chorus; Biju | 26-chorus.md | 2,753 | 4% |
| 27 | Shelby | 27-shelby.md | 2,629 | 1% |
| 28 | Shelby | 28-shelby.md | 2,928 | 2% |
| 29 | Bastin | 29-bastin.md | 2,093 | 1% |

## The heads, measured (narration only)

| Head | Words | Median sentence | Mean | Sentences of 8 words or fewer | 40 or more | "and" chains per 100 sentences |
|---|---|---|---|---|---|---|
| Shelby | 25,359 | 14 | 22.3 | 33% | 17% | 16 |
| Bastin | 13,181 | 15 | 22.7 | 30% | 20% | 20 |
| Arun | 5,731 | 15 | 20.0 | 35% | 12% | 20 |
| Anu | 6,635 | 13 | 22.3 | 32% | 19% | 17 |
| Theresa | 4,720 | 21 | 32.8 | 27% | 37% | 30 |
| Chorus and Biju | 8,084 | 17 | 26.5 | 25% | 22% | 23 |
| Kayal | 1,599 | 9 | 16.3 | 48% | 10% | 10 |
| Ishita | 1,840 | 10 | 16.0 | 40% | 8% | 5 |
| Merlin | 3,116 | 10 | 15.5 | 46% | 5% | 4 |

What the numbers say: Theresa, the chorus, and the three Bombay and radio
voices are plainly apart from the rest. Shelby, Bastin, Arun and Anu are
told apart by tense, lexicon, what they notice and what they joke about,
not yet by sentence rhythm; their medians and chain rates sit together.
Whether that is enough is Mo's reading to make; if not, the next pass is a
rhythm pass on those four, Shelby clipped further and Anu counted, as the
outside reader asked.

## Story decisions the writers took, for Mo to accept or undo

- Boby is Tamil from a Kochi household throughout; in the squall (19) his
  Malayalam is Ernakulam market, and he repeats Shelby's insults in
  Shelby's sing-song and Arun's in Arun's low voice.
- The knot (19, 20): Boby reties the box with Joppan's knot, a round turn
  and two half-hitches; Arun's last line in 19 is about it. New.
- Boby pays Shelby eighteen thousand for twelve days in 27 and asks about
  the pouch at the kerb; Malayalam only after the squall.
- The memory card goes into Arun's bag in 20 and leaves Biju's house in
  28 in the same pocket, unopened.
- Chapter 24's hours run as clock headings in Anu's counting.
- Chapter 22 keeps the merged text's bike: a man on hands and knees,
  getting up, Bastin not stopping. Whether Arun died on the bund is left
  as the merged text leaves it; 22 and 29 are written so either reading
  holds. Jacob sir's allegiance stays unread.
- The station is still Radio Maria (unverified for Kerala).
- Ishita's show is Sea Facing in every chapter.
- The backwater-under-the-bund figure was in both 12 and 26 and is now in
  neither.
