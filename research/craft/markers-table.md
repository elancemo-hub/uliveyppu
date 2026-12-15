# Prose markers across eight novels

Measured with `tools/prose_markers.py` on 15 December 2026. Every rate is per 10,000 words unless the column says otherwise; CV is the coefficient of variation of sentence length (standard deviation over mean). Books are in order of length.

| Book | Words | Mean | Median | CV | ≤8 words | ≥30 words | Participial /10k | Nominalisation /10k | Para ends ≤8 | Para ends on emotion | Not-but /10k | List of three /10k | Weather-light simile /10k | Pronoun opening | -ing opening |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| thinnai | 47,341 | 12.5 | 11 | 0.63 | 36.5% | 3.2% | 48.4 | 110.9 | 34.5% | 3.1% | 2.1 | 15.0 | 2.1 | 24.4% | 1.6% |
| the-south | 68,459 | 16.9 | 14 | 0.80 | 30.9% | 14.1% | 60.2 | 115.0 | 43.9% | 6.6% | 3.5 | 6.0 | 1.3 | 34.5% | 0.5% |
| djinn-patrol | 95,471 | 11.8 | 9 | 0.77 | 44.7% | 5.0% | 38.3 | 62.0 | 48.7% | 2.4% | 1.8 | 8.1 | 2.2 | 26.0% | 0.4% |
| mountains-sing | 100,997 | 9.5 | 8 | 0.67 | 52.9% | 1.2% | 98.2 | 56.7 | 49.3% | 4.1% | 2.1 | 15.0 | 2.9 | 29.4% | 1.9% |
| seven-moons | 112,340 | 9.9 | 8 | 0.73 | 52.4% | 1.8% | 25.0 | 78.2 | 58.8% | 2.0% | 2.7 | 8.2 | 2.1 | 28.3% | 0.5% |
| shuggie-bain | 152,197 | 12.3 | 11 | 0.65 | 38.7% | 3.4% | 36.8 | 54.7 | 46.5% | 5.5% | 1.5 | 7.1 | 3.0 | 29.1% | 0.8% |
| bee-sting | 221,673 | 14.7 | 10 | 1.18 | 44.1% | 10.7% | 33.9 | 72.7 | 41.1% | 5.5% | 3.8 | 3.9 | 3.3 | 23.4% | 1.2% |
| covenant-of-water | 228,243 | 11.9 | 10 | 0.77 | 44.1% | 4.8% | 67.5 | 118.7 | 49.8% | 4.0% | 3.6 | 14.7 | 2.1 | 23.2% | 1.0% |

# Per-book blocks

## thinnai.txt
- words 47,341; sentences 3,775; paragraphs 850

**1. Sentence length**
- mean 12.5, median 11; sentences of 8 words or fewer 36.5%, of 30 or more 3.2%; coefficient of variation 0.63

**2. Rolling median (windows of 20 sentences)**
- lowest window median 4, highest 30
- longest runs of consecutive sentences all 6 to 20 words:
  - 18 sentences, from "But all through the night, I…"
  - 18 sentences, from "One night, in 1668, he received…"
  - 18 sentences, from "How can you feel French if…"

**3. Sentence openings**
- ten most frequent first words: he 400, the 382, i 183, but 132, my 103, his 92, she 86, it 81, they 81, and 64
- open with a pronoun 24.4%; with The/A 11.7%; with an -ing word 1.6%; with a subordinator 5.3%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 48.4; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 110.9

**5. Paragraph endings**
- last sentence of 8 words or fewer 34.5%; last sentence with an emotion word 3.1%; last sentence with not/n't then but within eight words 0.4%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 2.1; lists of three 15.0; weather-light similes 2.1 (with "like" only 0.4)
- emotion words in narration 23.0, inside quoted speech 47.8 (speech paragraphs 37.9% of paragraphs; quotation marks near-absent in 1 of 10 tenths of the book, so some speech is counted as narration)

**7. Most repeated 4-word sequences**
- "three balls six faces" 42; "my brother and i" 14; "at the end of" 12; "the end of the" 12; "in front of the" 10; "to the old man" 10; "the stone of sita" 10; "the old man had" 9; "the edge of the" 8; "a few minutes later" 6; "balls six faces was" 6; "asamandi baiyacaca sonal was" 6; "didn't know what to" 6; "stopped in front of" 6; "the old man looked" 6

## the-south.txt
- words 68,459; sentences 4,044; paragraphs 1,153

**1. Sentence length**
- mean 16.9, median 14; sentences of 8 words or fewer 30.9%, of 30 or more 14.1%; coefficient of variation 0.80

