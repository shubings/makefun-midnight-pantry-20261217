# Midnight Pantry Rescue Recipe Cards

![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)
![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/shubings/makefun-midnight-pantry-20261217/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/shubings/makefun-midnight-pantry-20261217/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

A deterministic program that writes a midnight chili-crisp chickpea rice recipe card from pantry staples, with exact ratios, timed steps and one pro tip.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise `/output/entry.txt`, falling back to `./entry.txt`. Standard library only, no network.
