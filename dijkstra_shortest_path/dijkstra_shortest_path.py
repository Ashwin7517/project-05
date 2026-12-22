"""Shortest paths in a non-negative weighted graph."""
import argparse
import heapq


def build_graph(edges):
    """edges: list of (u, v, weight) for undirected edges."""
    graph = {}
    for u, v, w in edges:
        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, []).append((u, w))
    return graph


def shortest_path(graph, start, end=None):
    dist = {start: 0}
    prev = {}
    pq = [(0, start)]
    visited = set()
    while pq:
        d, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        if node == end:
            break
        for neighbor, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbor, float("inf")):
                dist[neighbor] = nd
                prev[neighbor] = node
                heapq.heappush(pq, (nd, neighbor))
    if end is not None and end not in dist:
        return None, []
    path = []
    cur = end
    while cur is not None and cur in dist:
        path.append(cur)
        cur = prev.get(cur)
    path.reverse()
    return dist.get(end, dist), path


def parse_edges(text):
    edges = []
    for token in text.split(","):
        if not token.strip():
            continue
        pair, weight = token.split(":")
        u, v = pair.split("-")
        edges.append((u.strip(), v.strip(), float(weight)))
    return edges


def main():
    p = argparse.ArgumentParser(description="Dijkstra shortest path")
    p.add_argument("--graph", required=True, help='e.g. "A-B:4,B-C:2,A-C:9"')
    p.add_argument("--start", required=True)
    p.add_argument("--end", required=True)
    a = p.parse_args()
    graph = build_graph(parse_edges(a.graph))
    cost, path = shortest_path(graph, a.start, a.end)
    print(f"Path: {' -> '.join(path) if path else 'unreachable'}")
    if cost is not None:
        print(f"Total cost: {cost:g}")


if __name__ == "__main__":
    main()
