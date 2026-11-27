"""Integer multirow transport, commuting matrices, and bounded-mode tests."""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import product

from .corrected_gap_graphs import graph_cycles
from .selection_probe import orbit, require


def coefficient_step(q: Sequence[int], vector: Sequence[int], e: int) -> list[int]:
    """Apply the exact integer source-coefficient update for one branch."""
    return [vector[i - 1] + (e - q[i]) * vector[i] for i in range(len(q))]


def dot(x: Sequence[int], y: Sequence[int]) -> int:
    """Evaluate the integer pairing of two coefficient vectors."""
    return sum((a * b for a, b in zip(x, y)))


def iterate(q: Sequence[int], vector: Sequence[int], word: Sequence[int]) -> list[int]:
    """Transport a coefficient vector along the prescribed binary word."""
    for e in word:
        vector = coefficient_step(q, vector, e)
    return vector


def local_checks() -> int:
    """Verify literal multirow transfer on the complete declared finite fixtures."""
    count = 0
    for s, start in [
        (1, 1),
        (5, 19),
        (13, 131),
        (119, 125),
        (283, 821),
        (71, 3985),
        (2617, 10339),
    ]:
        source = orbit(s, start)
        q = [x % 2 for x in source]
        p, k = (len(q), sum(q))
        for j in range(p):
            basis = [int(i == j) for i in range(p)]
            require(
                iterate(q, basis, [0] * (p - k) + [1] * k) == basis,
                'source-type coefficient monodromy is identity',
            )
            require(
                iterate(q, basis, [0, 1]) == iterate(q, basis, [1, 0]),
                'coefficient generators commute',
            )
            for h in range(p):
                vector = [int(i == j) - 3 * int(i == h) for i in range(p)]
                for c in range(-2, 3):
                    y = dot(source, vector) + c * s
                    if y <= 0:
                        continue
                    e = y % 2
                    next_vector = coefficient_step(q, vector, e)
                    cp_num = (1 + 2 * e) * c + e - dot(q, vector)
                    require(cp_num % 2 == 0, 'integer scalar correction')
                    cp = cp_num // 2
                    yp = (3 * y + s) // 2 if e else y // 2
                    require(
                        yp == dot(source, next_vector) + cp * s,
                        'literal multirow transfer',
                    )
                    count += 1
    return count


def small_charpolynomial_tests() -> int:
    """Check source-type monodromy on every basis vector through length nine."""
    count = 0
    for p in range(2, 10):
        for q in product((0, 1), repeat=p):
            k = sum(q)
            if not 0 < k < p:
                continue
            for j in range(p):
                basis = [int(i == j) for i in range(p)]
                require(
                    iterate(q, basis, [0] * (p - k) + [1] * k) == basis,
                    'all-pattern characteristic identity',
                )
            count += 1
    return count


