"""Construct power-of-three means of every strict interior integer."""

from __future__ import annotations

from math import gcd

from .audit import carry, cycle, word
from .common import require


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Return the positive gcd and an exact Bezout pair."""
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, u, v = egcd(b, a % b)
    return (g, v, u - a // b * v)


def affine_unit(xs: list[int]) -> list[int]:
    """Construct a zero-sum coefficient vector of source moment one."""
    coeff = [0] * len(xs)
    g = 0
    for i in range(1, len(xs)):
        ng, u, v = egcd(g, xs[i] - xs[0])
        coeff = [u * c for c in coeff]
        coeff[i] += v
        g = ng
    require(g == 1, 'g == 1')
    coeff[0] = -sum(coeff[1:])
    require(
        sum(coeff) == 0 and sum((c * x for c, x in zip(coeff, xs))) == 1,
        'sum(coeff) == 0 and sum((c * x for c, x in zip(coeff, xs))) == 1',
    )
    return coeff


def weights(xs: list[int], y: int) -> tuple[int, list[int]]:
    """Construct strictly positive weights of power-of-three total."""
    m, M = (min(xs), max(xs))
    n = len(xs)
    require(m < y < M, 'm < y < M')
    b = affine_unit(xs)
    C = (M - m) * max(map(abs, b)) + 1
    L = 1
    h = 0
    while n * C >= L or not 0 <= L * (y - m) - C * sum(x - m for x in xs) <= (
        L - n * C
    ) * (M - m):
        L *= 3
        h += 1
    numerator = L * (y - m) - C * sum(x - m for x in xs)
    k, E = divmod(numerator, M - m)
    aa = [C + E * t for t in b]
    aa[xs.index(m)] += L - n * C - k
    aa[xs.index(M)] += k
    require(min(aa) > 0 and sum(aa) == L, 'min(aa) > 0 and sum(aa) == L')
    require(
        sum((a * x for a, x in zip(aa, xs))) == L * y,
        'sum((a * x for a, x in zip(aa, xs))) == L * y',
    )
    return (h, aa)


def trajectory(q: int, x: int, B: int, a: int = 3) -> dict[str, object]:
    """Follow the literal native future until cap exit or repetition."""
    p = []
    where = {}
    while 0 < x < B and x not in where:
        where[x] = len(p)
        p.append(x)
        x = (a * x + q) // 2 if x % 2 else x // 2
    return {'path': p, 'exit': x, 'cycle_start': where.get(x)}


def run() -> dict[str, object]:
    """Construct the stated interior means and validate the native controls."""
    examples = []
    checked = 0
    for q, start in [(5, 187), (295, 3854), (149, 667), (1753, 6431)]:
        xs = cycle(q, start)
        require(
            gcd(*(x - xs[0] for x in xs)) == gcd(*xs) == 1,
            'gcd(*(x - xs[0] for x in xs)) == gcd(*xs) == 1',
        )
        ys = (
            range(min(xs) + 1, max(xs))
            if q == 5
            else [min(xs) + 1, (min(xs) + max(xs)) // 2, max(xs) - 1]
        )
        for y in ys:
            h, aa = weights(xs, y)
            checked += 1
            if y == min(xs) + 1:
                examples.append(
                    {
                        'q': q,
                        'start': start,
                        'y': y,
                        'h': h,
                        'weights': aa,
                        'trajectory': trajectory(q, y, max(xs)),
                    }
                )
    xs = cycle(295, 3854)
    y = 2714
    h, aa = weights(xs, y)
    L = 3**h
    out = cycle(295, y)
    r = len(out) // gcd(len(out), len(xs))
    s = len(xs) // gcd(len(out), len(xs))
    ow = word(out) * s
    require(
        sum((a * carry(word(xs[i:] + xs[:i]) * r) for i, a in enumerate(aa)))
        == L * carry(ow),
        'sum((a * carry(word(xs[i:] + xs[:i]) * r) for i, a in enumerate(aa))) == L * carry(ow)',
    )
    require(max(out) < max(xs), 'max(out) < max(xs)')
    successful = {
        'q': 295,
        'source': xs,
        'target': y,
        'h': h,
        'weights': aa,
        'output': out,
        'input_windings': r,
        'output_windings': s,
    }
    controls = []
    for name, q, a, start in [
        ('minus5', -1, 3, 5),
        ('minus17', -1, 3, 17),
        ('five13', 1, 5, 13),
        ('five17', 1, 5, 17),
        ('rational19over5', 5, 3, 19),
        ('rational5over7', 7, 3, 5),
        ('terminal', 1, 3, 1),
    ]:
        xs = cycle(q, start, a)
        N = len(xs)
        K = sum(x % 2 for x in xs)
        g = gcd(*(x - xs[0] for x in xs))
        require(g == gcd(*xs) == 1, 'g == gcd(*xs) == 1')
        means = 0
        for y in range(min(xs) + 1, max(xs)):
            weights(xs, y)
            means += 1
        controls.append(
            {
                'name': name,
                'q': q,
                'a': a,
                'source': xs,
                'interior_means': means,
                'determinant': 2**N - a**K,
                'three_coprime': gcd(3, 2**N - a**K) == 1,
            }
        )
    result = {
        'interior_integers_checked': checked,
        'examples': examples,
        'successful': successful,
        'controls': controls,
    }
    return result
