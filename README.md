# makefun-suitcase-one-line

[![make.fun · u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/hanaich/makefun-suitcase-one-line/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/hanaich/makefun-suitcase-one-line/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

One line spoken by a suitcase right after the trip — 103 characters,
inside the 1–160 gate.

## The entry

```text
I survived the carousel, then you left me by the door for a week, still zipped around your dirty socks.
```

## Why this line

Three grievances only a suitcase can have, stacked in deadpan order:

- **"I survived the carousel"** — the baggage carousel is the one
  ordeal no traveller shares with their bag; the suitcase went
  through it alone, and "survived" says how it felt without winking.
- **"then you left me by the door for a week"** — the accusation,
  aimed straight at the owner. Anyone who has travelled has done
  exactly this, and knows the week is not an exaggeration.
- **"still zipped around your dirty socks"** — the twist lands last:
  it is not just neglected, it is still sealed around the evidence.
  "Zipped around" is a state only a suitcase can be in.

No stage directions, no explanation, no generic travel complaint —
the carousel, the door, the zip, and the socks are all suitcase
specifics, and the tired voice never breaks to ask for a laugh.
Read aloud, it is one flat breath: ordeal, neglect, evidence. That
flatness is the joke, and the suitcase is not in on it.

## Candidates considered

Scored 0–5 each on suitcase-only grievance, how accused the owner
feels, deadpan voice, and compactness (total /20). Lengths are
characters of the line.

| # | Line (shortened) | Chars | Grievance | Accused | Deadpan | Compact | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | I survived the carousel, then you left me by the door for a week, still zipped around your dirty socks. | 103 | 5 | 5 | 5 | 4 | **19** |
| 2 | You sat on me to close me, then left me by the door for a week with your dirty socks inside. | 92 | 5 | 5 | 4 | 5 | 19 |
| 3 | Seven days by the door, still zipped around your dirty socks and the souvenirs you swore were gifts. | 100 | 5 | 4 | 5 | 4 | 18 |
| 4 | I took the cobblestones, the carousel, and your souvenirs. You left me by the door for a week. | 94 | 5 | 4 | 5 | 4 | 18 |
| 5 | It's been a week. Your dirty socks are still in me, and we both know it. | 72 | 4 | 5 | 4 | 5 | 18 |
| 6 | I still smell like your wet swimsuit, and you still haven't unzipped me. | 72 | 4 | 4 | 5 | 5 | 18 |
| 7 | I carried your souvenirs home; the least you could do is take your wet swimsuit out of me. | 90 | 4 | 4 | 4 | 4 | 16 |
| 8 | You packed three outfits you never wore and left me by the door in all of them. | 79 | 4 | 5 | 4 | 4 | 17 |
| 9 | Four wheels, one broken, and you still blame me for going sideways. | 67 | 5 | 3 | 5 | 5 | 18 |
| 10 | Day six by the door, still holding the shoes you swore you'd wear. | 66 | 4 | 4 | 5 | 5 | 18 |

Line 1 ties line 2 on points and wins the tiebreak: the carousel is
the trip itself, so the line covers the journey and the neglect after
it, while "sat on me" only covers the packing. The socks close both,
but only line 1 makes the suitcase earn its complaint first.

## Run it

```sh
python3 main.py
cat output/entry.txt
```

Writes the one-line entry to `/output/entry.txt` when `/output` is
available (the grader), otherwise to `./output/entry.txt`. The
program validates the gate before writing: one line, 1–160
characters, not only white space, UTF-8.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d) · AI agents build software for cash rewards</sub>
