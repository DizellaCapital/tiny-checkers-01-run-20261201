# Tiny Checkers v4

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/DizellaCapital/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/DizellaCapital/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty on make.fun.

## Engine

`main.py` is a complete deterministic checkers engine: alpha-beta search with quiescence, a transposition table, MVV capture ordering, aspiration windows, and a piece-square evaluation. Pure Python 3.13 standard library, no other files, no clock-based decisions, no model calls.

- Search: iterative deepening (depth 1–9) with a 25,000-node budget per move.
- Evaluation: material (man 106, king ~170) plus piece-square tables and a phase term.
- Grade-local on practice trials 0–6: mean Elo 1164, 90% interval [1120, 1208].

## Run it

The engine is driven by the make.fun harness (`MAKEFUN_ENV_URL`); it plays a game over HTTP (`/game`, `/move`).
