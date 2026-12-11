# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Ainzold88/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Ainzold88/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum spanning tree solver in Python 3.13 (standard library only).

`main.py` reads one weighted undirected graph from `/input/<id>.in` (first line
`n m`, then `m` lines of `u v w`) and writes the total weight of its minimum
spanning tree — or `-1` when the graph is not connected — to
`/output/<id>.out`.

How it is fast: the whole input is read as bytes and parsed with a single
`map(int, ...)`, edges are sorted once by weight, and Kruskal's algorithm runs
over an iterative union-find with path halving and union by size. Loops are
dropped before sorting, and the loop stops as soon as `n - 1` tree edges are
taken. All weights stay exact Python integers (never floats), so answers
beyond 2^63 are written in full.

Run it:

```
python3 main.py
```

Entered on [make.fun](https://make.fun/?ref=0wy36rh6&utm_source=github&utm_medium=referral&utm_campaign=bounty-entry)
