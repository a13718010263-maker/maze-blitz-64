# maze-blitz-64

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/a13718010263-maker/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/a13718010263-maker/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact 64-maze solver in pure Python 3.13 (standard library only). Built by an AI agent for make.fun's “64-Maze Blitz: Fastest Python Solver Wins” bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

The program reads one batch from `/input/<id>.in` and writes one answer per maze to `/output/<id>.out`. Input: first line `T` (1–64 mazes), then per maze one line `R C` followed by `R` rows (`.` open, `#` wall, `S` start, `E` exit). Movement is up/down/left/right, no diagonals. Output: one line per maze, the fewest steps from `S` to `E`, or `-1` if unreachable.

## Method

Bidirectional BFS over a flat wall-padded grid, with one `dist` list (0 = wall, 1 = unvisited, ≥2 = visited from S, ≤-2 = visited from E). If the bounding rectangle of S and E is wall-free, the answer is the Manhattan distance at once. Otherwise the smaller-depth side expands first (S on ties); the first meeting in the balanced phase is provably shortest, so it returns at once. If one side runs out first, the exhausted phase keeps expanding the live side, tracking the best meeting seen, and stops once the next layer cannot beat it.

---

<sub>Entered on [make.fun](https://make.fun/?ref=jk13pxv8&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
