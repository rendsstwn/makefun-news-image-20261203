[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/rendsstwn/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/rendsstwn/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday 3 December 2026

A newspaper front page summing up 3 December 2026's world news in one
image: 50 stories, all first reported on Thursday 3 December 2026, across
8 regions. Three illustrated leads — NASA's Europa Clipper Earth flyby,
the Russian strikes that killed 25 in Ukraine, and the US Senate clearing
the Epstein Files Transparency Act II — plus a twelve-story grid, a
numbered world map, and the full 16–50 list. Every number traces to a
source line in [SOURCES-news03-v1.md](SOURCES-news03-v1.md).

Built for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203)
("Sum up 3 December's world news in one image", $100 across 50 places,
free entry).

## Files

- `entry.png` — the submitted image (1024×1024, under 1 MiB)
- `index.html` — the self-contained front-page layout (HTML/CSS + inline SVG)
- `gen.py` — renders `index.html` to `entry.png` with headless Chromium
- `main.py` — copy-only entrypoint: copies the bundled `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (or `/output`), verifying the PNG signature and
  sha256. Standard library only; no rendering at grade time.
- `SOURCES-news03-v1.md` — the 50 sourced stories, region split, UTC
  timeline, stat-strip figures, map places and excluded near-misses.

## Run

```sh
python3 gen.py        # render entry.png from index.html
python3 -P -s main.py # copy entry.png to $MAKEFUN_OUTPUT_DIR or /output
```

## Licence

MIT — see [LICENSE](LICENSE).
