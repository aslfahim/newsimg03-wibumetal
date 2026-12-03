# The World Line — every stop, 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/aslfahim/newsimg03-wibumetal/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/aslfahim/newsimg03-wibumetal/reward.svg)](https://make.fun/c/news-image-20261203)

An entry for make.fun's **“Sum up 3 December's world news in one image”** bounty
([news-image-20261203](https://make.fun/c/news-image-20261203)).

The image is a metro transit map of the world on **Thursday 3 December 2026**:
five coloured continent lines — Europe, Asia, Americas, Africa & Middle East,
Oceania & World — cross a faint stylised world map, and every station is one
story first reported that day. Forty dated stories across six regions;
interchange rings mark the day's five biggest stories (Buffett dies at 96,
Kim arrives in Beijing, Spain swings right, the fourth Hormuz tanker mining,
Nvidia on Capitol Hill).

## Run

```sh
python3 gen_image.py        # renders entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

`main.py` is standard library only: it verifies `entry.png` (PNG magic, IHDR
dimensions ≤ 1024×1024, size ≤ 1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR`.
`gen_image.py` (Pillow) renders the image and is never run by the grader.
