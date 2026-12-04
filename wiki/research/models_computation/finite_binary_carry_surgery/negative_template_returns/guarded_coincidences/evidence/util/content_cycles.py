"""First tests of content-cycle compression and exact native controls."""

from __future__ import annotations

from fractions import Fraction as F

from .common import require


def split(n: int) -> tuple[int, int, int]:
    """Return the core and the valuations at two and three."""
    a = b = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    while n % 3 == 0:
        n //= 3
        b += 1
    return (n, a, b)


def val(r: F) -> tuple[F, int, int]:
    """Split a rational slope into content and clock exponents."""
    a, u, v = split(r.numerator)
    b, s, t = split(r.denominator)
    return (F(a, b), u - s, v - t)


def decompose(vertices: list[int], weights: list[F]) -> list[tuple[int, F]]:
    """Decompose a closed content walk and verify its products."""
    require(
        len(vertices) == len(weights) + 1 and vertices[0] == vertices[-1],
        'len(vertices) == len(weights) + 1 and vertices[0] == vertices[-1]',
    )
    stack = [vertices[0]]
    where = {vertices[0]: 0}
    edges = []
    loops = []
    for b, w in zip(vertices[1:], weights):
        edges.append(w)
        if b in where:
            j = where[b]
            loop = edges[j:]
            require(len(loop) <= len(set(vertices)), 'len(loop) <= len(set(vertices))')
            prod = F(1)
            for r in loop:
                prod *= r
            require(val(prod)[0] == 1, 'val(prod)[0] == 1')
            loops.append((len(loop), prod))
            for removed in stack[j + 1 :]:
                del where[removed]
            stack = stack[: j + 1]
            edges = edges[:j]
        else:
            where[b] = len(stack)
            stack.append(b)
    require(len(stack) == 1 and (not edges), 'len(stack) == 1 and (not edges)')
    prod1 = prod2 = F(1)
    for w in weights:
        prod1 *= w
    for _, p in loops:
        prod2 *= p
    require(prod1 == prod2, 'prod1 == prod2')
    return loops


def native(mult: int, offset: int, start: int | F) -> list[F]:
    """Reconstruct the declared native rational or integer control cycle."""
    x = F(start)
    rows = []
    while x not in rows:
        require(x.denominator % 2, 'x.denominator % 2')
        rows.append(x)
        x = (mult * x + offset) / 2 if x.numerator % 2 else x / 2
        require(len(rows) < 1000, 'len(rows) < 1000')
    require(x == rows[0], 'x == rows[0]')
    return rows


def unit_path(x: int) -> dict[str, object]:
    """Follow the specified ordinary unit input to one."""
    rows = [x]
    while rows[-1] != 1:
        t = rows[-1]
        rows.append((3 * t + 1) // 2 if t % 2 else t // 2)
    return {
        'start': x,
        'steps_to_one': len(rows) - 1,
        'maximum': max(rows),
        'rows': rows,
    }


def divisors(n: int) -> list[int]:
    """Enumerate the exact positive divisors."""
    from math import isqrt

    return sorted(
        {v for d in range(1, isqrt(n) + 1) if n % d == 0 for v in (d, n // d)}
    )


def literal_mean() -> dict[str, object]:
    """Check the literal negative-template mean and its closing defect."""
    x, a = (4079, -17)
    xs = [x]
    refs = [a]
    means = [(x + a) // 2]
    for _ in range(11):
        y = means[-1]
        require(
            (x + a) % 2 == 0 and x % 2 == a % 2 == y % 2,
            '(x + a) % 2 == 0 and x % 2 == a % 2 == y % 2',
        )
        nxt = lambda t: (3 * t + 1) // 2 if t % 2 else t // 2
        x, a = (nxt(x), nxt(a))
        require(
            (x + a) % 2 == 0 and nxt(y) == (x + a) // 2,
            '(x + a) % 2 == 0 and nxt(y) == (x + a) // 2',
        )
        xs.append(x)
        refs.append(a)
        means.append((x + a) // 2)
    require(
        (xs[-1], refs[-1], means[0], means[-1]) == (4357, -17, 2031, 2170),
        '(xs[-1], refs[-1], means[0], means[-1]) == (4357, -17, 2031, 2170)',
    )
    require(
        all((0 < y < x for x, y in zip(xs, means))),
        'all((0 < y < x for x, y in zip(xs, means)))',
    )
    return {
        'source': xs,
        'negative_reference': refs,
        'means': means,
        'closing_defect': 139,
    }


def run() -> dict[str, object]:
    """Check content decompositions and the complete native controls."""
    vertices = [1, 5, 35, 1, 7, 35, 5, 1, 7, 1]
    smooth = [
        F(8, 3),
        F(9, 4),
        F(1, 6),
        F(3, 2),
        F(4, 9),
        F(2),
        F(3, 4),
        F(8, 9),
        F(27, 16),
    ]
    weights = [F(b, a) * r for a, b, r in zip(vertices, vertices[1:], smooth)]
    loops = decompose(vertices, weights)
    repeat = 37
    q5loops = decompose([1] * (repeat + 1), [F(8, 3)] * repeat)
    require(
        len(q5loops) == repeat and all((n == 1 and p == F(8, 3) for n, p in q5loops)),
        'len(q5loops) == repeat and all((n == 1 and p == F(8, 3) for n, p in q5loops))',
    )
    controls = []
    for mult, q, x in [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, F(19, 5)),
        (3, 1, F(5, 7)),
        (3, 1, 1),
        (3, 5, 19),
    ]:
        rows = native(mult, q, x)
        N = len(rows)
        K = sum(r.numerator % 2 for r in rows)
        product = F(1)
        for r in rows:
            if r.numerator % 2:
                product *= mult + F(q, r)
        require(product == 2**N, 'product == 2 ** N')
        controls.append(
            {
                'multiplier': mult,
                'offset': q,
                'rows': rows,
                'type': [N, K],
                'six_excess': 2 * K - N,
            }
        )
    out = {
        'content_walk_vertices': vertices,
        'simple_content_cycles': loops,
        'q5_repeated_switches': repeat,
        'q5_distinct_contents': 1,
        'q5_source_determinant_divisors': divisors(2**27 - 3**17),
        'controls': controls,
        'literal_mean': literal_mean(),
        'unit_guard_paths': [unit_path(x) for x in (4079, 169, 127)],
    }
    return out
