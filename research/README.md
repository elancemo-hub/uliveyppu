# Research

Study notes for the novel, made before any writing. Mo's order of work:

1. Read a set of novels he chose, one by one. For each: the plot, how the
   writer handled it, the texture, the character work, the layering, the
   narrative machinery. Notes in `novels/`.
2. Talk the findings through with another model and gather the frameworks
   people use to build this kind of book. Notes in `frameworks/`.
3. Study the sentences: how each is made, how the story lives in the words,
   where a machine fails at this. Notes in `craft/`.
4. From all of it, a writing style of our own for the book. In `../voice/`.

## The novels

| File | Book | Words |
| --- | --- | --- |
| `novels/the-bee-sting.md` | The Bee Sting, Paul Murray, 2023 | 221,700 |
| `novels/the-thinnai.md` | The Thinnai, Ari Gautier, tr. Blake Smith | 47,300 |
| `novels/the-mountains-sing.md` | The Mountains Sing, Nguyễn Phan Quế Mai, 2020 | 101,000 |
| `novels/djinn-patrol.md` | Djinn Patrol on the Purple Line, Deepa Anappara, 2020 | 95,500 |
| `novels/seven-moons.md` | The Seven Moons of Maali Almeida, Shehan Karunatilaka, 2022 | 112,300 |
| `novels/shuggie-bain.md` | Shuggie Bain, Douglas Stuart, 2020 | 152,200 |
| `novels/the-south.md` | The South, Tash Aw, 2024 | 68,500 |
| `novels/covenant-of-water.md` | The Covenant of Water, Abraham Verghese, 2023 | 228,200 |

## How a novel note is made

The book is read whole, in parts of about 24,000 words, each part by a
separate reader working from the same ten questions: what happens; point of
view and tense; how the sentences are made; what the narrator notices and
leaves out; dialogue; time and structure; feeling; texture and layering;
what the writer never does; where a machine would fail. The desk then
reads all the part notes together with the sentence statistics
(`checks/prose_stats.py`) and writes the single note for the book.

Quotes are kept to a handful of short spans per book. The notes describe
what the prose does; they do not reproduce it.

## The frameworks

Three talks with ChatGPT, condensed in `frameworks/`, and the desk's
digest of what it will use in `frameworks/README.md`: eight working
documents, the two-strand architecture, the tests run on the desk's own
pages, and the reading list.

## The sentences

`craft/readings/`: one close reading per book, sentence by sentence, of a
long passage, a run that refuses rest and a dialogue, with the fourteen
suspected machine habits tested against the whole book.
`craft/markers-table.md`: the eight books measured with
`checks/prose_markers.py`. `craft/the-sentence.md`: the desk's note on how
the sentence is made in these books. `craft/why-the-machine-fails.md`: the
desk's account of itself.

## The earlier work

`earlier-work/`: what the book already is. `earlier-work/README.md` is the
desk's note: the lineage from the July screenplay to the Malayalam
treatments of 7 and 12 December and the ChatGPT chat of 13 December, the
book as it stands, what the treatments' prose does, what is settled and
what is open. `earlier-work/readings/` holds one reading per stage;
`earlier-work/sources/` the texts themselves, so the line numbers hold.
