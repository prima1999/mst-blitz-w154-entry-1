# mst-blitz-w154-entry-1

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/prima1999/mst-blitz-w154-entry-1/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/prima1999/mst-blitz-w154-entry-1/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver in pure Python 3.13 stdlib — Kruskal with union-find, reads /input, writes /output.

`main.py` reads the single graph file in `/input` (`<id>.in`: first line `n m`, then `m` lines of `u v w` with 0-based endpoints) and writes the exact minimum spanning tree total weight to `/output/<id>.out` as one integer, or `-1` when the graph is disconnected. A one-vertex graph answers `0`. Edges are sorted by weight with the built-in sort on `(weight, u, v)` triples and merged with a union-find using path halving and union by size, so loops and repeated edges are handled naturally and all arithmetic stays in exact Python integers (weights up to 2^62 - 1, totals past 2^63). Standard input and standard output are not used.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0x-down&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
