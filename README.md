[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/alucardjajang-droid/news-image-20261203-v3/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/alucardjajang-droid/news-image-20261203-v3/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# Thursday 3 December 2026: 33 dated stories, 7 regions, 19 fields

[news-image-20261203 on make.fun](https://make.fun/bounty/news-image-20261203)

A 1024x1024 newspaper front page of Thursday 3 December 2026: 33
sourced stories (3 leads + 10 drawn mids + 20 briefs), 7 regions,
19 fields, a UTC timeline, a numbers strip, a world map with 13
numbered pins, and a DATE CHECK box naming the stories left out
because they are not from 3 December. Every story happened or was
first reported on 3 December 2026.

The page was laid out in HTML/CSS with real system fonts
(Liberation Serif for the masthead and headlines, Liberation Sans
for decks and briefs) and editorial illustrations, then rendered to
`entry.png`. `main.py` (Python standard library only) copies that
finished image to the output directory. No network, no third-party
packages, deterministic: running it twice writes byte-identical
output.

## The day's stories

- **Kyiv (lead):** Russian drones struck Kyiv for a third straight
  day — 6 killed and 53 injured, a shopping centre in Obolon hit.
- **Strait of Hormuz (lead):** an oil tanker exploded after hitting
  a sea mine while leaving the strait by an unauthorised route,
  Iran's Revolutionary Guard said.
- **Climate (lead):** November averaged about 2.05 °C above
  pre-industrial levels, the first month past 2 °C (Copernicus,
  preliminary); the 2026-27 El Niño is the strongest on record.
- **Also:** Nepal declares 3,915 missing from the floods dead;
  Denmark and France sign a nuclear deterrence pact; NASA's Europa
  Clipper slingshots past Earth; Nvidia's chief testifies to the
  US Senate; storms flood 20,000+ tents in Gaza.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
