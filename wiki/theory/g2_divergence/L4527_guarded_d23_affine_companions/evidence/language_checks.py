"""Finite reset, output-language and original-source controls for L4527."""

from __future__ import annotations

import json
from collections.abc import Hashable
from fractions import Fraction as Q
from pathlib import Path
from typing import Any, TypeVar

Vertex = TypeVar('Vertex', bound=Hashable)
State = tuple[int, int, int]
Graph = dict[Vertex, list[tuple[int, int, Vertex]]]


def require(condition: bool, message: str) -> None:
    """Keep mathematical checks active under optimization."""
    if not condition:
        raise ValueError(message)


def components(vertices: set[Vertex], edges: Graph[Vertex]) -> list[set[Vertex]]:
    """Return strongly connected components of a finite labelled graph."""
    order, seen = [], set()

    def visit(vertex: Vertex) -> None:
        if vertex in seen:
            return
        seen.add(vertex)
        for _e, _f, nxt in edges[vertex]:
            visit(nxt)
        order.append(vertex)

    for vertex in vertices:
        visit(vertex)
    reverse = {vertex: [] for vertex in vertices}
    for vertex in vertices:
        for _e, _f, nxt in edges[vertex]:
            reverse[nxt].append(vertex)
    seen.clear()
    result = []

    def collect(vertex: Vertex, component: set[Vertex]) -> None:
        if vertex in seen:
            return
        seen.add(vertex)
        component.add(vertex)
        for nxt in reverse[vertex]:
            collect(nxt, component)

    for vertex in reversed(order):
        if vertex not in seen:
            component = set()
            collect(vertex, component)
            result.append(component)
    return result


def cyclic(component: set[Vertex], edges: Graph[Vertex]) -> bool:
    """Detect a component containing a directed cycle."""
    return len(component) > 1 or any(
        nxt == vertex for vertex in component for _e, _f, nxt in edges[vertex]
    )


def table_graphs() -> tuple[
    dict[str, Any],
    dict[int, dict[int, int]],
    dict[int, tuple[set[State], Graph[State]]],
]:
    """Reconstruct every exact transition from the retained mathematical input."""
    data = json.loads(Path(__file__).with_name('machines.json').read_text())
    denominator = data['D']
    delta = {
        int(q): {int(e): r for e, r in row.items()} for q, row in data['delta'].items()
    }
    graphs = {}
    for name, rows in data['kernels'].items():
        unit = int(name)
        vertices = {tuple(row) for row in rows}
        edges = {}
        for state in vertices:
            c, b, q = state
            edges[state] = []
            for e, r in delta[q].items():
                f = (e + b) % 2
                next_c = c + f - e
                next_b = (
                    3**f * b + f * denominator - unit * denominator * Q(3) ** next_c * e
                ) / 2
                require(next_b.denominator == 1, 'integer transition numerator')
                nxt = next_c, next_b.numerator, r
                require(nxt in vertices, 'closed transition')
                edges[state].append((e, f, nxt))
        graphs[unit] = vertices, edges
    return data, delta, graphs


def language_checks() -> None:
    """Check all recurrent components, partial resets and output products."""
    _data, _delta, graphs = table_graphs()
    for unit, (vertices, edges) in graphs.items():
        recurrent = [
            comp for comp in components(vertices, edges) if cyclic(comp, edges)
        ]
        require(len(recurrent) == 1, 'unique cyclic component')
        component = recurrent[0]
        require(
            len(component) == (5 if unit in (13, 29) else 6), 'bottom component size'
        )
        require(
            all(nxt in component for v in component for _e, _f, nxt in edges[v]),
            'bottom closure',
        )
        current = component
        for letter in '01' if unit in (13, 29) else '011':
            current = {
                nxt for v in current for e, _f, nxt in edges[v] if e == int(letter)
            }
        require(len(current) == 1, 'nonempty partial-automaton reset')

        for depths, expected in (((2, 3), [3, 4]), ((2, 4), [3]), ((3, 4), [4])):
            language = {
                q: ({1: q + 1} if q < max(depths) else {})
                | ({0: 0} if q in depths else {})
                for q in range(max(depths) + 1)
            }
            product = {(v, q) for v in component for q in language}
            product_edges = {
                (v, q): [
                    (e, f, (nxt, language[q][f]))
                    for e, f, nxt in edges[v]
                    if f in language[q]
                ]
                for v, q in product
            }
            cycles = [
                comp
                for comp in components(product, product_edges)
                if cyclic(comp, product_edges)
            ]
            require(
                sorted(map(len, cycles)) == expected, 'complete output product cycles'
            )
            for cycle in cycles:
                internal = {
                    v: [(e, f, nxt) for e, f, nxt in product_edges[v] if nxt in cycle]
                    for v in cycle
                }
                require(
                    all(len(row) == 1 for row in internal.values()),
                    'no branching inside product cycle',
                )
                start = current_vertex = min(cycle)
                word = ''
                multiplier, carry = Q(1), Q(0)
                for _ in cycle:
                    e, _f, current_vertex = internal[current_vertex][0]
                    word += str(e)
                    multiplier *= Q(3**e, 2)
                    carry = (3**e * carry + e) / 2
                require(current_vertex == start, 'simple product cycle')
                model = '110' if len(cycle) == 3 else '1110'
                require(word in model + model, 'periodic input word')
                require(
                    multiplier > 1 and carry > 0, 'negative periodic rational realizer'
                )


def endpoint_checks() -> None:
    """Exhaust the smaller ordinary sources for the finite changed-target menu."""
    data, delta, _graphs = table_graphs()
    original, value, clock, q = 15775, 15775, 0, 0
    while clock < 9:
        value = (3 * value + 1) // 2 if value % 2 else value // 2
        clock += 1
    require(value == 67387, 'literal input prefix')
    targets = set()
    while value % 2 in delta[q]:
        for name, rows in data['kernels'].items():
            for c, b, state_q in rows:
                if state_q != q:
                    continue
                target = int(name) * Q(3) ** c * value + Q(b, data['D'])
                if target > 0 and target.denominator == 1:
                    targets.add(target.numerator)
        e = value % 2
        value = (3 * value + 1) // 2 if e else value // 2
        q = delta[q][e]
        clock += 1
    require(clock == 15 and len(targets) == 60, 'complete finite endpoint menu')

    known = {1, 2}
    for source in range(1, original):
        value, path = source, set()
        while value not in known and value not in path:
            path.add(value)
            value = (3 * value + 1) // 2 if value % 2 else value // 2
        known.update(path)
    require(known.isdisjoint(targets), 'all smaller forward closures miss every target')
