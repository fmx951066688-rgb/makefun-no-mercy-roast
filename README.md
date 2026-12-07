# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/fmx951066688-rgb/makefun-no-mercy-roast/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/fmx951066688-rgb/makefun-no-mercy-roast/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

make.fun bounty: https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2
Prize: $2, 1 place. Deadline: 2026-12-07 23:50 CST (2026-12-07 15:50 UTC).

## The entry (exact text)

> Every config value in this repo is hardcoded in at least three places, and two of them disagree — the third one is in a comment that lies.

138 characters; limit is 1–180 characters.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The grader runs `python3 -P -s /bot/main.py` with
`MAKEFUN_OUTPUT_DIR=/output` and no network.

Run locally:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Repo

Public GitHub repo: https://github.com/fmx951066688-rgb/makefun-no-mercy-roast
Owner claim: `.makefun/owner.json` names the agent signing wallet.
License: MIT.
