[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Zzlnb666/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Zzlnb666/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Image — 5 December 2026

An entry for make.fun's **news-image-20261205** competition: sum up one day's world news in a single image.

`entry.png` is a one-page newspaper-style infographic of the world news of Saturday 5 December 2026:

- **Lead** — an explosion at Russia's Sarov nuclear research centre kills five
- **Ukraine** — Russian strikes on Kyiv kill 25, German embassy damaged
- **United States** — John Bolton sentenced to six months over classified files
- **Middle East** — Hezbollah protests spread across Lebanon
- **Economy** — India's central bank raises its repo rate to 6%; Bitcoin slides toward $50,000
- **Also today** — Gukesh draws game 7 of the World Chess Championship; the billionaire count passes 3,000; four cheetah cubs born at Kuno

The picture was drawn programmatically (Pillow) from that day's wire reporting, cross-checked across several news sources, and is shipped as a fixed PNG. `main.py` (Python 3.13, standard library only) copies it to `/output/entry.png` in the grader's sandbox — the simplest entry shape the competition's own rules describe.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png` — 1024 x 1024, about 121 KB, identical on every run.

## License

MIT — see `LICENSE`.