def nullspace(matrix: Sequence[Sequence[int | Fraction]]) -> list[list[Fraction]]:
    """Compute the exact rational kernel with free-coordinate basis vectors."""
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = (len(a), len(a[0]))
    pivots = []
    r = 0
    for col in range(n):
        pivot = next((i for i in range(r, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = (a[pivot], a[r])
        scale = a[r][col]
        a[r] = [x / scale for x in a[r]]
        for i in range(m):
            if i != r and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        pivots.append(col)
        r += 1
        if r == m:
            break
    free = [j for j in range(n) if j not in pivots]
    basis = []
    for j in free:
        v = [Fraction(0)] * n
        v[j] = 1
        for i, col in enumerate(pivots):
            v[col] = -a[i][j]
        basis.append(v)
    return basis


def cyclotomic_test() -> dict[str, object]:
    """Compute the saturated exceptional lattice and all its bounded native cycles."""
    s = 119
    source = orbit(s, 125)
    q = [n % 2 for n in source]
    p = len(q)
    columns = []
    for j in range(p):
        v = [int(i == j) for i in range(p)]
        bv = coefficient_step(q, v, 0)
        b2v = coefficient_step(q, bv, 0)
        columns.append([a + b + c for a, b, c in zip(v, bv, b2v)])
    basis = nullspace([[columns[j][i] for j in range(p)] for i in range(p)])
    require(len(basis) == 2, 'Phi3 eigenspace dimension')
    require(
        all(x.denominator == 1 for v in basis for x in v), 'integral saturated basis'
    )
    basis = [[int(x) for x in v] for v in basis]
    heights = [dot(source, v) for v in basis]
    for v in basis:
        bv = coefficient_step(q, v, 0)
        require(
            7 * dot(source, v) == -s * dot(q, [2 * x + 3 * y for x, y in zip(bv, v)]),
            'seventh-denominator height identity',
        )
    require(heights == [17, 85], 'exact exceptional-sector height lattice')
    all_values = set(range(17, max(source), 17))
    cycles = graph_cycles(s, all_values)
    require(
        all(2 * sum(x % 2 for x in v) <= len(v) for v in cycles),
        'exceptional sector has no smaller heavy output on 119',
    )
    target = orbit(s, 161)
    require(any(n % 17 for n in target), '119 target cannot use exceptional sector')
    return {
        's': s,
        'source': 125,
        'basis': basis,
        'heights': heights,
        'cycles': cycles,
        'target_min': 161,
        'target_type': [len(target), sum(n % 2 for n in target)],
    }


def exceptional_pattern_test() -> dict[int, int]:
    """Check the exact exceptional-space dimension for every short source pattern."""
    counts = {0: 0, 2: 0}
    for p in range(2, 10):
        for q in product((0, 1), repeat=p):
            k = sum(q)
            if not 0 < k < p:
                continue
            columns = []
            for j in range(p):
                v = [int(i == j) for i in range(p)]
                bv = coefficient_step(q, v, 0)
                b2v = coefficient_step(q, bv, 0)
                columns.append([a + b + c for a, b, c in zip(v, bv, b2v)])
            dimension = len(
                nullspace([[columns[j][i] for j in range(p)] for i in range(p)])
            )
            require(
                dimension == (2 if (2 * p - k) % 6 == 0 else 0),
                'exact exceptional-space criterion',
            )
            counts[dimension] += 1
    return counts


def four_integer_controls() -> list[dict[str, object]]:
    """Check coefficient monodromy and literal transfer on all four native controls."""
    result = []
    for multiplier, offset, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        source = []
        x = start
        while x not in source:
            source.append(x)
            x = (multiplier * x + offset) // 2 if x % 2 else x // 2
            require(len(source) < 100, 'declared integer control cycle')
        require(x == start, 'native control closure')
        q = [n % 2 for n in source]
        p = len(q)
        k = sum(q)
        h = (multiplier - 1) // 2

        def update(
            v: Sequence[int], e: int, h: int = h, q: Sequence[int] = q, p: int = p
        ) -> list[int]:
            """Apply the native multiplier coefficient update."""
            return [v[i - 1] + h * (e - q[i]) * v[i] for i in range(p)]

        for j in range(p):
            basis = [int(i == j) for i in range(p)]
            v = basis[:]
            for e in [0] * (p - k) + [1] * k:
                v = update(v, e)
            require(v == basis, 'native multiplier coefficient monodromy')
        checks = 0
        for i in range(p):
            for j in range(p):
                v = [int(t == i) - int(t == j) for t in range(p)]
                for c in range(-2, 3):
                    y = dot(source, v) + c * offset
                    if y <= 0:
                        continue
                    e = y % 2
                    num = (1 + 2 * h * e) * c + e - dot(q, v)
                    require(num % 2 == 0, 'native integer correction')
                    yp = (multiplier * y + offset) // 2 if e else y // 2
                    require(
                        yp == dot(source, update(v, e)) + num // 2 * offset,
                        'native transfer',
                    )
                    checks += 1
        result.append(
            {
                'multiplier': multiplier,
                'offset': offset,
                'start': start,
                'labels': source,
                'type': [p, k],
                'checks': checks,
            }
        )
    return result


def trace_growth(
    s: int, start: int, target_start: int, rounds: int = 8
) -> dict[str, object]:
    """Replay an actual cycle while tracking its unrepaired integer coefficients."""
    source = orbit(s, start)
    q = [n % 2 for n in source]
    p = len(q)
    target = orbit(s, target_start)
    word = [n % 2 for n in target]
    from .correction_costs import costs

    witness = costs(s, source, 64, False)[target_start]
    _, x, z, a, c = witness
    vector = [0] * p
    vector[source.index(x)] += 1
    vector[source.index(z)] -= 3**a
    initial = vector[:]
    checkpoints = []
    for turn in range(rounds):
        for y in target:
            require(dot(source, vector) + c * s == y, 'retained target label')
            e = y % 2
            cp_num = (1 + 2 * e) * c + e - dot(q, vector)
            require(cp_num % 2 == 0, 'trace correction integral')
            c = cp_num // 2
            vector = coefficient_step(q, vector, e)
        checkpoints.append(
            {
                'round': turn + 1,
                'l1': sum(abs(x) for x in vector),
                'correction': c,
                'label': dot(source, vector) + c * s,
            }
        )
    return {
        's': s,
        'source': start,
        'source_type': [p, sum(q)],
        'target': target_start,
        'target_type': [len(word), sum(word)],
        'initial_vector': initial,
        'checkpoints': checkpoints,
    }


def formal_order_test() -> dict[str, str]:
    """Check the nonzero scalar commutator of the formal branch updates."""
    source = orbit(5, 19)
    q = [n % 2 for n in source]
    v = [1, 0, 0, 0, 0]
    c = Fraction(0)

    def formal(word: Sequence[int]) -> tuple[list[int], Fraction]:
        """Apply a formal branch word while retaining its scalar correction."""
        vc = v[:]
        cc = c
        for e in word:
            cc = ((1 + 2 * e) * cc + e - dot(q, vc)) / 2
            vc = coefficient_step(q, vc, e)
        return (vc, cc)

    v01, c01 = formal([0, 1])
    v10, c10 = formal([1, 0])
    require(
        v01 == v10 and c01 - c10 == Fraction(1, 4),
        'order survives as one-quarter scalar commutator',
    )
    return {'c01': str(c01), 'c10': str(c10), 'difference': str(c01 - c10)}
