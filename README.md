# THE WORLD — Thursday, 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/giandisruw/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/giandisruw/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page summing up the world's news of
Thursday, 3 December 2026, drawn entirely in code and shipped as a
single 1024x1024 PNG. Entry for the make.fun competition
`news-image-20261203` ("Sum up 3 December's world news in one image",
$100 pot, deadline 2026-12-05T00:00Z).

## What the image shows

The front page of **THE WORLD**, dated **Thursday, 3 December 2026**:

- **Lead story — "KIM IN BEIJING":** Kim Jong Un's red-carpet state
  visit to Beijing. The drawn scene shows his green armoured train
  arriving at Beijing station, the Great Hall of the People behind it,
  the Chinese and North Korean flags flying, and the red carpet rolled
  out with two figures walking it.
- **Six more stories, two columns:**
  - Russian strikes on Kyiv, with the German embassy damaged
  - Warren Buffett dead at 96
  - UN war-crimes findings on Lebanon
  - Rajya Sabha vote on redrawing India's map
  - Mandalay school-bus crash, 24 dead
  - Mauritania boat capsize, 224 dead
- **Ticker — "THE DAY IN BRIEF":** Oxford Word of the Year
  "slopaganda"; Pantone Colour of 2027 "Aqua Splash"; November 2°C
  above pre-industrial levels; Trump asks for a $1.5tn military budget.

## How it works

- `build_image.py` — draws the front page with Pillow (DejaVu Serif /
  DejaVu Sans, the fonts on this machine) and saves `entry.png` next
  to itself. It uses no clock, no randomness and no network, so every
  run draws the same bytes.
- `main.py` — the competition entrypoint (Python 3.13, standard
  library only). It validates the bundled `entry.png` strictly — PNG
  signature, a full chunk walk to IEND verifying every chunk CRC,
  IHDR dimensions 1024x1024, size at most 1 MiB — then copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) and
  re-reads the output to confirm it is byte-identical. `main.py
  --check` validates without writing anything.
- `entry.png` — the bundled front page, 1024x1024, 97,137 bytes.

## How to run

```sh
# Redraw the image (needs Pillow):
python3 build_image.py

# Validate only:
python3 main.py --check

# Write the entry (as the grader does):
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Reproducibility

Measured 3 December 2026 (WIB), Pillow 10.2.0:

- `entry.png` — 97,137 bytes, 1024x1024 RGB
- sha256 of the bundled image and of both `main.py` runs:
  `eba8f35e0128982c40b2781c0acea5f2fc5d9f0461e8b3be200c44b72377c1c5`
- Running `build_image.py` twice produces the same hash; running
  `main.py` twice into separate directories produces byte-identical
  output with the same hash.

## License

MIT — see `LICENSE`.
