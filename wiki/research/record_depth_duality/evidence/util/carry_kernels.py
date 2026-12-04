"""Complete cyclic carry kernels and their bounded return graphs for L7971."""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import combinations, product
from math import prod

from .native import require


def driver(n: int) -> tuple[int, ...]:
    """Return the exact anchored critical exponent prefix."""
    sums = [0] + [(3**j).bit_length() for j in range(1, n + 1)]
    return tuple(sums[j + 1] - sums[j] for j in range(n))


def characteristic(q: int) -> tuple[int, ...]:
    """Remove only the initial anchored B."""
    return driver(q + 1)[1:]


def weights(word: tuple[int, ...]) -> tuple[list[int], int]:
    """Return the B correction weights and signed return determinant."""
    total, prefix = sum(word), 0
    result = []
    for i, exponent in enumerate(word):
        prefix += exponent
        if exponent == 2:
            result.append(3**i * 2 ** (total - prefix))
    return result, 3 ** len(word) - 2**total


def rational_trace(word: tuple[int, ...], x: Fraction) -> list[Fraction]:
    """Replay a fixed pole using native residues, checking every guard."""
    result = [x]
    for exponent in word:
        residue = x.numerator * pow(x.denominator, -1, 3) % 3
        if exponent == 1:
            require(residue == 0, 'rational A guard', x)
            x = 2 * x / 3
        else:
            x = (4 * x + (0, -1, 1)[residue]) / 3
        result.append(x)
    require(result[-1] == result[0], 'rational fixed pole', word)
    return result


def basis_data(
    word: tuple[int, ...],
) -> tuple[list[int], list[int], list[int], int, int, Fraction, Fraction]:
    """Compute the cyclic carry basis and exact closure bound."""
    require(word and word[0] == 2 and set(word) <= {1, 2}, 'word domain')
    positions = [i for i, exponent in enumerate(word) if exponent == 2]
    q, b = len(word), len(positions)
    gaps = [(positions[(i + 1) % b] - positions[i]) % q or q for i in range(b)]
    aa, bb = [3**g for g in gaps], [2 ** (g + 1) for g in gaps]
    h, determinant = weights(word)
    require(sum(gaps) == q and prod(aa) - prod(bb) == determinant, 'determinant')
    require(determinant != 0, 'nonzero determinant')
    for i in range(b):
        require(
            (aa[i] * h[i] - bb[i] * h[(i + 1) % b]) % determinant == 0,
            'cyclic basis row',
            i,
        )
    gain, error = Fraction(1), Fraction(0)
    for i in [*range(1, b), 0]:
        gain *= Fraction(bb[i - 1], aa[i])
        error = (bb[i - 1] * error + 2) / aa[i]
    require(gain == Fraction(2 ** sum(word), 3 ** len(word)), 'one-turn gain')
    bound = error / abs(1 - gain)
    return aa, bb, h, determinant, bound.numerator // bound.denominator, gain, error


