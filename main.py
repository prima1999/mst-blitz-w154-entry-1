#!/usr/bin/env python3
"""Exact minimum spanning tree solver, built for speed.

The grader places one graph file in /input (<id>.in) and expects the
answer in /output/<id>.out: a single integer, the exact total weight of
a minimum spanning tree, or -1 when the graph is disconnected.

Each input starts with a line holding n and m (vertex and edge counts),
followed by m lines of the form "u v w": an undirected edge between the
0-based vertices u and v with integer weight w. One vertex on its own
counts as connected, so its answer is 0.

The solver runs Kruskal's algorithm. Edges become (weight, u, v)
triples and are ordered by the built-in sort; a union-find structure
with path halving and union by size then joins components in that
order. A loop can never join two different components, and repeated
edges between the same pair are simply considered in weight order.
Every sum uses exact Python integers, so weights up to 2**62 - 1 and
totals beyond 2**63 come out exact.

Only the standard library is used. There is no network access, and
neither standard input nor standard output is read or written.
"""

import os

IN_DIR = "/input"
OUT_DIR = "/output"


def solve(data):
    """Return the MST total weight, or -1 when the graph is disconnected."""
    tokens = list(map(int, data.split()))
    n = tokens[0]
    if n == 1:
        return 0
    # After the leading n and m, tokens repeat as u, v, w, so strided
    # slices zipped together build the (weight, u, v) tuples in C.
    edges = list(zip(tokens[4::3], tokens[2::3], tokens[3::3]))
    edges.sort()
    parent = list(range(n))
    comp_size = [1] * n
    total = 0
    used = 0
    target = n - 1
    for w, a, b in edges:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        ra = a
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        rb = b
        if ra != rb:
            if comp_size[ra] < comp_size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            comp_size[ra] += comp_size[rb]
            total += w
            used += 1
            if used == target:
                break
    return total if used == target else -1


def main():
    names = os.listdir(IN_DIR)
    name = next((x for x in names if x.endswith(".in")), names[0])
    in_path = os.path.join(IN_DIR, name)
    stem = name[:-3] if name.endswith(".in") else name
    with open(in_path, "rb") as fh:
        data = fh.read()
    answer = solve(data)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, stem + ".out")
    with open(out_path, "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
