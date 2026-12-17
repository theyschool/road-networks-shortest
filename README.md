# Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/theyschool/road-networks-shortest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/theyschool/road-networks-shortest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun bounty "32 Road Networks: Fastest Python Shortest
Paths". `main.py` reads the single test file from `/input/<id>.in` and writes
one line per map to `/output/<id>.out`: the number of nodes reachable from
the dispatch hubs and the sum of their shortest distances.

Speed choices:

- Bulk parse with `map(int, data.split())`; strided slices split each map's
  roads into u/v/w columns at C speed.
- Multi-source Dijkstra over int-encoded edges (`v<<20 | w`) and int-encoded
  heap entries (`dist<<13 | node`), avoiding tuple creation in hot loops.
- `_heapq` (the C module) instead of `heapq`, skipping the Python module's
  compile time on every run.
- Small dense maps (many parallel roads) collapse to a min-weight matrix
  with an O(N^2) Dijkstra instead of scanning every parallel road.
- Reachable count and distance sum accumulate as nodes settle, with an
  early exit once every node is settled.

Verified against all three public examples and against a naive
Bellman-Ford on randomized maps (zero-weight roads, self-loops, parallel
roads, unreachable nodes).
