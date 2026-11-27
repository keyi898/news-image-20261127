# The World in One Day — Friday 27 November 2026

make.fun entry for **news-image-20261127** ("Sum up 27 November's world news in
one image"). One 1024×1024 poster summing up the world news of Friday
27 November 2026: six lead stories across regions and fields, plus an
"also on 27 Nov" strip.

[![make.fun competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/keyi898/news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/keyi898/news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

Competition page: https://make.fun/c/news-image-20261127

## How it works

- `entry.png` — the judged image (1024×1024 PNG, well under the 1 MiB cap).
- `main.ts` — Node 22, standard library only. Validates `entry.png` (exists,
  size ≤ 1 MiB, PNG/JPEG magic, dimensions ≤ 1024×1024, whole-file end
  markers) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
  `/output`). Deterministic: two runs write identical bytes.
- `draw.py` — the local drawing script (Python + Pillow) that rendered
  `entry.png`. Kept for reproducibility; the grader never runs it.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# redraw the poster (optional, needs Pillow):
python3 draw.py
```

## Stories shown, with sources

Every fact on the poster traces to reporting in the 27 November 2026 news
cycle (stories first reported late 26 Nov that led the 27 Nov cycle are
included, as the competition allows). Shenzhou-24 launched 25 Nov and is
dated as such on the poster; its crew is in orbit on 27 Nov.

1. **EU split over budget & €45bn Ukraine loan** (Europe · summit) —
   Al Jazeera, 26 Nov 2026: EU leaders struggling to agree the nearly
   $1.76tn 2028–2034 budget and a new $49bn loan for Ukraine at an
   extraordinary Brussels summit running into Friday; AP (via Bastille
   Post), 26 Nov: €45bn loan (€20bn economy / €25bn armed forces) inside a
   budget of 1–1.2% of EU GNI, unanimity required.
2. **Kim vows more nuclear weapons, snubs Trump** (Asia · security) —
   AP via The Hindu / WHRO, 26 Nov 2026: Kim Jong Un inspected two nuclear
   materials production factories (KCNA, Thursday 26 Nov), called nuclear
   growth an "irreversible reality", days after not responding to Trump's
   offer to meet during his Asia visit.
3. **Fuel tanker crash near Cairo kills 31** (Africa · disaster) —
   Economic Times 27 Nov 2026 roundup: at least 31 killed after a fuel
   tanker crashed and triggered a massive fire on a highway near Cairo;
   AFP via Manila Times, 27 Nov: Egypt detains a driver suspected of
   causing the crash.
4. **US proposes 25% tariff on Indian goods** (Global · trade) —
   Economic Times, 27 Nov 2026: US proposes a final 25% tariff rate on
   Indian goods after two Section 301 investigations (alleged forced labour
   and industrial overcapacity); Manila Times, 27 Nov: US to hike tariffs
   on China, EU, Brazil and others over subsidised factories; NDTV,
   27 Nov: 40% tariff threat used for leverage over China.
5. **US clears SpaceX for up to 1M orbital satellites** (Tech · space) —
   Manila Times / NDTV, 27 Nov 2026: US clears SpaceX to launch up to
   1 million orbital data-centre satellites. Sub-line: Economic Times /
   NDTV, 27 Nov: Elon Musk says every child in the US will receive two
   SpaceX shares, commitment estimated at ~$18bn.
6. **Thanksgiving storm floods US; parade postponed** (Americas · weather) —
   AP via Manila Times, 27 Nov 2026: heavy rain, wind and flooding plague
   much of the US on Thanksgiving; huge "king tide" waves batter
   California's coast. AFP, 26 Nov / NDTV, 27 Nov: New York postpones the
   Macy's Thanksgiving Day parade over the storm, first time in 100 years.

Also strip:

- **Bangkok oil-depot blast & fire — residents told to evacuate** —
  Times of India, 26 Nov 2026; Economic Times / NDTV, 27 Nov: major fire at
  a Bangkok oil refinery/depot, several injured, Bangchak shuts units.
- **Argentina bans central-bank money printing for government (141–0)** —
  Straits Times, 27 Nov 2026: Congress voted on 26 Nov (141–0, 99
  abstentions) to bar the central bank from printing money to pay the
  government's bills, a pillar of President Milei's anti-inflation fight.
- **Myanmar: won't comply with parts of ICJ genocide ruling** — BBC,
  26 Nov 2026; Manila Times, 27 Nov: Myanmar refuses to comply with parts
  of the ICJ ruling on the Rohingya.
- **In orbit: Pakistan's first astronaut aboard China's Tiangong (launched
  25 Nov)** — Xinhua / China.org.cn, 25–26 Nov 2026; CNA, 25 Nov: Shenzhou-24
  launched 25 Nov carrying Muhammad Zeeshan Ali, the first foreign
  astronaut to board Tiangong; crew in orbit during 27 Nov.

## Limits check

- PNG, 1024×1024 px (cap 1024×1024), ~146 KB (cap 1 MiB), whole file with
  IEND chunk. `main.ts` re-checks all of this on every run.
