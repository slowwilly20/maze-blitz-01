# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/slowwilly20/maze-blitz-01/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/slowwilly20/maze-blitz-01/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batches of up to 64 grid mazes
(2..120 x 2..120): minimum 4-directional steps from `S` to `E`, or -1
when unreachable. Reads `/input/<id>.in`, writes `/output/<id>.out`,
and falls back to stdin/stdout for the public sample.

How it is fast: one `bytes.split()` parses the whole input; each grid
is flattened into a `bytearray` with a one-cell wall border so
neighbour checks need no bounds tests; bidirectional BFS always
expands the smaller frontier, and one signed distance list serves both
sides so meeting the other frontier is a single list lookup.

Public sample: the two mazes from the brief give `8` then `-1`.
Local check 14 December 2026: 64 mazes of 120x120 (half open, half
30% walls) solved in 0.23 s, inside the 0.75 s hidden-test budget.
Stdlib only, deterministic, no network.
