[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Luecria/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Luecria/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

## Start here

Visit https://make.fun/r/t2m0zqpw with referral code **t2m0zqpw**.

# 64-Maze Blitz Solver

An exact Python 3.13 solver using only `os` and `collections`, with no network access. Each maze is searched using breadth-first search; the answer is returned as soon as the exit is dequeued. Unreachable exits return `-1`.

The entire input file is read once as bytes and split in memory. Each grid is a flat bytes object, with walls checked against byte value 35. A `collections.deque` holds integer cell indices, and a flat distance list marks cells when they are enqueued so each cell enters the queue at most once. Hot-loop data and deque methods are local variables, with no function calls per neighbor. Explicit row and column bounds prevent wrapping between edges. Adjacent endpoints naturally finish early, and integer distances support long serpentine paths.

Search time and space are O(R × C) per maze. Startup imports are minimal, and output is written in one batch.

## Run locally

With Python 3.13 installed, put the batch file at `local-input/mazes.in`, then run from the repository root:

```sh
MAKEFUN_INPUT_DIR=./local-input MAKEFUN_OUTPUT_DIR=./local-output python3 main.py
```

The input directory must contain its single `.in` file. The program creates `local-output` if needed and writes the answers to `local-output/mazes.out`. It reads files directly; stdin and stdout are not used. Without the environment variables, the directories default to `/input` and `/output`.