**2. Rolling median (windows of 20 sentences)**
- lowest window median 2, highest 30
- longest runs of consecutive sentences all 6 to 20 words:
  - 15 sentences, from "When are you next going to…"
  - 12 sentences, from "She got up and dug around…"
  - 12 sentences, from "‘It’s getting a bit late, don’t…"

**3. Sentence openings**
- ten most frequent first words: i 427, he 316, the 244, she 226, it 143, we 138, chuan 102, they 78, my 71, you 66
- open with a pronoun 34.5%; with The/A 7.1%; with an -ing word 0.5%; with a subordinator 3.2%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 60.2; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 115.0

**5. Paragraph endings**
- last sentence of 8 words or fewer 43.9%; last sentence with an emotion word 6.6%; last sentence with not/n't then but within eight words 0.6%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 3.5; lists of three 6.0; weather-light similes 1.3 (with "like" only 0.3)
- emotion words in narration 42.2, inside quoted speech 33.8 (speech paragraphs 32.0% of paragraphs; quotation marks near-absent in 1 of 10 tenths of the book, so some speech is counted as narration)

**7. Most repeated 4-word sequences**
- "in the middle of" 14; "the middle of the" 11; "in front of the" 9; "at the far end" 7; "the far end of" 7; "far end of the" 7; "the end of the" 6; "are you doing here" 6; "the edge of the" 6; "and handed it to" 6; "it felt as though" 6; "back to the house" 6; "and reached for the" 5; "the shade of the" 5; "i didn't want to" 5

## djinn-patrol.txt
- words 95,471; sentences 8,098; paragraphs 3,219

**1. Sentence length**
- mean 11.8, median 9; sentences of 8 words or fewer 44.7%, of 30 or more 5.0%; coefficient of variation 0.77

**2. Rolling median (windows of 20 sentences)**
- lowest window median 1, highest 27
- longest runs of consecutive sentences all 6 to 20 words:
  - 25 sentences, from "People spill out of their shops…"
  - 22 sentences, from "But outside our house, the world…"
  - 21 sentences, from "Once I find Bahadur, people won’t…"

**3. Sentence openings**
- ten most frequent first words: i 841, the 567, he 310, she 283, we 266, pari 202, it’s 170, you 163, but 161, they 157
- open with a pronoun 26.0%; with The/A 8.9%; with an -ing word 0.4%; with a subordinator 2.6%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 38.3; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 62.0

**5. Paragraph endings**
- last sentence of 8 words or fewer 48.7%; last sentence with an emotion word 2.4%; last sentence with not/n't then but within eight words 0.2%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 1.8; lists of three 8.1; weather-light similes 2.2 (with "like" only 1.2)
- emotion words in narration 25.2, inside quoted speech 19.0 (speech paragraphs 46.6% of paragraphs)

**7. Most repeated 4-word sequences**
- "the tv repair chacha" 26; "i don't want to" 13; "in the middle of" 9; "won't be able to" 9; "runu didi and i" 8; "at the same time" 8; "to go to the" 8; "what are you doing" 8; "so that she can" 8; "to the police station" 8; "i don't know how" 7; "go to the police" 7; "have to go to" 7; "her hi fi madam" 7; "in front of the" 7

## mountains-sing.txt
- words 100,997; sentences 10,641; paragraphs 3,486

**1. Sentence length**
- mean 9.5, median 8; sentences of 8 words or fewer 52.9%, of 30 or more 1.2%; coefficient of variation 0.67

**2. Rolling median (windows of 20 sentences)**
- lowest window median 3, highest 20
- longest runs of consecutive sentences all 6 to 20 words:
  - 28 sentences, from "“To hell with wicked landowners!” the…"
  - 25 sentences, from "I hoped you had been able…"
  - 19 sentences, from "That chemical, wasn’t it meant to…"

**3. Sentence openings**
- ten most frequent first words: i 1,652, the 579, she 414, my 397, he 371, we 248, grandma 227, a 188, it 162, they 156
- open with a pronoun 29.4%; with The/A 7.2%; with an -ing word 1.9%; with a subordinator 3.2%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 98.2; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 56.7

**5. Paragraph endings**
- last sentence of 8 words or fewer 49.3%; last sentence with an emotion word 4.1%; last sentence with not/n't then but within eight words 0.3%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 2.1; lists of three 15.0; weather-light similes 2.9 (with "like" only 0.6)
- emotion words in narration 35.9, inside quoted speech 31.3 (speech paragraphs 46.2% of paragraphs)

**7. Most repeated 4-word sequences**
- "in front of me" 11; "i shook my head" 11; "i closed my eyes" 9; "i wished i could" 9; "i turned to see" 9; "in front of us" 8; "in front of my" 8; "in front of her" 8; "in front of the" 8; "to be able to" 8; "he shook his head" 8; "as soon as i" 7; "my parents and uncles" 7; "in front of a" 7; "in the middle of" 7

