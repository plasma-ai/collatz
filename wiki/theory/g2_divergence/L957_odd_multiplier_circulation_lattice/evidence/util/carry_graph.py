"""Exact finite odd-multiplier graphs; no solver dependency."""

from __future__ import annotations

from collections import deque


def reverse_bits(value: int, width: int) -> int:
    """Reverse exactly width binary digits, including leading zeros."""
    result = 0
    for _ in range(width):
        result = 2 * result + value % 2
        value //= 2
    return result


def carry_state(vertex: int, multiplier: int, memory: int) -> tuple[int, int, int]:
    """Convert a partition vertex to the two reading memories and carry."""
    modulus = 1 << memory
    return (
        reverse_bits(vertex // multiplier, memory),
        reverse_bits(vertex % modulus, memory),
        vertex // modulus,
    )


def edges(multiplier: int, memory: int) -> tuple[tuple[int, int, int, int], ...]:
    """Edge index R records source, input bit, output bit and target."""
    modulus = 1 << memory
    size = multiplier * modulus
    return tuple(
        (
            r % size,
            r // size,
            (r // size * multiplier + (r % size) // modulus) % 2,
            r // 2,
        )
        for r in range(2 * size)
    )


def reachable(size: int, graph: tuple, reverse: bool = False) -> set[int]:
    """Return all vertices reachable from zero in the indicated direction."""
    adjacency = [[] for _ in range(size)]
    for source, _, _, target in graph:
        a, b = (target, source) if reverse else (source, target)
        adjacency[a].append(b)
    seen = {0}
    queue = deque([0])
    while queue:
        for after in adjacency[queue.popleft()]:
            if after not in seen:
                seen.add(after)
                queue.append(after)
    return seen


def bits(value: int) -> tuple[int, ...]:
    """Return all canonical positive binary digits in low-to-high order."""
    if value < 1:
        raise ValueError('a canonical positive word is required')
    return tuple(int(bit) for bit in bin(value)[2:][::-1])


def profile(value: int, memory: int) -> tuple[int, ...]:
    """Initial one-hot bit, transition counts, final one-hot memory state."""
    modulus = 1 << memory
    word = bits(value)
    result = [0] * (2 + 3 * modulus)
    q = word[0]
    result[q] = 1
    for bit in word[1:]:
        result[2 + 2 * q + bit] += 1
        q = (2 * q + bit) % modulus
    result[2 + 2 * modulus + q] = 1
    return tuple(result)


def euler_trail(counts: list[int], graph: tuple, root: int, endpoint: int) -> list[int]:
    """Validate unit boundary balance and realize every edge multiplicity."""
    if len(counts) != len(graph) or any(type(x) is not int or x < 0 for x in counts):
        raise ValueError('nonnegative integral edge counts required')
    size = 1 + max(max(edge[0], edge[3]) for edge in graph)
    if not 0 <= root < size or not 0 <= endpoint < size:
        raise ValueError('invalid boundary vertex')
    balance = [0] * size
    outgoing = [[] for _ in range(size)]
    for i, ((source, _, _, target), count) in enumerate(
        zip(graph, counts, strict=True)
    ):
        balance[source] += count
        balance[target] -= count
        outgoing[source].append(i)
    expected = [int(v == root) - int(v == endpoint) for v in range(size)]
    if balance != expected:
        raise ValueError('boundary balance failed')
    remaining = counts.copy()
    stack = [(root, None)]
    reverse = []
    while stack:
        vertex = stack[-1][0]
        edge = next((i for i in outgoing[vertex] if remaining[i]), None)
        if edge is None:
            _, used = stack.pop()
            if used is not None:
                reverse.append(used)
        else:
            remaining[edge] -= 1
            stack.append((graph[edge][3], edge))
    order = list(reversed(reverse))
    if any(remaining) or len(order) != sum(counts):
        raise ValueError('support is not one rooted Euler trail')
    state = root
    for i in order:
        if graph[i][0] != state:
            raise ValueError('noncontiguous reconstructed trail')
        state = graph[i][3]
    if state != endpoint:
        raise ValueError('incorrect final vertex')
    return order


def annihilator_rows(multiplier: int, memory: int) -> list[dict[int, int]]:
    """Build exact rows for the two edge costs and carry-vertex potential."""
    modulus = 1 << memory
    rows = []
    for r in range(2 * multiplier * modulus):
        row: dict[int, int] = {}
        for column, coefficient in (
            (r // multiplier, 1),
            (2 * modulus + r % (2 * modulus), 1),
            (4 * modulus + r % (multiplier * modulus), -1),
            (4 * modulus + r // 2, 1),
        ):
            row[column] = row.get(column, 0) + coefficient
        rows.append({column: value for column, value in row.items() if value})
    return rows


def modular_rank(rows: list[dict[int, int]], prime: int) -> int:
    """Exact elimination over a declared prime field, providing a rank lower bound."""
    basis: dict[int, dict[int, int]] = {}
    for row in rows:
        reduced = {
            column: value % prime for column, value in row.items() if value % prime
        }
        while reduced:
            pivot = min(reduced)
            if pivot in basis:
                factor = reduced[pivot]
                for column, value in basis[pivot].items():
                    updated = (reduced.get(column, 0) - factor * value) % prime
                    if updated:
                        reduced[column] = updated
                    else:
                        reduced.pop(column, None)
            else:
                scale = pow(reduced[pivot], -1, prime)
                basis[pivot] = {
                    column: value * scale % prime for column, value in reduced.items()
                }
                break
    return len(basis)
