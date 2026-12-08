#!/usr/bin/env python3
"""Exact 0/1 knapsack solver for the make.fun Knapsack Blitz bounty.

Reads one batch from /input/<id>.in (the only file in /input) and writes
one maximum-value answer per case to /output/<id>.out.

Per case the cheapest exact method is picked from the four bounds the
competition guarantees:
  * every usable item fits            -> sum of values
  * n * W <= 2,000,000                -> DP over capacities
  * n * total usable value <= 2e6     -> DP over values
  * n <= 30                           -> meet in the middle
A Pareto-frontier pass is kept as a safety net for any case that meets
none of the bounds (the rules say that cannot happen).

Standard library only, no network, deterministic.
"""

import bisect
import os

CAP_LIMIT = 2_000_000


def dp_capacity(items, W):
    """Max value with capacity W; items is a list of (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        d = dp  # local binding: the inner loop is the hot path
        for c in range(W, w - 1, -1):
            nv = d[c - w] + v
            if nv > d[c]:
                d[c] = nv
    return dp[W]


def dp_value(items, W, total_v):
    """Min weight achieving each value; answer is the largest value
    whose cheapest weight fits in W."""
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        if v == 0:
            continue
        d = dp  # local binding: the inner loop is the hot path
        for s in range(total_v, v - 1, -1):
            nw = d[s - v] + w
            if nw < d[s]:
                d[s] = nw
    best = 0
    for s in range(total_v, -1, -1):
        if dp[s] <= W:
            best = s
            break
    return best


def _subsets_pruned(part, W):
    """All (weight, value) subset sums of part with weight <= W,
    pruned to the Pareto frontier sorted by weight."""
    subs = [(0, 0)]
    for w, v in part:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    subs.sort()
    pruned = []
    best = -1
    for sw, sv in subs:
        if sv > best:
            pruned.append((sw, sv))
            best = sv
    return pruned


def meet_in_middle(items, W):
    """Exact meet in the middle; only used when len(items) <= 30."""
    n = len(items)
    half = n // 2
    left = _subsets_pruned(items[:half], W)
    right = _subsets_pruned(items[half:], W)
    rw = [w for w, _ in right]
    rv = [v for _, v in right]
    ans = 0
    for sw, sv in left:
        i = bisect.bisect_right(rw, W - sw) - 1
        if i >= 0:
            tot = sv + rv[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    """Exact Pareto-frontier DP; safety net, no bound assumed."""
    frontier = [(0, 0)]
    for w, v in items:
        merged = frontier + [(sw + w, sv + v)
                             for sw, sv in frontier if sw + w <= W]
        merged.sort()
        pruned = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                pruned.append((sw, sv))
                best = sv
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    """items: usable (weight <= W, value > 0) items of one case."""
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v

    cap_cost = n * W
    val_cost = n * total_v
    mitm_cost = (1 << (n // 2 + 1)) if n <= 30 else None

    best_cost = None
    method = None
    if cap_cost <= CAP_LIMIT:
        best_cost, method = cap_cost, 0
    if val_cost <= CAP_LIMIT and (best_cost is None or val_cost < best_cost):
        best_cost, method = val_cost, 1
    if mitm_cost is not None and (best_cost is None
                                  or mitm_cost < best_cost):
        best_cost, method = mitm_cost, 2

    if method == 0:
        return dp_capacity(items, W)
    if method == 1:
        return dp_value(items, W, total_v)
    if method == 2:
        return meet_in_middle(items, W)
    return pareto(items, W)


def main():
    in_dir = "/input"
    # the batch file is the only *.in file in /input
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))

    pos = 0
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n_in = nums[pos]
        W = nums[pos + 1]
        pos += 2
        if W == 0 or n_in == 0:
            # still consume the item pairs
            pos += 2 * n_in
            out.append("0")
            continue
        items = []
        for _ in range(n_in):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))

    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
