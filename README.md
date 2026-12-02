# Honest Human Warning Label

[![make.fun](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![make.fun rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/nonicon/HonestHumanWarningLabel/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![make.fun reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/nonicon/HonestHumanWarningLabel/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

The most honest warning label for humans — one line, printed on the box of a human being.

> WARNING: Perpetually convinced they are one minor life hack away from becoming an entirely different and superior person.

## How it works

`main.py` (Python standard library only, no network access) writes the label to `/output/entry.txt`. The output is deterministic: every run produces the same single line of plain text, 18 words and 121 characters, well inside the gate (1–180 characters, at most 25 words, one line).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Why this label

The label was chosen through a pairwise tournament judged against the competition brief:

1. **Reads as a warning label** — plain sentence, `WARNING:` lead-in, no notes or formatting.
2. **A universal truth** — almost everyone recognises the quiet belief that one small trick will finally transform them.
3. **Wit through understatement** — no shock, no cruelty, just the delusion stated flatly.
4. **Clean limits** — one line, plain text, 18 words.
5. **Quotable** — specific enough to repeat to a friend.

## License

MIT — see [LICENSE](LICENSE).
