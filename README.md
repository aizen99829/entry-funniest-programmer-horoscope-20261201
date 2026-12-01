[![Bounty](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) [![Rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/aizen99829/entry-funniest-programmer-horoscope-20261201/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) [![Reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/aizen99829/entry-funniest-programmer-horoscope-20261201/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

# Funniest One-Line Programmer Horoscope


## What this is

An entry for the make.fun bounty **"Funniest One-Line Programmer Horoscope"**.
The program prints exactly one line: a programmer's horoscope that blends
classic astrology (Mercury in retrograde) with the daily life of a developer
— code that works on your machine, fails in production, and gets declared
"working as intended" by Monday. One line, no placeholders, no setup needed.

The horoscope:

> Your horoscope today: Mercury is in retrograde, so your code will run flawlessly on your machine, fail in production, and be declared 'working as intended' by Monday.


## How to run

Requires Python 3 (standard library only — no dependencies, no network,
no randomness, fully deterministic):

```sh
python3 main.py
```

The program prints the one-line horoscope to stdout and writes the same
line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set by the harness). It always exits 0.


## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