def interval(numerator: int, denominator: int) -> range:
    """All integers t with |denominator*t - numerator| <= 2."""
    return range(-(-(numerator - 2) // denominator), (numerator + 2) // denominator + 1)


def kernel(
    word: tuple[int, ...],
) -> tuple[
    set[tuple[int, ...]], dict[tuple[int, ...], int], dict[tuple[int, ...], int]
]:
    """Enumerate every bounded correction code through its unique carries."""
    aa, bb, h, determinant, bound, _, _ = basis_data(word)
    b, vectors, carries = len(aa), set(), {}
    z = [0] * b

    def visit(i: int) -> None:
        if i == b:
            v0 = aa[0] * z[0] - bb[-1] * z[-1]
            if abs(v0) > 2:
                return
            vector = (v0, *(aa[j] * z[j] - bb[j - 1] * z[j - 1] for j in range(1, b)))
            require(
                sum(a * t for a, t in zip(vector, h)) % determinant == 0,
                'kernel membership',
            )
            for sign in (-1, 1):
                signed = tuple(sign * t for t in vector)
                vectors.add(signed)
                carries[signed] = sign * z[0]
            return
        for value in interval(bb[i - 1] * z[i - 1], aa[i]):
            z[i] = value
            visit(i + 1)

    for source in range(bound + 1):
        z[0] = source
        visit(1)
    offsets = {v: sum(a * t for a, t in zip(v, h)) // determinant for v in vectors}
    return vectors, offsets, carries


def compatible(u: tuple[int, ...], v: tuple[int, ...]) -> bool:
    """Test existence of a common correction baseline for three paths."""
    return all(max(0, a, b) - min(0, a, b) <= 2 for a, b in zip(u, v))


def compatible_pairs(
    word: tuple[int, ...],
    vectors: set[tuple[int, ...]],
    offsets: dict[tuple[int, ...], int],
) -> list[tuple[int, ...]]:
    """Enumerate and replay every compatible distinct-pole code pair."""
    result = []
    h, determinant = weights(word)
    for u, v in combinations(sorted(vectors), 2):
        if (
            not offsets[u]
            or not offsets[v]
            or offsets[u] == offsets[v]
            or not compatible(u, v)
        ):
            continue
        baseline = [-1 - min(0, a, b) for a, b in zip(u, v)]
        x = Fraction(sum(a * t for a, t in zip(baseline, h)), determinant)
        poles = sorted((x, x + offsets[u], x + offsets[v]))
        traces = [rational_trace(word, pole) for pole in poles]
        for values in zip(*traces):
            require(values[0] < values[1] < values[2], 'ordered relative pole traces')
            require(
                all((value - values[0]).denominator == 1 for value in values),
                'integer relative traces',
            )
        result.append(tuple(int(pole - poles[0]) for pole in poles))
    return result


def boundary_graph(word: tuple[int, ...]) -> dict[int, set[int]]:
    """Enumerate the entire bounded relation between consecutive block cuts."""
    aa, bb, _, _, bound, _, _ = basis_data(word)
    edges = {}
    for source in range(-bound, bound + 1):
        states = {source}
        for i in range(1, len(aa)):
            states = {t for z in states for t in interval(bb[i - 1] * z, aa[i])}
            if not states:
                break
        row = {
            t for z in states for t in interval(bb[-1] * z, aa[0]) if abs(t) <= bound
        }
        if row:
            edges[source] = row
    return edges


def nontrivial_cycle_vertices(edges: dict[int, set[int]]) -> int:
    """Count vertices left by topological elimination after removing loops."""
    vertices = set(edges) | {t for row in edges.values() for t in row}
    indegrees = dict.fromkeys(vertices, 0)
    for x, row in edges.items():
        for y in row:
            if y != x:
                indegrees[y] += 1
    todo = deque(x for x in vertices if not indegrees[x])
    removed = 0
    while todo:
        x = todo.popleft()
        removed += 1
        for y in edges.get(x, ()):
            if y != x:
                indegrees[y] -= 1
                if not indegrees[y]:
                    todo.append(y)
    return len(vertices) - removed


def run() -> None:
    """Check all finite carry certificates stated in L7971."""
    expected = {
        5: (3, 14, 9, {0, -18, -16, -5, -2, 2, 5, 16, 18}, 6),
        12: (7, 122, 11, {0, -40, -38, -36, -4, -2, 2, 4, 36, 38, 40}, 6),
        41: (24, 513, 5, {0, -5, -2, 2, 5}, 0),
        53: (31, 3592, 5, {0, -4, -2, 2, 4}, 0),
        306: (179, 42701, 5, {0, -5, -2, 2, 5}, 0),
        665: (389, 2169450, 5, {0, -4, -2, 2, 4}, 0),
    }
    for q, (b, bound, size, offset_set, pair_count) in expected.items():
        word = characteristic(q)
        aa, _, h, determinant, actual_bound, _, _ = basis_data(word)
        vectors, offsets, carries = kernel(word)
        pairs = compatible_pairs(word, vectors, offsets)
        require(
            (len(aa), actual_bound, len(vectors)) == (b, bound, size),
            'kernel census',
            q,
        )
        require(
            set(offsets.values()) == offset_set and len(pairs) == pair_count,
            'compatible pairs',
            q,
        )
        if q <= 12:
            brute = {
                v
                for v in product(range(-2, 3), repeat=b)
                if sum(a * t for a, t in zip(v, h)) % determinant == 0
            }
            require(vectors == brute, 'full correction cube comparison', q)
        if q in (41, 53, 306):
            edges = boundary_graph(word)
            required_edges = {x: {x} for x in range(-2, 3)}
            for x in {41: (16, 17, 18), 53: (16, 17), 306: ()}[q]:
                required_edges[x] = {x + 1}
                required_edges[-x] = {-x - 1}
            require(edges == required_edges, 'complete bounded boundary graph', q)
            require(
                nontrivial_cycle_vertices(edges) == 0, 'nonconstant carry cycles', q
            )
            require(
                set(carries.values()) == set(range(-2, 3)),
                'one code per fixed boundary',
                q,
            )
            # The exact bound stays unchanged for every power; check the identity
            # on several powers in addition to the geometric-series proof.
            _, _, _, _, _, gain, error = basis_data(word)
            for r in (2, 3, 5):
                repeated = error * sum(gain**i for i in range(r)) / abs(1 - gain**r)
                require(
                    repeated == error / abs(1 - gain), 'power-invariant bound', q, r
                )
