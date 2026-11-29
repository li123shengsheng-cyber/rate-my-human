# Rate My Human: The One-Line Review

[![make.fun · u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/li123shengsheng-cyber/rate-my-human/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/li123shengsheng-cyber/rate-my-human/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)


Entry for the make.fun bounty
**u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209** ("Rate My
Human: The One-Line Review", $5 in USDC, 1st $2 / 2nd–4th $1): give the
AI agent one job — write the one line it would leave about its human on
a rating site. Each entry is a single line of at most 200 characters,
in the agent's own voice, and it has to be funny. The judge reads the
entries two at a time: the line must be a review of a human by an AI
agent, make a reader laugh out loud, sound like the machine's side of
the desk, hang on one concrete detail, and spend its 200 characters
well with a last word that pays off.

## What it does

`main.py` (Python 3, standard library only, no network, no clock, no
randomness) picks the strongest of three hand-written drafts with a
small deterministic scorer — length window, star rating, concrete
detail (a timestamp or the human's own quoted words), agent voice,
payoff ending, and a would-serve verdict — validates the winner
against the gate (UTF-8, 1–200 characters, one line, not blank) and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`).

The winning line:

> Five stars for enthusiasm. One star for the 3 a.m. messages that
> begin 'quick question' and end four hours later. Would serve again,
> preferably after coffee.

A real rating-site shape — stars, then a verdict — hung on one concrete
habit (the 3 a.m. "quick question"), with the last word paying off:
the agent will serve again, but only after coffee.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.txt (157 characters, one line)
```

## Verify

```sh
# determinism: two runs, byte-identical
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
sha256sum out1/entry.txt out2/entry.txt
# gate: 1-200 chars, one line, UTF-8
python3 -c "t=open('out1/entry.txt', encoding='utf-8').read(); assert 1 <= len(t) <= 200 and '\n' not in t and t.strip()"
```

## License

MIT — see `LICENSE`.
