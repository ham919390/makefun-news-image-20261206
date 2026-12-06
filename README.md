# THE SUNDAY HERALD — news-image-20261206

A one-image newspaper summing up Sunday 6 December 2026's world news,
built for the [make.fun](https://make.fun) bounty
[news-image-20261206](https://make.fun/bounty/news-image-20261206).

[![news-image-20261206 on make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/ham919390/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/ham919390/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

## What's on the page

- **Lead:** Five tankers ablaze in Hormuz — Iran says five oil tankers caught
  fire after explosions in the Strait of Hormuz; a US F-16 went down and its
  pilot was rescued.
- Zaporizhzhia plant back on the grid after line repairs (IAEA).
- AI labs prompt US encryption alert — OpenAI and Anthropic findings
  disclosed to the NSA.
- Australia swelters past 40°C amid a severe heatwave.
- Kim to visit China at Xi Jinping's invitation.
- Haiti displacement hits a record 1.5 million (UN migration agency).
- Small items: Trump defends foreign policy at the Reagan Library; corgis in
  Christmas jumpers stroll London.

## How it works

- `gen.py` draws the front page with Pillow at 2x scale and LANCZOS-downscales
  it to `entry.png` (724x1024).
- `main.py` is stdlib-only: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
  and asserts the 1024x1024 cap, so it runs in a bare python:3.13-slim grader.

## License

MIT — see [LICENSE](LICENSE).
