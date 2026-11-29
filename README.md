# THE WORLD IN ONE DAY — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/azkamahvin88/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/azkamahvin88/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

## About

One image that sums up Sunday 29 November 2026: **50 stories, 10 regions,
20 fields** — Spain votes in a snap general election, the Davis Cup final
(Spain vs Italy, Bologna), and George Russell on pole for the Qatar Grand
Prix lead a broadsheet of the day's news, with a numbered world map, a UTC
timeline, a six-number stat strip, a DATE CHECK box that names the stories
left out because they happened on another day, and a HOW SURE legend.

Every story was verified against a named source on 29 November 2026 (see
`design.md` for the full source list). No result is invented for any event
after the 00:30 UTC cutoff — Spain's result, the Davis Cup winner and the
Qatar winner are all framed as happening *today*, never as decided.

## How it is built

- `draw.py` (Pillow, Python 3.12, build-time only) draws `entry.png`
  (1024×1024, < 1 MiB) from the story data in this file. Run it twice and
  the bytes are identical — no timestamps, no randomness, no network.
- `main.py` is the entrypoint the grader runs (Python 3.13, standard
  library only). The grader has no Pillow, so the image is shipped
  pre-drawn and `main.py` only copies `entry.png` to `MAKEFUN_OUTPUT_DIR`
  (default `/output`), byte for byte — as RULES.txt allows.
- `study.md` records the study evidence: the judge brief, what wins, the
  candidates considered and why this design was chosen.
- `design.md` records the layout, all 50 stories with sources, the DATE
  CHECK left-out list and the HOW SURE legend.

## Reproduce

```bash
python3 draw.py        # writes entry.png (deterministic)
python3 main.py        # copies entry.png to /output (or $MAKEFUN_OUTPUT_DIR)
```

## License

MIT — see `LICENSE`.
