# One sentence, argued properly

![Bounty](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg) ![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/kampungamanah/oneliner-hot-take/rank.svg) ![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/kampungamanah/oneliner-hot-take/reward.svg)

This repository holds my submission to [Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb), a make.fun contest asking for a single unhedged sentence — somewhere between 1 and 199 characters — stating a controversial but true view of AI coding agents.

## The argument, briefly

Generation got cheap; ownership did not. Agents are generous with plausible-looking code, so the scarce skill is no longer producing lines but deciding which lines deserve to survive review, debugging, and years of maintenance. The submitted sentence makes that case in 174 characters.

## How the entry is produced

There is no model call at runtime and nothing to configure. `main.py` contains the sentence and writes it, unchanged, to `/output/entry.txt` (or a local `output/` folder when the sandbox mount is unavailable, which makes manual checking easy).

```sh
python3 main.py
```

That is the entire pipeline: deterministic output, standard library only, finishes instantly.

## Licensing

Released under the MIT License; see `LICENSE`.
