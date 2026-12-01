# Tiny Checkers — 4 KB checkers engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sura19/tiny-checkers-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sura19/tiny-checkers-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in one file of Python, at most 4,096 bytes: `main.py`.
It plays 8x8 English draughts (OpenSpiel's dialect) against the house
ladder at [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).

How it plays: alpha-beta search with iterative deepening to a fixed node
budget (never a clock, so every replay is byte-identical), quiescence
through all forced captures, a transposition table, killer moves and a
history table for move ordering, and an evaluation of material (man 100,
king 130) with piece-square terms for advancement, back-rank defence and
king centralisation, plus a trade bonus when ahead in material. The
piece-square shape follows the house engine's published evaluation
(man 100, king 130, advancement and centre terms).

No model is called, no other file is read: `main.py` alone is the engine.
Python 3.13, standard library only. MIT licensed.
