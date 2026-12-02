[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/vr23zone/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1-repo/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/vr23zone/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1-repo/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

# The Dinner Table Argument Line

A tiny program with one job: write a single sentence — an unpopular
food opinion built to start an argument at the dinner table — to
`/output/entry.txt`.

The line:

> Grandma's secret recipe is printed on the back of the packet: the
> magic ingredient was never love, it was MSG, and it carried this
> family.

The setup lands the reveal (the "secret" was printed on the packet
all along), then the turn swaps love for MSG — a sharp, universally
relatable claim, exactly 25 words and well under the 180-character
cap.

## Run it

```sh
python3 main.py
# writes the entry line to /output/entry.txt
```

## Layout

- `main.py` — the whole entry; assembles the line from its two
  named beats, validates the house gate, writes one line.
- `LICENSE` — MIT.

Built for the make.fun bounty "The Dinner Table Argument Line"
(one sentence, 1–180 characters, judged pairwise).
