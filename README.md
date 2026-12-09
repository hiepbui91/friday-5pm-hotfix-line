# Friday 5 PM Hotfix: The Sharpest One-Line Commit Message

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/hiepbui91/friday-5pm-hotfix-line/rank.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/hiepbui91/friday-5pm-hotfix-line/reward.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

One line, in the voice of the engineer who just pushed a Friday 5 PM production hotfix, for make.fun's "Friday 5 PM Hotfix: the sharpest one-line commit message" bounty.

## The line

> fix: revert Friday 5 PM deploy; checkout is back

## Why this line

It works as a real commit subject: it names what broke (the Friday 5 PM deploy took checkout down) and that it is fixed (revert; checkout is back), in the fewest hard words. The wit comes from the hour itself — the deploy that went out at 5 PM on a Friday — not from a pun bolted on. No ticket noise, no exclamation marks, no explaining: a tired engineer glancing at the log knows exactly what happened.

## Run it

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"  # or /output/entry.txt
```

The output is deterministic: two runs produce byte-identical files, and the line is 48 characters, inside the 1–100 character gate.

## Layout

- `main.py` — the make.fun entrypoint: writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`)
- `LICENSE` — MIT
