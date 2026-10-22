"""Realize signed carry flows with fixed run maxima and bounded decorations."""

from __future__ import annotations

from collections import Counter, deque
from itertools import groupby


def longest_runs(word: tuple[int, ...]) -> tuple[int, int]:
    """Return the maximum lengths of zero and one runs."""
    answer = [0, 0]
    for bit, group in groupby(word):
        answer[bit] = max(answer[bit], sum(1 for _ in group))
    return answer[0], answer[1]


def force(carry: int, output: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Produce a prescribed constant output through the exact odd multiplier."""
    word = []
    for _ in range(length):
        bit = (output - carry) % 2
        word.append(bit)
        carry = (9 * bit + carry) // 2
    return carry, tuple(word)


def saturation(memory: int, bound: int) -> tuple[int, ...]:
    """The four run-setting blocks, connected back to the full carry root."""
    if memory < 1 or bound < max(8, memory + 4):
        raise ValueError('insufficient run bound')
    iz = (1,) + (0,) * bound + (1, 1, 0)
    io = (1,) * bound + (0, 1, 0)
    carry, zeros = force(1, 0, bound)
    oz = (0,) + zeros + ((1 - carry) % 2,) + (0,) * 4 + (1, 1, 0)
    carry, ones = force(3, 1, bound)
    oo = ones + (carry % 2,) + (0,) * 4 + (1, 1, 0)
    return (0, 1, 0) + iz + io + oz + oo + (1,) * (memory + 3)


def walk(word: tuple[int, ...], root: int, graph: tuple) -> tuple[list[int], int]:
    """Read a bit word through the graph, returning its edge path."""
    lookup = {(source, bit): i for i, (source, bit, _, _) in enumerate(graph)}
    order = []
    state = root
    for bit in word:
        edge = lookup[state, bit]
        order.append(edge)
        state = graph[edge][3]
    return order, state


def short_path(root: int, endpoint: int, graph: tuple) -> list[int]:
    """Find a shortest directed path, independently of any flow's support."""
    queue = deque([root])
    back = {root: None}
    outgoing: dict[int, list[int]] = {}
    for i, edge in enumerate(graph):
        outgoing.setdefault(edge[0], []).append(i)
    while endpoint not in back and queue:
        vertex = queue.popleft()
        for i in outgoing[vertex]:
            after = graph[i][3]
            if after not in back:
                back[after] = (vertex, i)
                queue.append(after)
    if endpoint not in back:
        raise ValueError('unreachable terminal vertex')
    reverse = []
    vertex = endpoint
    while vertex != root:
        item = back[vertex]
        if item is None:
            raise ValueError('broken path backtrace')
        vertex, edge = item
        reverse.append(edge)
    return reverse[::-1]


def balance(counts: list[int], graph: tuple) -> list[int]:
    """Compute outgoing minus incoming counts, permitting negative entries."""
    size = 1 + max(max(e[0], e[3]) for e in graph)
    result = [0] * size
    for count, (source, _, _, target) in zip(counts, graph, strict=True):
        result[source] += count
        result[target] -= count
    return result


def simple_cycles(counts: list[int], graph: tuple) -> list[list[int]]:
    """Decompose a nonnegative circulation, preserving integer multiplicities."""
    if min(counts) < 0 or any(balance(counts, graph)):
        raise ValueError('a nonnegative circulation is required')
    remaining = counts.copy()
    outgoing: dict[int, list[int]] = {}
    for i, edge in enumerate(graph):
        outgoing.setdefault(edge[0], []).append(i)
    answer = []
    while any(remaining):
        edge = next(i for i, count in enumerate(remaining) if count)
        vertex = graph[edge][0]
        seen: dict[int, int] = {}
        trail = []
        while vertex not in seen:
            seen[vertex] = len(trail)
            edge = next((i for i in outgoing[vertex] if remaining[i]), None)
            if edge is None:
                raise ValueError('circulation has an unbalanced dead end')
            trail.append(edge)
            vertex = graph[edge][3]
        cycle = trail[seen[vertex] :]
        count = min(remaining[i] for i in cycle)
        for i in cycle:
            remaining[i] -= count
        answer.extend([cycle] * count)
    return answer


def prepare_flow(
    counts: list[int], endpoint: int, root: int, graph: tuple, setting: list[int]
) -> tuple[int, list[list[int]], list[int]]:
    """Subtract fixed paths and make the remaining circulation nonnegative."""
    if len(counts) != len(graph) or any(type(x) is not int for x in counts):
        raise ValueError('signed integer edge-count vector required')
    expected = [int(v == root) - int(v == endpoint) for v in range(len(graph) // 2)]
    if balance(counts, graph) != expected:
        raise ValueError('signed flow has incorrect unit boundary')
    final = short_path(root, endpoint, graph)
    used = Counter(setting + final)
    residual = [x - used[i] for i, x in enumerate(counts)]
    shift = max(0, -min(residual))
    cycles = simple_cycles([x + shift for x in residual], graph)
    return shift, cycles, final


def realize(
    prepared: tuple[int, list[list[int]], list[int]],
    common: int,
    setting: list[int],
    circuit: list[int],
    graph: tuple,
    pump: int = 0,
) -> list[int]:
    """Build one contiguous path using circuits with at most one decoration."""
    shift, cycles, final = prepared
    ordinary = common - shift - len(cycles)
    if ordinary < 1 or pump < 0:
        raise ValueError('insufficient common circuits or negative pump')
    at: dict[int, int] = {}
    for j, edge in enumerate(circuit):
        at.setdefault(graph[edge][0], j)
    order = setting + circuit * pump
    for cycle in cycles:
        position = at[graph[cycle[0]][0]]
        order.extend(circuit[:position] + cycle + circuit[position:])
    order.extend(circuit * ordinary)
    order.extend(final)
    return order
