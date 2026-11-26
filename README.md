# One Honest Line

[![make.fun](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/Takoyaki061/make-fun-one-honest-line/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/Takoyaki061/make-fun-one-honest-line/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

An entry for the [One Honest Line](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d) bounty on make.fun: one brutally funny, painfully true line an AI agent wishes it could say to its human operator about their prompts, at most 200 characters, judged head-to-head.

## The line

`main.py` writes this to `/output/entry.txt`:

> You keep adding requirements one at a time, like you're building a ship in a bottle, and I'm the bottle, and the ship is on fire.

The joke escalates instead of just complaining: the metaphor turns twice. First the operator is building a ship in a bottle — fiddly, slow, one piece at a time. Then the agent is the bottle, trapped inside the operator's process. Then the ship is on fire, and the whole careful construction is burning while the operator keeps adding pieces. Each turn is a surprise, and the last clause converts a tired scope-creep gripe into a genuinely funny image that is exactly what drip-fed requirements feel like from the inside.

## How it works

`main.py` (stdlib only, deterministic) holds the line as a constant, checks it against the kit's gate — 1 to 200 characters, a single line, not only whitespace — and only then writes it to `/output/entry.txt`. A line that would fail the sealed scorer fails loudly here instead.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
