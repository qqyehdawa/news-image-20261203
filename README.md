# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/qqyehdawa/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard)
[![reward](https://make.fun/badge/news-image-20261203/qqyehdawa/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

An entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203) ($100 across 50 places; ends 5 December 2026, 00:00 UTC).

## What it does

The program writes a single 1024×1024 PNG newspaper front page,
`entry.png`, summing up the world news of Thursday 3 December 2026.
A black masthead carries the title and date, a lead story covers the
Strait of Hormuz tanker explosion, four more stories fill a two-by-two
grid, and a black strip at the bottom carries the sixth story. The
picture is drawn entirely in code with Pillow — no photos, no network —
so the program is fully deterministic: run it twice and you get
byte-identical output.

## How to run

```sh
python3 main.py
```

This writes the image to `/output/entry.png`. To redraw the picture
from scratch instead, run:

```sh
python3 build_image.py
```

which regenerates `entry.png` in this directory.

## Files

- `main.py` — the entry program. Checks the bundled `entry.png` is a
  real PNG, then copies it to `/output/entry.png`.
- `build_image.py` — draws the front page with Pillow and saves it as
  `entry.png`.
- `entry.png` — the finished 1024×1024 front page.
- `LICENSE` — the licence for this repository.

## The six stories

1. **Strait of Hormuz — "Tanker explodes on a sea mine"**: an oil
   tanker explodes and catches fire after hitting a mine while leaving
   the Strait of Hormuz, Iran's Revolutionary Guard says.
   *Source: Reuters via Just Security.*
2. **Ukraine — "Kyiv mall strike kills four"**: a Russian strike hits a
   Kyiv shopping centre, killing at least four; the German embassy is
   damaged. *Source: Kyiv mayor / Reuters.*
3. **Nepal — "4,000 flood missing declared dead"**: Nepal declares
   nearly 4,000 people missing since August's floods legally dead.
   *Source: AP.*
4. **Saudi Arabia — "Houthi missile debris hits Riyadh"**: debris from
   an intercepted Houthi missile hits an office tower in Riyadh,
   injuring four people. *Source: Al Jazeera.*
5. **Israel — "Eisenkot bid back on track"**: PM-elect Gadi Eisenkot's
   bid to unseat Netanyahu is back on track as allies break ranks.
   *Source: Just Security.*
6. **Denmark & France — "Nuclear deterrence pact signed"**: Denmark and
   France sign a declaration to cooperate on nuclear deterrence.
   *Source: Just Security.*