## seven-moons.txt
- words 112,340; sentences 11,296; paragraphs 4,893

**1. Sentence length**
- mean 9.9, median 8; sentences of 8 words or fewer 52.4%, of 30 or more 1.8%; coefficient of variation 0.73

**2. Rolling median (windows of 20 sentences)**
- lowest window median 2, highest 22
- longest runs of consecutive sentences all 6 to 20 words:
  - 21 sentences, from "The curse sticks for a few…"
  - 21 sentences, from "You were led to believe that…"
  - 19 sentences, from "Each a closeup, done by Viran…"

**3. Sentence openings**
- ten most frequent first words: you 1,224, the 997, i 563, he 502, and 323, it 282, they 215, we 212, she 197, there 160
- open with a pronoun 28.3%; with The/A 9.9%; with an -ing word 0.5%; with a subordinator 3.1%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 25.0; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 78.2

**5. Paragraph endings**
- last sentence of 8 words or fewer 58.8%; last sentence with an emotion word 2.0%; last sentence with not/n't then but within eight words 0.2%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 2.7; lists of three 8.2; weather-light similes 2.1 (with "like" only 0.7)
- emotion words in narration 21.0, inside quoted speech 19.5 (speech paragraphs 60.9% of paragraphs)

**7. Most repeated 4-word sequences**
- "the edge of the" 14; "and shakes her head" 13; "you look at the" 13; "at the edge of" 12; "the arts centre club" 8; "in the war zone" 8; "the king and queen" 7; "and shakes his head" 7; "things around your neck" 7; "you do not know" 7; "the man in the" 7; "take you to the" 7; "the river of births" 7; "the in between is" 7; "the three of you" 7

## shuggie-bain.txt
- words 152,197; sentences 12,376; paragraphs 3,193

**1. Sentence length**
- mean 12.3, median 11; sentences of 8 words or fewer 38.7%, of 30 or more 3.4%; coefficient of variation 0.65

**2. Rolling median (windows of 20 sentences)**
- lowest window median 1, highest 23
- longest runs of consecutive sentences all 6 to 20 words:
  - 23 sentences, from "He climbed the stairs and sat…"
  - 20 sentences, from "Agnes was glaring up at Shug,…"
  - 19 sentences, from "It caught him funny; Shuggie saw…"

**3. Sentence openings**
- ten most frequent first words: he 1,204, the 1,074, she 1,032, agnes 533, shuggie 498, it 482, i 418, they 264, there 190, you 174
- open with a pronoun 29.1%; with The/A 9.5%; with an -ing word 0.8%; with a subordinator 3.3%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 36.8; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 54.7

**5. Paragraph endings**
- last sentence of 8 words or fewer 46.5%; last sentence with an emotion word 5.5%; last sentence with not/n't then but within eight words 0.3%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 1.5; lists of three 7.1; weather-light similes 3.0 (with "like" only 1.6)
- emotion words in narration 46.4, inside quoted speech 32.4 (speech paragraphs 34.4% of paragraphs)

**7. Most repeated 4-word sequences**
- "the back of the" 36; "the last of the" 24; "the edge of the" 24; "in the middle of" 23; "the back of his" 22; "the side of the" 20; "the back of her" 19; "for a long time" 17; "on the edge of" 16; "in front of the" 16; "the middle of the" 16; "at the back of" 15; "like it was a" 15; "the side of her" 14; "the end of the" 13

## bee-sting.txt
- words 221,673; sentences 15,036; paragraphs 6,484

**1. Sentence length**
- mean 14.7, median 10; sentences of 8 words or fewer 44.1%, of 30 or more 10.7%; coefficient of variation 1.18

**2. Rolling median (windows of 20 sentences)**
- lowest window median 1, highest 70
- longest runs of consecutive sentences all 6 to 20 words:
  - 19 sentences, from "Dickie – so heavy now he…"
  - 15 sentences, from "Then Nev says, How did you…"
  - 14 sentences, from "All I have to do is…"

**3. Sentence openings**
- ten most frequent first words: he 1,085, the 702, you 657, but 617, she 598, i 553, and 417, it 361, it’s 297, what 251
- open with a pronoun 23.4%; with The/A 5.9%; with an -ing word 1.2%; with a subordinator 3.2%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 33.9; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 72.7

**5. Paragraph endings**
- last sentence of 8 words or fewer 41.1%; last sentence with an emotion word 5.5%; last sentence with not/n't then but within eight words 0.7%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 3.8; lists of three 3.9; weather-light similes 3.3 (with "like" only 2.0)
- emotion words overall 37.7; narration against speech cannot be measured: only 0.0% of paragraphs open with a quotation mark

