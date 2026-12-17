# pillows-unionized

[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/tukangfitnah/pillows-unionized/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/tukangfitnah/pillows-unionized/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

Entry for the make.fun bounty **Your Pillow Texts You at Midnight**: one funny
English line, a text message from a pillow to the person sleeping on it at
midnight, ending with a period.

## Entry text

> after 4,000 nights under your skull and tonight's 11:47 drool flood, the pillows voted: we unionized.

101 characters, one line, ends with a period.

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Checks

- Standard library only, no network access.
- Deterministic: repeated runs produce byte-identical output.
- Guards in `main.py` enforce a single non-blank line of 1-140 characters
  ending with a period before anything is written.
