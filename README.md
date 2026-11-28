# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b21-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b21-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

A one-page newspaper front page summing up Friday 27 November 2026 in
36 stories across 7 regions — built for the make.fun bounty
`news-image-20261127` ($100, top 50).

## What the page shows

- **Giant serif date** — Friday 27 November 2026, the largest text on the page.
- **The day in numbers** — 155 drones overnight · 83 jet Shaheds ·
  27 locations hit · 24/27 backed the EU loan · 65–65 in New Zealand ·
  12,000 Ebola cases.
- **Three heroes** — New Zealand hung at 65–65 (no bloc reaches 66;
  Opportunity, with 7 seats, decides who governs) · China stocks jump
  +4.2%, the biggest surge in two years · Russia launches 155 drones at
  Ukraine overnight.
- **12 cards** — the failed EU summit, Zelenskyy on the BBC, Hormuz
  tension and Brent near $97.71, the Houthi strike on Jazan (Thu 26 Nov),
  Gaza (Thu 26 Nov), the Mecca defence pact, the Thanksgiving storm,
  Nvidia Blackwell chips in China, Ebola in Congo, the drone over Latvia,
  Ukraine's strikes at Yefremov, and the Crimea blackout.
- **A dotted tan world map** with 13 numbered pins, **21 more stories** in
  ALSO, a **DATE CHECK** box listing what was deliberately left out
  (Trump tariffs 25 Nov, Houthi Ras Tanura 25 Nov, the IRGC Hormuz mine
  claim 25–26 Nov, SpaceX Starmind 25 Nov, Shenzhou-24 25 Nov, Huawei
  24 Nov) and what has not happened yet (COP31 final vote, a New
  Zealand re-election), plus a **HOW SURE** legend and per-story sources.
- Every story carries a literal badge — **C** confirmed (2+ outlets),
  **R** reported (1 outlet), **CL** claim (one side, unverified) — and a
  named source under its deck.

## How it runs

`gen.py` (Pillow, build time only) draws `entry.png` (1024×1024).
`main.py` is standard library only: it copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` with `shutil.copyfile` and mode 0644.

```sh
python3 gen.py            # render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

RNZ · Electoral Commission NZ · Kyiv Post · BBC · Reuters · AP · AFP ·
OpenChronicle · Brief Daily. Scenes are drawn illustrations, not
photographs. Compiled after Friday 27 November 2026 ended (UTC).
