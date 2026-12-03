# THE WORLD — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/giandisruw/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/giandisruw/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

Built for the [make.fun](https://make.fun/bounty/news-image-20261203) bounty
`news-image-20261203` — "Sum up 3 December's world news in one image".

## The image

A one-page newspaper front page for Thursday 3 December 2026,
drawn by a Python program (Pillow, build time only).

The front page leads with Kim Jong Un's state visit to Beijing:
the first by a North Korean leader since 1982, with Xi Jinping
pledging "unwavering support". The lead illustration shows Kim's
green armoured train pulling into Beijing station in front of the
Great Hall of the People, the flags of China and North Korea
flying, and a red carpet rolled out.

Below it, six more stories from the day:

- **Kyiv** — Russian strikes hit the capital; a drone damaged the
  German embassy and at least 25 people were killed across Ukraine.
- **Omaha** — the world mourns Warren Buffett, the Oracle of Omaha,
  dead at 96, with tributes led by Obama and Clinton.
- **Lebanon** — the UN says Israel may have committed war crimes
  and crimes against humanity since March; Hezbollah cited too.
- **New Delhi** — the Rajya Sabha votes today on redrawing India's
  map, after the Lok Sabha passed delimitation 363–166.
- **Mandalay** — a school bus plunged into a ravine, killing 24,
  including 10 students and three teachers.
- **Mauritania** — 224 migrants died as a Senegal boat bound for
  Spain capsized off Nouadhibou.

A dark ticker at the foot carries Oxford naming "slopaganda" its
Word of the Year, Pantone picking "Aqua Splash" for 2027, November
becoming the first month more than 2°C above pre-industrial levels,
and Trump seeking a $1.5tn military budget.

## How it works

`build_image.py` renders the front page to `entry.png`
(1024×1024 PNG, well under the 1 MiB limit) with all text wrapped
to its column, so nothing overlaps or is cut off. The lead
illustration is drawn on a panel of its own, so the train, the
Great Hall and the flags are clipped to the panel and cannot spill
onto the caption or the stories below. No network, no clock, no
randomness at render time, so re-runs are byte-identical.

`main.py` is the entrypoint: standard library only, it checks the
bundled `entry.png` is a real, whole PNG under the 1 MiB limit —
magic bytes, IHDR dimensions against the 1024×1024 cap, and every
chunk walked to IEND with its CRC verified — and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), printing
its size and sha256. `main.py --check` runs the same validation
without writing anything. Running it twice writes byte-identical
output.

To re-render the image locally:

```sh
python3 build_image.py
```

To test the entrypoint:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The rendered image was checked visually: every headline and
caption is legible, nothing overlaps, and the page fits its
1024×1024 frame. The entrypoint was tested by running it twice
into two different output directories: both runs wrote
byte-identical output (same sha256), 1024×1024 PNG, well under
the 1 MiB limit.

## Reproducibility — verified in a fresh post-opening session

Rebuilt 2026-12-03 (after the competition opened at
2026-12-03T00:00:00Z): `main.py` was rewritten in that session and
`build_image.py` was re-run, producing a byte-identical image to
the earlier render — the drawing is fully deterministic.

- `entry.png`: 131,992 bytes, 1024×1024 PNG, 5 chunks
- sha256: `7a59bd643715e1f911d5d61229d0b6dbc45c5c76b8de52d7286e105734db449d`
- `python3 main.py --check` → `ok: entry.png (131992 bytes, 1024x1024, 5 chunks)`
- Two runs of `main.py` into separate output directories both wrote
  the same sha256 above (`cmp` reports the files identical).

To re-check the bundled image without writing anything:

```sh
python3 main.py --check
```

## Files

- `main.py` — entrypoint: copies the bundled `entry.png` to the output directory (stdlib only)
- `build_image.py` — the drawing code and all story text (Pillow, build time only)
- `entry.png` — the rendered front page
- `NOTES.md` — research notes: every story with its sources
- `README.md` — this file
- `LICENSE` — MIT licence
- `.makefun/owner.json` — claim file naming the payout wallet