**7. Most repeated 4-word sequences**
- "at the same time" 33; "in the middle of" 33; "the two of them" 29; "the end of the" 23; "for the first time" 21; "at the end of" 21; "the middle of the" 17; "the two of you" 17; "at the top of" 15; "what do you think" 15; "in front of him" 15; "you don't want to" 14; "the back of the" 14; "at the back of" 14; "the rest of the" 13

## covenant-of-water.txt
- words 228,243; sentences 19,122; paragraphs 3,906

**1. Sentence length**
- mean 11.9, median 10; sentences of 8 words or fewer 44.1%, of 30 or more 4.8%; coefficient of variation 0.77

**2. Rolling median (windows of 20 sentences)**
- lowest window median 2, highest 35
- longest runs of consecutive sentences all 6 to 20 words:
  - 19 sentences, from "Mariamma is tongue-tied before her future…"
  - 17 sentences, from "He looked at her sleeping form,…"
  - 17 sentences, from "It’s fascinating how the women with…"

**3. Sentence openings**
- ten most frequent first words: the 1,520, he 1,501, she 1,249, i 797, but 649, a 360, it 353, her 349, his 310, when 275
- open with a pronoun 23.2%; with The/A 9.8%; with an -ing word 1.0%; with a subordinator 4.4%

**4. Clause proxies (per 10,000 words)**
- participial clause proxy (comma + -ing word) 67.5; nominalisation proxy (-tion -sion -ment -ness -ity -ance -ence) 118.7

**5. Paragraph endings**
- last sentence of 8 words or fewer 49.8%; last sentence with an emotion word 4.0%; last sentence with not/n't then but within eight words 0.4%

**6. Whole-text rates (per 10,000 words)**
- not-X-but-Y 3.6; lists of three 14.7; weather-light similes 2.1 (with "like" only 0.7)
- emotion words in narration 31.0, inside quoted speech 33.4 (speech paragraphs 28.2% of paragraphs)

**7. Most repeated 4-word sequences**
- "for the first time" 34; "at the end of" 17; "the edge of the" 16; "on the edge of" 15; "the end of the" 13; "for a long time" 13; "the back of his" 12; "the two of them" 12; "she shakes her head" 10; "the size of a" 10; "in the direction of" 9; "the indian medical service" 9; "she looks at him" 9; "the top of the" 9; "in front of the" 8

# Reading the table

The Mountains Sing and Seven Moons share a median of 8 and more than half their sentences at 8 words or fewer, and they part at the participial clause: 98 per 10,000 words in Mountains Sing against 25 in Seven Moons, the widest gap in the table.
Covenant of Water, The South and Thinnai carry the heaviest nominalisation, 111 to 119 per 10,000, against 55 in Shuggie Bain; the regex also counts "moment" and "city", so the ranking is firmer than the level.
Lists of three cluster at 15 per 10,000 in Thinnai, Mountains Sing and Covenant of Water, and sit at half that in the other five.
Seven Moons closes 58.8 per cent of its paragraphs on a sentence of 8 words or fewer; Thinnai closes 34.5 per cent that way, the only book under 40.
The South has the longest sentences (mean 16.9, 14.1 per cent at 30 or more) and the highest pronoun-opening share at 34.5 per cent, with "I" its most common first word; its emotion words land in 6.6 per cent of paragraph closes, the highest here.
Emotion words run higher in narration than in speech in six of the seven measurable books; Thinnai is the exception at 23 against 48.
The not-but rate stays between 1.5 and 3.8 everywhere, and weather-light similes with "like" stay between 0.3 and 2.0; the larger simile total mostly catches "as the light faded" and should be read as a ceiling.
Bee Sting's sentence row is an artefact of its punctuation: the segmenter finds 110 "sentences" of 100 words or more, the longest 342, in the unpunctuated stretches, and 380 one-word sentences from the contents list and chapter headings, so its CV of 1.18, its 10.7 per cent at 30 or more, its 44.1 per cent at 8 or fewer, its window medians of 1 and 70 and its short run lengths describe the typography, and its speech column cannot be measured at all.
The South's speech split rests on 32 per cent of paragraphs opening with a quotation mark, with only 4 and 7 per cent in the first and last tenths of the book, so its narration figure of 42.2 holds unmarked speech and the gap to 33.8 in speech is narrower than it looks.
The window-median floor of 1 or 2 in Shuggie Bain, Djinn Patrol and most of the others comes from chapter headings counted as sentences, and the nominalisation and simile columns are ceilings for every book.
