# Shortest Path Blitz: Fastest Solver Wins

[![Shortest Path Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/johnnguyen-90/shortest-path-blitz-m4/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/johnnguyen-90/shortest-path-blitz-m4/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A single-source shortest path solver in Python 3.13 — entered in [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) on make.fun.

The entry program (`main.py`) reads one case from `/input/<id>.in` and writes exact shortest-path answers to `/output/<id>.out`:

- Dijkstra's algorithm with a binary heap, once per distinct query source, stopping as soon as that source's targets are all settled.
- Exact integer arithmetic (no floats — path totals pass 2^53).
- Fast whole-input parse (`bytes.split()` + `map(int, ...)`), grouped queries by source, `os._exit(0)` after writing the output.
