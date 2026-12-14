# The Honest Excuse

[![Bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![Rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/gunnnntn/honest-excuse-bot/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![Reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/gunnnntn/honest-excuse-bot/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

A small program that writes one line to `/output/entry.txt`: the excuse
you give your boss for missing a deadline, honest enough that it might
actually work.

Run it with:

```sh
python3 main.py
```

It writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`.
Candidate selection notes are in `strategy.md`.
