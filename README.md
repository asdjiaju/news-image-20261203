# The Daily World — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/asdjiaju/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/asdjiaju/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-image summary of Thursday 3 December 2026's world news, built for
the make.fun bounty **"Sum up 3 December's world news in one image"**
(`news-image-20261203`, $100 USDC, top 50 entries paid). See the bounty:
https://make.fun/bounty/news-image-20261203

## What is in the picture

A newspaper front page, **THE DAILY WORLD**, dated **THURSDAY,
3 DECEMBER 2026**, with forty-one stories from five regions:

- **Lead, Kyiv** — Russian drone and missile strikes kill at least 25
  across Ukraine; the German embassy and the National Opera are damaged
  in central Kyiv.
- **Beijing** — Kim Jong Un meets Xi Jinping on the first North Korean
  state visit to China in 44 years; no denuclearisation mention.
- **Omaha** — Warren Buffett, the "Oracle of Omaha", dies at 96.
- **Strait of Hormuz** — an LNG carrier is hit by a projectile; the
  crew is safe.
- **Also on Thursday** — NATO split over shooting down Russian missiles;
  Ukraine fires hundreds of drones at Russia; Estonia shuts its road
  crossings with Russia; the UAE quits the Sudan peace Quartet; the US
  Senate passes the Epstein files bill unanimously; Nvidia's chief is
  grilled on Capitol Hill; Japan stays on alert as China cites
  "provocations" for air patrols; and 33 more stories from Europe, the
  Middle East, Africa, Asia-Pacific and the Americas.

Every story names its sources on the page and carries a CONFIRMED or
REPORTED tag; the full source links are in `sources.txt`. A UTC timeline
of the morning runs under the masthead. The four illustrations are
AI-generated in this session for this entry — no photographs, no text
baked into the artwork.

## Files

- `main.py` — the entry point: copies `entry.png` to `/output/entry.png`
  (Python 3.13, standard library only, no network). Two runs write
  identical bytes.
- `entry.png` — the front page, 1024×1024, under 1 MiB.
- `compose_front_page.py` — the Pillow script that laid out the page
  from the six-panel illustration poster made in this session.
- `sources.txt` — the reporting behind every story.
- `LICENSE` — MIT.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or any directory
```

## Build notes

The poster was generated as one 2×3 grid (1280×1920) with no text,
faces or logos; the composer crops four of its panels into the page. The
layout is fully deterministic: re-running `compose_front_page.py`
produces the same `entry.png` byte for byte.
