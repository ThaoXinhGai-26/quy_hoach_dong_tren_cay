#!/usr/bin/env python3
"""Maximum independent set on a tree, with a reconstructed optimal set."""

from __future__ import annotations

import sys
from collections import deque
from collections.abc import Sequence


def max_independent_set_tree(
    n: int, edges: Sequence[tuple[int, int]], root: int = 1
) -> tuple[int, list[int]]:
    """Return the maximum size and one corresponding set of 1-based vertices."""
    if n < 1:
        raise ValueError("n must be at least 1")
    if not 1 <= root <= n:
        raise ValueError("root must be between 1 and n")
    if len(edges) != n - 1:
        raise ValueError("a tree with n vertices must have exactly n - 1 edges")

    graph = [[] for _ in range(n + 1)]
    for u, v in edges:
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError("edge endpoints must be between 1 and n")
        if u == v:
            raise ValueError("self-loops are not allowed")
        graph[u].append(v)
        graph[v].append(u)

    parent = [-1] * (n + 1)
    parent[root] = 0
    order = []
    pending = deque([root])

    while pending:
        u = pending.popleft()
        order.append(u)
        for v in graph[u]:
            if v == parent[u]:
                continue
            if parent[v] != -1:
                raise ValueError("the input graph must be a tree")
            parent[v] = u
            pending.append(v)

    if len(order) != n:
        raise ValueError("the input graph must be connected")

    dp_not_taken = [0] * (n + 1)
    dp_taken = [0] * (n + 1)
    for u in reversed(order):
        dp_taken[u] = 1
        for v in graph[u]:
            if parent[v] == u:
                dp_not_taken[u] += max(dp_not_taken[v], dp_taken[v])
                dp_taken[u] += dp_not_taken[v]

    chosen = []
    pending_states = [(root, False)]
    while pending_states:
        u, parent_taken = pending_states.pop()
        take_u = not parent_taken and dp_taken[u] > dp_not_taken[u]
        if take_u:
            chosen.append(u)
        for v in graph[u]:
            if parent[v] == u:
                pending_states.append((v, take_u))

    chosen.sort()
    return max(dp_not_taken[root], dp_taken[root]), chosen


def main() -> int:
    tokens = sys.stdin.buffer.read().split()
    try:
        values = [int(token) for token in tokens]
        if not values:
            raise ValueError("missing number of vertices")

        n = values[0]
        if n < 1:
            raise ValueError("n must be at least 1")
        expected = 1 + 2 * (n - 1)
        if len(values) != expected:
            raise ValueError(f"expected {expected} integers, got {len(values)}")

        edges = [
            (values[i], values[i + 1])
            for i in range(1, len(values), 2)
        ]
        size, chosen = max_independent_set_tree(n, edges)
    except ValueError as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2

    print(size)
    print(*chosen)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
