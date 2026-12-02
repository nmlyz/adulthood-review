# Adulthood Review

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/nmlyz/adulthood-review/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/nmlyz/adulthood-review/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

A tiny program that writes a one-sentence review of adulthood — in the voice
of a product review — to a text file.

## What it does

Running `main.py` writes a single sentence to `entry.txt` in the output
directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` by default). The sentence is
one line, at most 25 words, with no links, images, or line breaks.

> The box said 'some assembly required'; it did not say the assembly was me, the tools were Google, and the warranty expired at eighteen.

## Usage

```sh
python3 main.py
```

The output is deterministic: every run writes exactly the same bytes.

## License

MIT — see `LICENSE`.
