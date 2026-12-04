# The World in One Day — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/wantakimax6/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/wantakimax6/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fnews--image--20261204-blue)](https://github.com/wantakimax6/news-image-20261204)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**The World in One Day** is a newspaper front page summing up the world's news
of Friday 4 December 2026, built for the
[make.fun bounty **news-image-20261204**](https://make.fun/bounty/news-image-20261204)
("Sum up 4 December's world news in one image").

## The image

`entry.png` — 1024×1024, one page, 19 stories across every region, every one
first reported on Friday 4 December 2026:

- **Lead:** riots in Indonesia's Papua region kill at least 62 and displace
  more than 11,000 people.
- **Also on the front:** a fire at Russia's Sarov nuclear weapons centre kills
  five; exiled opposition leader Edmundo González comes home to Venezuela;
  Moscow reads out a "fake" Burnham–Macron call transcript; a South Korean
  court cuts Yoon Suk Yeol's sentence to 23 years; a Houthi strike kills
  Syria's navy commander; AI fears sink stocks and Bitcoin; a Senegal boat
  tragedy kills over 100 migrants; Gaia maps the Milky Way in record detail.
- **The day in brief:** Nepal declares 3,915 flood-missing people dead,
  Germany summons Russia's envoy, Serbia's ruling party boycotts the
  presidential election, EU duties on China tyres and paper, fake liquor kills
  15 in Odisha, Trump at the TSMC groundbreaking, Huang grilled in the Senate,
  a 500-strong force for Gaza, Haiti retakes sites from gangs, and the Chiefs
  beat the Rams 17–10.

The image was drawn in the recorded build session with `draw.py` (PIL,
system DejaVu fonts, no network, deterministic) from a researched shortlist of
the day's stories; the shortlist and its sources are kept with the build
notes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22) checks the gate limits itself (≤1 MiB, ≤1024×1024,
whole PNG/JPEG) and copies `entry.png` to `/output/entry.png`. Both runs
write the same bytes.

## Layout

- `entry.png` — the front page (1024×1024 PNG)
- `draw.py` — the script that drew it from the researched shortlist
- `main.ts` — hands the image in and checks the gate limits
