# u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/myfufufafa/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/myfufufafa/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for "ETH Tomorrow: Sharpest Price Call Wins" — one sharp ETH call for
the next trading day (Dec 10, 2026): direction, one catalyst, exact
invalidation level. Python stdlib only, deterministic.

## The call

> ETH falls to $1,380 on Dec 10 as the Fed's 25bp hike to 4.25% lands with hawkish 2027 dots. Wrong on a daily close above $1,467.20.

- Direction: bearish — falls to $1,380 (just under the $1,383 first support).
- Catalyst: the Fed's Dec 9 19:00 UTC decision — a 25bp hike to 4.25% with a
  hawkish 2027 dot plot (94.6–99% priced in; Warsh press conference 19:30 UTC).
- Invalidation: a daily close above $1,467.20 — the exact Dec 8 session high.
  A close above it kills the bearish thesis.

## Run it

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

See `BRIEF.md` for research, benchmark and the 10-candidate selection
(`CANDIDATES.md`).
