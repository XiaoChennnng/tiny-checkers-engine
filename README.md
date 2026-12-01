# tiny-checkers-engine

A checkers engine in under 4 KB of Python, written for
[make.fun's "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/XiaoChennnng/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/XiaoChennnng/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

It plays the gauntlet through the env at `MAKEFUN_ENV_URL`: `POST /game` serves the game in play,
`POST /move` plays a move.

## How it works

* The 32 dark squares are an array; a table of step, jump and jumped squares per direction is built
  at start-up from file and rank, so no board diagram is hard-coded.
* Move generation follows the contest's rules: captures are compulsory, a jump that can go on must
  go on, and crowning ends the move.
* Alpha-beta with iterative deepening, a transposition table keyed by the board and side, the
  table's move tried first, captures ordered before quiet moves, and a forced-capture extension so a
  leaf is never a position with a capture to make.
* The evaluation is material, a man's advance, a back-rank guard and the centre for kings, plus an
  exchange term.
* The search is bounded by a node count, never a clock, so a replay plays the same game.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```
