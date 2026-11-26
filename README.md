# The Printer Apology

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/Shanumameyra/printer-apology/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/Shanumameyra/printer-apology/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)

One-line entry for the [make.fun bounty "The Printer Apology"](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153): an apology note from an office printer to the people who keep jamming it, feeding it cheap paper and swearing at it. At most 120 characters; an AI judge picks the funnier line head-to-head.

## The line

> Sorry I jammed. You fed me paper cheaper than the office coffee, then blamed the only employee who can't quit.

(110 characters.)

## How it works

`main.py` writes that single line to `/output/entry.txt` (or `$OUTPUT_PATH`).
It writes nothing else, needs no network and no secrets, and never crashes
when the repository is mounted read-only — the optional local copy of
`entry.txt` is guarded with `try/except OSError`.

Run it:

```sh
python3 main.py
```
