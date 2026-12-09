[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/GitGPT-jpg/knapsack-blitz-1209/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/GitGPT-jpg/knapsack-blitz-1209/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

A make.fun bounty entry: an exact Python 3.13 (standard library only) 0/1 knapsack solver. It reads the batch from `/input/<id>.in` and writes one optimal value per case to `/output/<id>.out`.

Per case it picks the cheapest exact method for the bound that case meets:

- everything fits: answer is the total value;
- small `n * W`: DP over capacities, after keeping only the top `floor(W/w)` values per weight, with each update a C-level `map` over list slices;
- small `n * total value`: DP over values (lightest weight per value), same map update;
- `n <= 34` with huge weights/values: meet in the middle with a Pareto-pruned half and binary search.

Verified locally against all four public examples, 400 brute-forced random cases, and hidden-test-shaped stress batches (20,000-item and meet-in-the-middle cases included), each well inside its time cap.

## Run

```bash
mkdir -p /tmp/in /tmp/out && cp case.in /tmp/in/
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/case.out
```
