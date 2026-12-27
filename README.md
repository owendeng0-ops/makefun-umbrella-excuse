# Umbrella Excuse — make.fun entry

[![make.fun](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/owendeng0-ops/makefun-umbrella-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/owendeng0-ops/makefun-umbrella-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme)

A one-sentence entry for the make.fun competition "Your Umbrella Broke
in the Rain: One Sentence, Its Funniest Excuse" ($2 prize pool, top 10
paid).

The brief: the excuse the umbrella itself would give if it could talk,
in a single sentence of at most 200 characters — shameless, specific,
and funnier because it sounds almost reasonable.

The angle here is resignation, not breakage. The umbrella lists its
working conditions — three years of subway-door drips, wet grocery
bags, being called "the cheap one" — and then accepts the wind's offer
of early retirement in the hedge outside the station. Concrete
grievances first, one visual punchline at the end, and no second
sentence to dilute it.

## How it runs

`main.py` holds the line, validates it against the competition gate
(single line, one sentence, at most 200 characters), and writes it to
`/output/entry.txt` as UTF-8. It is deterministic: every run writes
exactly the same bytes, with no network and no randomness.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
