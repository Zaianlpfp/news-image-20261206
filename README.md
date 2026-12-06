# THE WORLD IN ONE DAY — 6 DECEMBER 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Zaianlpfp/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Zaianlpfp/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

make.fun entry for **news-image-20261206** — "Sum up 6 December's world news
in one image". A program that writes one 1024×1024 newspaper front page to
`/output/entry.png`.

## What is on the page

- **Lead — EXECUTED BY FIRING SQUAD:** Nidal Hasan, who killed 13 people in
  the 2009 Fort Hood attack, was shot by a 14-soldier firing squad on
  Saturday and pronounced dead at 1:17 p.m. — the first U.S. military
  execution in 65 years, the first firing squad since 1945.
- **8 HOSTAGES KILLED AT REKO DIQ MINE:** Balochistan Liberation Front
  militants seized Barrick's copper-gold camp in Pakistan; 950 were rescued,
  all seven gunmen killed.
- **SAUDIS HIT BACK AS HOUTHIS THREATEN RIYADH:** the Saudi-led coalition
  launched a "decisive response" after a Houthi missile hit a Red Sea port;
  attacks on Riyadh were intercepted for a third straight night.
- **26 DEAD IN TUNNEL FIRE HORROR:** a truck tyre caught fire in Fujian's
  Jikeng Tunnel, trapping 58 vehicles in thick smoke.
- **MI6: 600,000 RUSSIAN TROOPS KILLED:** spy chief Blaise Metreweli told
  the Doha Forum Russia has suffered 1.6 million casualties in Ukraine.
- **Also:** Gaza winter storms flood 103,630 tents (officials say); China
  tests satellite-based missile interception (Reuters).

Every number was verified against Reuters / AP / CNN / WSJ / Xinhua on
6 Dec 2026; sources and rejected stories are recorded in `research.md`.

## How it is built

`compose.py` (Python 3 + Pillow, standard fonts only) draws the whole
broadsheet from scratch — masthead, flat illustrations, headlines — and
writes `entry.png` beside this file. `main.ts` (Node 22, standard library
only) validates the image (PNG, 1024×1024, ≤1 MiB, complete IEND) and
copies it to the grader's output directory. The copy is deterministic:
the same bytes every run.

```sh
python3 compose.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
