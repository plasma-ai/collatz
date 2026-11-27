# evidence: entry
"""Exact global-fold research checks, using the retained twenty-row certificate.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick perform the same exact checks in under ten seconds.
No all-source coverage or independent verification is claimed.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
U, V = (1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2)


def require(ok: bool, label: str) -> None:
    """Report a mathematical obligation without optimized-away assertions."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def data(w: tuple[int, ...]) -> tuple[int, int, int, int]:
    """Compose the exact length, exponent sum, numerator and conductor."""
    n, a = 0, 0
    for e in w:
        n, a = 3 * n + 2**a, a + e
    return len(w), a, n, 2**a - 3 ** len(w)


def exits(w: tuple[int, ...]) -> int:
    """Count exponents strictly above one."""
    return sum(e > 1 for e in w)


def sixfree(n: int) -> int:
    """Remove all factors two and three from an integer."""
    n = abs(n)
    if not n:
        return 0
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def rotations(w: tuple[int, ...]) -> set[tuple[int, ...]]:
    """Return all distinct cyclic presentations."""
    return {w[i:] + w[:i] for i in range(len(w))}


def words(k: int, a: int):
    """Enumerate every positive composition with the given totals."""
    for cuts in combinations(range(1, a), k - 1):
        yield tuple(y - x for x, y in zip((0, *cuts), (*cuts, a), strict=True))


def decode(m: F, k: int, a: int) -> tuple[int, ...] | None:
    """Recognize a complete literal target numerator, or reject it."""
    if m.denominator != 1:
        return None
    n, out = m.numerator, []
    for r in range(k, 1, -1):
        rest = n - 3 ** (r - 1)
        if rest <= 0:
            return None
        e = (rest & -rest).bit_length() - 1
        if e < 1:
            return None
        out.append(e)
        a, n = a - e, rest >> e
        if a < r - 1:
            return None
    return (*out, a) if n == 1 and a >= 1 else None


def replay_rows() -> None:
    """Check all twenty source cases and their complete literal rows."""
    path = Path(__file__).resolve().parent / 'assets/single_transposition_rows.json'
    record = json.loads(path.read_text())[-1]
    certs = record['certificates']
    expected = {
        (bits, i)
        for bits in product((0, 1), repeat=2)
        for i in range(len((U, V)[bits[0]]))
        if ((U, V)[bits[0]] + (U, V)[bits[1]])[i]
        != ((U, V)[bits[0]] + (U, V)[bits[1]])[i + 1]
    }
    require(
        {(tuple(c['bits']), c['pos']) for c in certs} == expected and len(certs) == 20,
        'complete twenty-case source coverage',
    )
    for c in certs:
        a, b, shift = U, V, c['shift']
        for _ in range(abs(shift)):
            if shift > 0:
                require(a[0] == b[0], 'common prefix conjugation')
                a, b = a[1:] + a[:1], b[1:] + b[:1]
            else:
                require(a[-1] == b[-1], 'common suffix conjugation')
                a, b = a[-1:] + a[:-1], b[-1:] + b[:-1]
        require([list(a), list(b)] == c['pair'], 'specified conjugate pair')
        p, q, d = c['map']
        u, v = F(p, d), F(q, d)
        require(sixfree(u.denominator) == sixfree(v.denominator) == 1, 'admissibility')
        for block in (a, b):
            k, total, n, delta = data(block)
            target = decode(u * n + v * delta, k, total)
            require(
                target is not None and exits(target) <= exits(block),
                'literal background loop',
            )
        source = sum(((U, V)[bit] for bit in c['bits']), ())
        bounds = [0, len((U, V)[c['bits'][0]]), len(source)]
        lo, hi = bounds[c['left']] + shift, bounds[c['right']] + shift
        require(
            0 <= lo <= c['pos'] < c['pos'] + 1 < hi <= len(source),
            'both letters retained',
        )
        background = sum(((a, b)[bit] for bit in c['bits'][c['left'] : c['right']]), ())
        require(source[lo:hi] == background, 'complete conjugated interval')
        mutated, i = list(source), c['pos']
        mutated[i], mutated[i + 1] = mutated[i + 1], mutated[i]
        w, target = tuple(mutated[lo:hi]), tuple(c['target'])
        require(
            w == tuple(c['word']) and data(w)[:2] == data(target)[:2], 'interval totals'
        )
        require(
            u * data(w)[2] + v * data(w)[3] == data(target)[2],
            'incident interval equation',
        )
        require(exits(target) < exits(w), 'strict exit saving')
    for i in range(len(U)):
        j = (i + 1) % len(U)
        if U[i] == U[j]:
            continue
        w = list(U)
        w[i], w[j] = w[j], w[i]
        n, delta = data(tuple(w))[2:]
        require(gcd(n, delta) == 1, 'single-U Bezout supplier')
    require(data(V)[3] < 0, 'single-V positive-source exclusion')


def pool_failure() -> None:
    """Rebuild the entire finite pool and test every source phase."""
    p, q = (1, 2), (1, 2, 2)
    pool = set()
    for one, two in ((p, q), (p, (2,)), ((1,), (2,))):
        for w in rotations(one):
            for v in rotations(two):
                k, a, n, d = data(w)
                length, total, m, f = data(v)
                det = n * f - m * d
                require(det != 0, 'nonsingular complete interpolation')
                for t in words(k, a):
                    for s in words(length, total):
                        nt, ns = data(t)[2], data(s)[2]
                        h = (F(nt * f - ns * d, det), F(n * ns - m * nt, det))
                        if all(sixfree(z.denominator) == 1 for z in h):
                            pool.add(h)
    require(len(pool) == 43, 'complete base-parent-root pool')
    w = (1, 2, 2, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2)
    require(gcd(*data(w)[2:]) == 1, 'failure is not a denominator obstruction')
    for wr in rotations(w):
        k, a, n, d = data(wr)
        for u, v in pool:
            target = decode(u * n + v * d, k, a)
            require(
                target is None or exits(target) >= exits(wr),
                'no pool descent at any phase',
            )


def high_control() -> None:
    """Check the large rational witness and its ordinary landing obstruction."""
    k, a, small = 79335, 125743, 9
    large = a - k - small
    power, delta = 3**k, 2**a - 3**k
    n = power - 2 ** (k + small) + 2 * (2**small - 1) * 3 ** (k - 1)
    nr = power - 2 ** (k + large) + 3 * 2 ** (k - 1) * (2**large - 1)
    require(delta > 0 and delta % 23 == n % 23 == nr % 23 == 0, 'shared modulus23')
    require((power - 2**k) % 23 == 19, 'all one-exit numerators excluded')
    require(
        65537 * delta < n and 273138 * delta < nr < 273139 * delta,
        'large rational minimum',
    )
    require(5 * n > 12 * nr, 'spread lower restriction survives')
    require(3 * nr < 2**18433 * delta, 'all-cycle minimum cap survives as a real bound')
    require(nr + delta < 2**79334 * delta, 'ordinary landing condition fails')
    require(
        large > small and gcd(k, a) == 1,
        'primitive source and unrepeated same-total targets',
    )


def controls() -> None:
    """Keep the four ordinary comparison cycles with their exact valuations."""
    for mul, sign, x0, w in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        x = x0
        for e in w:
            z = mul * x + sign
            require(z % 2**e == 0 and (z // 2**e) % 2 == 1, 'comparison valuation')
            x = z // 2**e
        require(x == x0, 'comparison cycle survives')


def main() -> int:
    """Run every declared exact check and propagate failure."""
    evidence_parser(__doc__).parse_args()
    replay_rows()
    pool_failure()
    high_control()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
