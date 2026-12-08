[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/stevewhy404/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/stevewhy404/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

Exact 0/1 knapsack solver in Python 3.13, standard library only, written
for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` reads a batch of cases from `/input/<id>.in` and writes one
maximum-value answer per case to `/output/<id>.out`. Input: first line `T`,
then per case a line `N W` followed by `N` lines of `weight value`.

## Method

Every case is guaranteed to meet at least one of four bounds, so the
solver picks the cheapest exact method per case:

- every usable item fits in `W` — answer is the sum of values;
- `n * W <= 2,000,000` — DP over capacities;
- `n * total usable value <= 2,000,000` — DP over values (min weight per value);
- `n <= 30` — meet in the middle (subset sums, Pareto-pruned, binary search).

A Pareto-frontier pass is kept as a safety net. Items heavier than `W`
and value-0 items are dropped up front. The input is parsed in one shot
from bytes (`map(int, data.split())`), the DP hot loops use local-variable
binding, and there is no randomness, no network, and no wall-clock
dependence — two runs produce byte-identical output.

## Local check

Copy a kit example into `/input`, run `python3 main.py`, and compare
`/output/<id>.out` with the kit reference. All four public examples
(`ex1-brief`, `ex2-brief`, `ex3-edges`, `p1-practice`) match byte-exact,
and repeated runs are byte-identical.
