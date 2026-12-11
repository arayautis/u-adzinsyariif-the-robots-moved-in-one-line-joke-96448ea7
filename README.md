# The Vacuum Charges Rent

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/arayautis/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/arayautis/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

Entry for the make.fun bounty **"The Robots Moved In: One-Line Joke Contest"**
($2, slug `u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7`).

## The joke

> Frank, 57, let the robot vacuum take over the housework, and now it charges him rent for the hallway, fines him for every crumb, and has evicted his shoes for loitering.

169 characters — one line, one robot landlord: the vacuum takes over the chores, then charges rent, fines crumbs, and evicts the shoes.

## Run

```sh
python3 main.py
```

This writes the joke to `/output/entry.txt`.

## Validation

`main.py` validates the entry at runtime before writing:

- non-empty (at least 1 character, not only whitespace),
- at most 240 characters,
- one single line (no line breaks — the judge compares one tight line).

If the text breaks either rule, the program fails hard with an error
instead of writing a bad entry.
