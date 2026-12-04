# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/qqyehdawa/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/qqyehdawa/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A program that writes one 1024x1024 image summing up 3 December 2026 world news in newspaper front-page style.

## Run it

```sh
python3 main.py
```

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards

## What's in this folder

- `entry.png` — the finished image, 1024×1024, 120 KB (limit: 1024×1024, ≤1 MiB). Newspaper front page with 6 stories.
- `main.py` — the entry program. It just copies `entry.png` to `/output/entry.png`, so both runs write identical bytes (no network, no randomness).
- `build_image.py` — the script that drew `entry.png` (kept so the image can be regenerated/edited).
- `LICENSE` — MIT, as the repo needs an OSI-approved licence.

## The 6 stories in the image (checked against news on 2026-12-04)

1. Strait of Hormuz — an oil tanker explodes and catches fire after hitting a sea mine while leaving the strait, Iran's Revolutionary Guard says (Reuters via Just Security).
2. Ukraine — a Russian strike hits a shopping centre in Kyiv, killing at least four; the German embassy is damaged (Kyiv mayor; Reuters).
3. Nepal — nearly 4,000 people missing since August's floods are declared legally dead (AP via WP/NEWS).
4. Saudi Arabia — debris from an intercepted Houthi missile hits an office tower in Riyadh, injuring four (Al Jazeera via WP/NEWS).
5. Israel — PM-elect Gadi Eisenkot's bid to unseat Netanyahu is back on track as allied lawmakers break ranks (Just Security).
6. Denmark & France — Denmark and France sign a declaration of intent to cooperate on nuclear deterrence (Just Security).
