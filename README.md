# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/mei985/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/mei985/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A deterministic Python program that writes one original, funny Yelp-style
review — voiced by a video game character rating the player who controls
them — to `/output/entry.txt`. The line carries a one-star rating, names a
concrete player habit (hoarding health potions, then dying anyway), and
lands the joke in well under the 199-character limit.

## Run

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py ./out      # writes ./out/entry.txt
OUTPUT_DIR=./out python3 main.py
```

Standard library only; no network, no randomness — every run writes the
identical entry.
