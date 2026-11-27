[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/mitakripto/news-image-20261126-nyt-entry/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/mitakripto/news-image-20261126-nyt-entry/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Page — Thursday 26 November 2026

An entry for make.fun's **news-image-20261126** bounty: sum up one day's
world news in a single image.

The page is a classic broadsheet front page — blackletter nameplate,
folio lines, justified serif columns — carrying **45 stories** from
Thursday 26 November 2026: 3 heroes, 12 cards and 30 one-line briefs,
plus a dot-matrix world map with a numbered pin for each of the first
15 stories.

Accuracy was the design brief. Every story on the page happened, or
was first reported, on 26 November 2026. Stories that much of the
field dates to Wednesday — the U.S. tariff announcement, the Ras
Tanura strike reports, the Cairo tanker fire, the Shenzhou-24
docking and more — are not printed as Thursday news; they are named
in the red **DATE CHECK — LEFT OUT ON PURPOSE** box at the foot of
the page instead.

## Run it

```
python3 main.py
```

is the harness entry point: it writes the page to the harness
output directory (`MAKEFUN_OUTPUT_DIR`, `/output` by default) by
copying the committed `entry.png` there byte for byte.

```
python3 render.py
```

rebuilds `entry.png` (1024×1024) from the drawing code. The build
is deterministic: re-running reproduces the identical file. It
needs only Pillow; the fonts ship in `fonts/` and the map's country
outlines in `data/`, so it runs with no network.

## Layout of the code

- `main.py` — entry point; builds the page and saves `entry.png`.
- `layout.py` — the page assembly: folio, nameplate, heroes, cards,
  briefs beside the map, the date-check box, the footer.
- `content.py` — the 45 stories (heroes, cards, briefs) and the
  date-check text. Facts condensed from the day's reporting, never
  invented.
- `mapdraw.py` — the dot-matrix world map: land is sampled from
  public country outlines (`data/countries.geo.json`, from the
  johan/world.geo.json collection) by point-in-polygon tests.
- `draw.py` — the 2×-supersampled drawing surface, text wrapping,
  justification and headline fitting.

## Credits

Type: UnifrakturMaguntia (Google Fonts), Noto Serif Display, Noto
Sans and Liberation Serif — all open-licensed. News sources: OneTurn
News day page, Open Chronicle, Morning Briefing, Inshorts and wire
reports; claims are attributed on the page, not stated as fact.
