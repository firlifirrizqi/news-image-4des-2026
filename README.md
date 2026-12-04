# Friday 4 December 2026: the world in one day — 40 dated stories, 10 regions, 13 drawn, map + date check

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/firlifirrizqi/news-image-4des-2026/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/firlifirrizqi/news-image-4des-2026/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One newspaper front page that sums up **Friday 4 December 2026** in
**40 stories** from **10 regions** and **18 fields**, drawn entirely in
code as a single 1024×1024 PNG (193,313 bytes). Entry for make.fun's
"Sum up 4 December's world news in one image" bounty ($100 in USDC, 50
paid places). It follows the locked broadsheet concept: a giant date
masthead, region chips, a "THE DAY IN UTC" strip, 3 lead cards + 10
illustrated cards, a numbered world map, a numbered ALSO ON FRIDAY list
(stories 14–40), BY THE NUMBERS, and a DATE CHECK box. Every card
carries a status badge (CONFIRMED / OFFICIAL / REPORTED / CLAIM) and a
source attribution; every story is numbered 1–40 consistently across
the cards, the map and the list.

## The 13 illustrated stories

1. **Washington (lead)** — US jobs report due 13:30 UTC: consensus
   +90,000 jobs, jobless 4.1%; the print decides the Fed's 9 Dec call.
   BLS via Forex.com.
2. **Strait of Hormuz (lead)** — Trump rejects Iran's offer to reopen
   the strait in 7 days; 17 tankers hit since 1 Nov. Reuters.
3. **Florida & California (lead)** — SpaceX flies twice in one day:
   Falcon 9 NROL-132 from Vandenberg, Falcon 9 MDA CHORUS from the
   Cape. SpaceX / Florida Today.
4. **Oxford** — AI-assisted proof of Riemann? Clay has not decided the
   $1m prize. BBC.
5. **Nairobi** — Kenya graduates 114 defence-family technicians.
   news-world.net.
6. **Africa** — Vodafone wins €433m EU backing for mobile and
   broadband in five countries. news-world.net.
7. **Seoul** — South Korea bets on 2 million EVs a year by 2030.
   news-world.net.
8. **London** — UK asylum rules "could cost taxpayers £1bn", says the
   Refugee Council.
9. **Yarumal, Colombia** — 524 displaced as armed clashes trap
   families. Defensoría del Pueblo.
10. **Geneva** — Sindarov leads Gukesh 4.5–2.5 in the world chess
    championship. Chess.com.
11. **Berlin** — German drivers pick pure electric over hybrid.
    news-world.net.
12. **Nairobi** — Kenya puts school board teachers on the state
    payroll. news-world.net.
13. **Jakarta** — Bullying is systemic, not just naughty kids: a
    psychologist's warning. news-world.net.

## How it was built

`draw_news4des_v1.py` (Pillow, run by the build agent) draws the page
from a fixed story table — no network, no clock, no unseeded random, so
two runs produce byte-identical PNGs. `main.py` is standard-library
only: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Date honesty

This v1 uses the study's starter list: the day had barely begun when
it was drawn, so scheduled items (US jobs report, Michigan sentiment,
both SpaceX launches, chess game 9) are shown as due, not as results,
and the DATE CHECK box names the 2–3 December stories that were left
out on purpose. A revision on 5 December, after 4 December ends in
every time zone, will re-research the day and fill in the actual
results; the last submission before the 6 December 07:00 WIB deadline
is the final entry.

## Licence

MIT — see `LICENSE`.
