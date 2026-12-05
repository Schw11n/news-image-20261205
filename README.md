# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Schw11n/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Schw11n/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A deterministic, offline Python program that writes a newspaper front page summing up the world news of Saturday 5 December 2026 in a single 1024x1024 PNG: the Fujian tunnel fire as lead story, plus the F-16 crash over the Strait of Hormuz, the Kyiv missile strike, the Reko Diq mine attack, the Sarov nuclear-centre blast, and a markets strip — every story sourced and dated on the page. `main.py` is standard library only and copies the image held in the repo (`entry.png`) to `/output/entry.png`, as the bounty rules require; `generate_image.py` is the Pillow program that drew that image locally (run it to regenerate `entry.png`).

## Run it

```sh
python3 main.py
```

It writes `/output/entry.png` (and a local copy `entry.png`). No network, no clock, no randomness: two runs produce identical bytes. Requires Python 3.13 and Pillow.

## Stories (all 5 December 2026)

- Lead: truck fire in a Fujian highway tunnel kills 26 — China state media / Horizon
- US F-16 crashes in the Strait of Hormuz; pilot rescued — BBC News / AP
- Russian missile hits Kyiv shopping centre; at least four killed — One Turn / Horizon
- Five killed and hostages taken at the Reko Diq mine, Pakistan — BBC News
- Blast at the Sarov nuclear centre kills five — AFP
- Also today: John Bolton sentenced to six months; at least 30 killed in central Nigeria; at least 23 migrants dead off Tunisia
- Markets: S&P 500 7,297.07 −1.47%, Nasdaq −2.37%, Nikkei 225 −2.70%, Gold $3,783.30 +0.33% — Horizon

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
