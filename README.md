# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kepalababi/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kepalababi/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong checkers (English draughts) engine in a single 4 KB Python file.

## How it plays

`main.py` is the whole engine (Python 3.13 standard library only, no other
files). It talks to the competition environment over HTTP and plays by the
kit rules: compulsory captures, multi-jumps, crowning ends the move, 40-ply
no-capture draw, 400-ply cap.

## Engine

- **Bitboards**: four 32-bit integers (own men/kings, enemy men/kings).
- **Search**: negamax with alpha-beta, iterative deepening to a fixed
  **node budget** (never the clock, so replays reproduce every game
  move-for-move), transposition table, killer moves, and capture-only
  quiescence past the depth limit.
- **Move ordering**: transposition-table move first, then captures by
  count, then quiet moves by piece-square gain.
- **Evaluation**: material (man 100, king 300) plus piece-square tables
  (advancement, centre, back-rank guard), a small tempo bonus, and a
  mobility term (legal-move count at the leaf).
- **Node budget by phase** (deterministic, position-based): 12k nodes in
  the opening, 16k in the middlegame, 24k with few pieces, 32k in the
  endgame — a full 24-game practice trial stays inside the 360 s clock
  with margin.

## Local grade

Practice trial-0 (kit scorer, process driver): **Elo 1197**
(6 wins / 10 draws / 8 losses), replay matched byte-for-byte
(deterministic). Earlier versions scored 1030–1219 across trials.

## Files

- `main.py` — the engine (4,095 bytes, under the 4,096 cap)
- `LICENSE` — MIT
