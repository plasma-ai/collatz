"""Solver-free replay of a max-plus distinct-state graph witness."""

from __future__ import annotations

from collections import Counter
from itertools import pairwise
from typing import TypedDict


class Cell(TypedDict):
    """A prefix/suffix cell and its constant-exclusion path."""

    prefix: int
    suffix: list[int]
    number: int
    constant_block_path: list[int]


class Edge(TypedDict):
    """Two cells and paths to their crossed cells."""

    i: int
    j: int
    paths: list[list[int]]


class Witness(TypedDict):
    """The complete finite certificate."""

    cells: list[Cell]
    edges: list[Edge]


def require(ok: bool, msg: str) -> None:
    """Reject a failed mathematical obligation, also under python -O."""
    if not ok:
        raise ValueError(msg)


def verify(data: Witness) -> dict[str, int | list[int]]:
    """Check all literal paths and exhaust the finite coloring problem."""
    cells = data['cells']
    edges = data['edges']

    def check_path(p: list[int]) -> None:
        require(len(p) > 1, 'empty path')
        require(all(isinstance(x, int) and x > 0 for x in p), 'integer domain')
        require(all(x != 1 for x in p[:-1]), 'terminal guard')
        require(
            all(
                y == (x // 2 if x % 2 == 0 else (3 * x + 1) // 2)
                for x, y in pairwise(p)
            ),
            'T edge',
        )
        require({x % 2 for x in p[:-1]} == {0, 1}, 'both strictness controls')

    for c in cells:
        k, b = c['suffix']
        p = c['prefix']
        n = c['number']
        require(p >= 1 and k >= 0 and 0 <= b < 2**k, 'cell domain')
        require(n == p * 2**k + b, 'cell numeral')
        path = c['constant_block_path']
        check_path(path)
        require(path[0] == n, 'constant start')
        require(
            (path[-1] - b) % 2**k == 0 and (path[-1] - b) // 2**k >= 1,
            'constant same suffix',
        )
    adj = [set() for _ in cells]
    for e in edges:
        i, j = e['i'], e['j']
        require(0 <= j < i < len(cells), 'edge indices')
        a, b = cells[i], cells[j]
        ka, ba = a['suffix']
        kb, bb = b['suffix']
        cross = [a['prefix'] * 2**kb + bb, b['prefix'] * 2**ka + ba]
        paths = e['paths']
        require(len(paths) == 2, 'two comparison paths')
        for p in paths:
            check_path(p)
        require(
            Counter(p[0] for p in paths) == Counter([a['number'], b['number']]),
            'diagonal endpoints',
        )
        require(Counter(p[-1] for p in paths) == Counter(cross), 'cross endpoints')
        require(j not in adj[i], 'duplicate edge')
        adj[i].add(j)
        adj[j].add(i)

    def coloring(q: int) -> tuple[list[int] | None, int]:
        color = [-1] * len(cells)
        visits = 0

        def search(used: int) -> list[int] | None:
            nonlocal visits
            visits += 1
            uncolored = [i for i, v in enumerate(color) if v < 0]
            if not uncolored:
                return list(color)
            i = max(
                uncolored,
                key=lambda j: (
                    len({color[k] for k in adj[j] if color[k] >= 0}),
                    len(adj[j]),
                    -j,
                ),
            )
            forbidden = {color[j] for j in adj[i]}
            for c in range(min(used + 1, q)):
                if c in forbidden:
                    continue
                color[i] = c
                result = search(max(used, c + 1))
                if result is not None:
                    return result
            color[i] = -1
            return None

        return search(0), visits

    c3, v3 = coloring(3)
    c4, v4 = coloring(4)
    require(c3 is None, 'graph is three-colorable')
    require(c4 is not None, 'four-color calibration')
    require(
        all(c4[i] != c4[j] for i in range(len(cells)) for j in adj[i]),
        'four-color witness',
    )
    return {
        'vertices': len(cells),
        'edges': len(edges),
        'three_color_nodes': v3,
        'four_color_nodes': v4,
        'four_coloring': c4,
    }
