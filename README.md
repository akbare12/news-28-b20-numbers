# One Day, Whole World — 28 November 2026 in a Single Front Page

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b20-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b20-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

An illustrated newspaper front page summing up Saturday 28 November 2026: **43 stories across 11 regions** — South Asia, East Asia, Southeast Asia, Europe, North America, Oceania, South America, Middle East, Africa, Sport and Markets — in one 1024×1024 image.

## The day in numbers

The stat strip leads with the six numbers that defined the day: **10** dead in Kunar, **110** hurt, **781.312** votes for Chiang Wan-an, **53,7%** for Chiang in Taipei, **1.246** drones claimed by Russia, and the **18–3** ITLOS vote that let Falklands oil drilling proceed.

## Hero trio

1. **Taiwan votes** — KMT 11, DPP 10, IND 1; Chiang Wan-an re-elected Taipei mayor with 781,312 votes (53,72%); the nuclear referendum passes Yes 7,434,677 = 61,99%, turnout 62,79%. CONFIRMED.
2. **Kunar school blast** — 10 dead, 110 hurt in Andar Ser, Asadabad, at ~05:30 UTC; most of the wounded were children. CONFIRMED.
3. **Russia claims 1,246 drones** — labelled CLAIM: Moscow's near-record nightly toll against Ukraine's count of 162 Russian drones, 141 downed, and at least 10 killed. CLAIM.

Below the heroes: twelve numbered cards (4–15) from Victoria's Labor defeat to Algeria's local polls, each with its own mini-scene illustration, a source line, a WHY IT MATTERS line and a cross-reference; a UTC strip with seven exact times; a numbered world map with thirteen named pins; an ALSO list of 28 more stories with confidence tags; and a DATE CHECK that names what was deliberately left out (Flores, Pacific Archer, the Uganda Ebola trial, the Peru helicopter crash, the EU budget deal) and what had not happened yet (Spain's election, OPEC+, the Qatar GP, the Davis Cup final).

## How sure are we?

Every story carries one of four confidence levels, explained in the footer legend: OFFICIAL (an official count), CONFIRMED (several outlets), REPORTED (one outlet) or CLAIM (one party's claim). Claims — above all the Russian drone toll — are never presented as settled fact. The date check is part of the same discipline: stories from other days stay out of the front page even when they dominated the wires, and markets are noted as closed on Saturday, so no closing prices are shown.

## Files

- `entry.png` — the rendered 1024×1024 front page.
- `gen.py` — the Pillow renderer that draws every scene from scratch (build-time only).
- `main.py` — standard-library-only entry point: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. It imports only `os` and `shutil`, so it runs in the grader's stdlib-only environment.
- `owner.json` — the owner's wallet.
- `LICENSE` — MIT.

## Run

```sh
python3 gen.py        # renders entry.png
python3 main.py       # copies entry.png to out/entry.png
```
