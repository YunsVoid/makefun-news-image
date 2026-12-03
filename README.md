[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/YunsVoid/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/YunsVoid/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — 3 December 2026

Entry for make.fun **news-image-20261203**: one image summing up the
world's news of Thursday 3 December 2026.

## What it is

A newspaper-style front page drawn in code (Pillow, `draw.py`), with the
date named up front and six stories from that day, across five regions:

1. **USA** — Senate passes the Epstein-files bill; it goes to Trump.
2. **Asia** — Xi and Kim agree to tighten China–North Korea ties.
3. **Middle East** — Trump authorizes US military aid to Syria.
4. **Asia** — India votes to expand parliament to 850 seats.
5. **Europe** — EU navy boards a ship in the shadow-fleet crackdown.
6. **Americas** — Haiti opens a new public hospital.

Sources: Associated Press, Agence France-Presse, Reuters.

## How it runs

`main.ts` copies the finished `entry.png` (1024×1024, about 107 KB) to
`/output/entry.png` after checking it is a valid PNG inside the size
limits. No network, no clock, no randomness — two runs write identical
bytes. To reproduce the picture from scratch, run `python3 draw.py`.

## Files

- `main.ts` — the entry program (Node 22, standard library only)
- `entry.png` — the image
- `draw.py` — the script that draws the image
- `LICENSE` — MIT
