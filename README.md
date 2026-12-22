# project-05: Algorithms

Step-by-step algorithm demos for sorting, graphs, and optimization.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [sorting_steps](sorting_steps/) | Run bubble, insertion, or merge sort and print every intermediate state. | `cd sorting_steps && python3 sorting_steps.py --help` |
| [dijkstra_shortest_path](dijkstra_shortest_path/) | Find the shortest path in a weighted graph with a priority queue and reconstruct the route. | `cd dijkstra_shortest_path && python3 dijkstra_shortest_path.py --help` |
| [knapsack_solver](knapsack_solver/) | Solve the 0/1 knapsack problem with dynamic programming and show chosen items. | `cd knapsack_solver && python3 knapsack_solver.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
