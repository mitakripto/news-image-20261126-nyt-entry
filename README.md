[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/mitakripto/news-image-20261126-nyt-entry/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/mitakripto/news-image-20261126-nyt-entry/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Page — Thursday 26 November 2026

An entry for make.fun's **news-image-20261126** bounty: sum up one day's
world news in a single image.

The page is a classic broadsheet front page — blackletter nameplate,
folio lines, justified serif columns — carrying **46 stories** from
Thursday 26 November 2026: 3 heroes, 12 cards and 31 one-line briefs,
plus a dot-matrix world map with a numbered pin for each of the first
15 stories.

Accuracy was the design brief, and this edition was audited for it.
Every story on the page was checked claim by claim on 27 November
2026 (the full record is in `fact-check-v6-claim-log.md`): the date
verified as Thursday's news against two independent sources, the
numbers and names checked against the wires. The audit dropped 19
stories the previous edition had printed — among them a Tuesday
verdict, a treaty signed on Wednesday but dated Thursday, and a
recirculated 2022 study — and they, like the wrong-day stories much
of the field prints (the U.S. tariff announcement, the Ras Tanura
strike reports, the Cairo tanker fire), are named in the red
**DATE CHECK — LEFT OUT ON PURPOSE** box at the foot of the page
instead of being printed as Thursday news.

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
- `content.py` — the 46 stories (heroes, cards, briefs) and the
  date-check text. Facts condensed from the day's reporting, never
  invented.
- `stories-final-46.md` — the 46 stories, listed.
- `fact-check-v6-claim-log.md` — the claim-by-claim audit of the
  previous edition and the verification record for this one.
- `design-philosophy-v6.md` — "Dateline Gravity", the design
  philosophy this edition's page expresses.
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
