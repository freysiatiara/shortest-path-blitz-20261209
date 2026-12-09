# Shortest Path Blitz — Fastest Solver

Entry for the make.fun bounty [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

![bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)
![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/freysiatiara/shortest-path-blitz-20261209/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/freysiatiara/shortest-path-blitz-20261209/reward.svg)

`main.py` (Python 3.13, standard library only) reads the single case in
`/input/<id>.in` and writes exact shortest-path answers to
`/output/<id>.out`, one per query (`-1` when unreachable).

How it is fast:

- Whole-file parse with `map(int, data.split())`.
- Edges packed into single ints (`v << 41 | w`) in adjacency lists.
- Queries grouped by distinct source; one search per source, stopping
  as soon as all of that source's targets are settled. Repeated
  `(s, t)` pairs are answered once when there are very many queries.
- Small integer weights (max ≤ 256) use Dial's circular buckets with a
  heap fallback if distances spread too far; larger weights use a
  binary-heap Dijkstra. Distances are exact Python integers.
