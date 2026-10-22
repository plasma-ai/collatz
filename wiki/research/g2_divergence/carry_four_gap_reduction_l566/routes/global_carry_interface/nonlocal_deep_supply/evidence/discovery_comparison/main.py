"""Exact controls for the prime-profile/rational-companion comparison.

From the repository root: uv run --no-sync python <this path>.
Stdlib arithmetic and tools.Checker only; writes no files. Default and
--quick have the same domain and normally finish in seconds. Tests all 33
positive 11010 events, six signed parents, and the exact L886 halo event.
For these it checks literal old words/lifts, marker prefixes, a genuine
two-state affine companion, consecutive run equations and prime births on
two 128-step windows. Small convergent controls check rational marker
heights and a finite interpolation trap. The infinite graph, Laurent,
and compactness arguments are written proofs, not certified by this run.
No divergent witness, finite-state supplier or cofinal return is claimed.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def step(x: int) -> int:
    """Actual positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Valuation of the positive successor."""
    z = x + 1
    return (z & -z).bit_length() - 1


def vp(z: int, p: int) -> int:
    """Exact valuation of a nonzero integer; zero is not silently accepted."""
    if z == 0:
        raise ValueError('zero has no finite valuation')
    z, result = abs(z), 0
    while z % p == 0:
        z //= p
        result += 1
    return result


def rough(z: int) -> int:
    """Remove only factors of three from a positive odd core."""
    if z <= 0 or z % 2 == 0:
        raise ValueError('invalid odd core')
    return z // 3 ** vp(z, 3)


def carry(word: tuple[int, ...]) -> int:
    """Affine carry computed without the realized endpoint."""
    c = 0
    for t, w in enumerate(word):
        c = 3**w * c + w * (1 << t)
    return c


def mechanical(a: int, k: int) -> tuple[int, ...]:
    """Canonical one-position convention."""
    positions = {j * a // k for j in range(k)}
    return tuple(int(t in positions) for t in range(a))


def trace(seed: int, count: int) -> list[int]:
    """Actual finite orbit, with endpoint."""
    xs = [seed]
    for _ in range(count):
        xs.append(step(xs[-1]))
    return xs


def run_pairs(xs: list[int]) -> list[tuple[int, int, int, int, int]]:
    """Return (d,g,d_next,m,m_next) for complete consecutive runs."""
    starts = [t for t, x in enumerate(xs) if x % 2 and (t == 0 or xs[t - 1] % 2 == 0)]
    rows = []
    for a, b in pairwise(starts):
        d, nd = depth(xs[a]), depth(xs[b])
        g = b - a - d
        if g < 1:
            raise ArithmeticError('consecutive maximal runs need an even gap')
        rows.append((d, g, nd, (xs[a] + 1) >> d, (xs[b] + 1) >> nd))
    return rows


def check_run_rows(rows: list[tuple[int, int, int, int, int]]) -> bool:
    """Test the actual identity, gcd cost and every valuation case in scope."""
    good = True
    for d, g, nd, m, nm in rows:
        q = (1 << g) - 1
        good &= (1 << (g + nd)) * nm == 3**d * m + q
        good &= q % gcd(m, nm) == 0
        rm, rn = rough(m), rough(nm)
        common = gcd(rm, rn)
        good &= gcd(rm // common, rn // common) == 1
        for p in PRIMES:
            a, b, c = vp(m, p), vp(q, p), vp(nm, p)
            good &= c == min(a, b) if a != b else c >= a
            if a:
                good &= (c > 0) == (b > 0)
    return good


def old_events() -> list[tuple[int, tuple[int, ...], int, int, int, bool]]:
    """Use the retained inputs, with exact positive seeds and signed lifts."""
    inherited = json.loads((HERE.parent / 'assets/control_cases.json').read_text())
    word = (1, 1, 0, 1, 0)
    rows = []
    for r in range(2, 9):
        for y in range(1, 13):
            numerator = 23 + (1 << (5 * r)) * y
            if numerator % 5 == 0:
                rows.append((numerator // 5, word, r, y, 0, False))
    for row in inherited['positive_return_census']:
        r = row['r']
        rows.append(((23 + (1 << (5 * r))) // 5, word, r, 1, 0, True))
    for r in (1, 5):
        for multiple in (1, 17, 10**6):
            y = 1 + 10 * multiple
            rows.append(((23 + (1 << (5 * r)) * y) // 5, word, r, y, 0, True))
    word = mechanical(19, 12)
    for row in inherited['signed_parents']:
        r, y = row['r'], row['lift']
        seed, rem = divmod(carry(word) + (1 << (19 * r)) * y, -7153)
        if rem:
            raise ArithmeticError('signed control is not integral')
        rows.append((seed, word, r, y, 0, False))
    a, k, r, halo = 1054, 665, 3, 131
    word = mechanical(a, k)
    delta, modulus = (1 << a) - 3**k, 1 << (r * a)
    start = carry(word) * pow(delta, -1, modulus) % modulus + modulus
    y, rem = divmod(delta * start - carry(word), modulus)
    if rem:
        raise ArithmeticError('halo lift is not integral')
    rows.append(((1 << halo) * start, word, r, y, halo, False))
    return rows


def check_old_events(checks: Checker) -> None:
    """Test the new inference at actual controls without promoting their tails."""
    events = old_events()
    words = lifts = markers = affine = primes = maximal = halo_ok = True
    pairs = windows = 0
    reciprocal = True
    for seed, word, r, y, offset, is_maximal in events:
        a, k, c = len(word), sum(word), carry(word)
        end = offset + r * a
        xs = trace(seed, end + max(offset, 128) + 2)
        bits = tuple(x % 2 for x in xs)
        bs = tuple(w * (1 - nw) for w, nw in pairwise(bits))
        words &= seed > 0 and bits[offset:end] == word * r
        delta = (1 << a) - 3**k
        lifts &= delta * xs[offset] - c == (1 << (r * a)) * y
        lifts &= delta * xs[end] - c == 3 ** (r * k) * y
        if is_maximal:
            maximal &= bits[end] == 0 and vp(delta * xs[offset] - c, 2) == r * a
        markers &= all(not (b and nb) for b, nb in pairwise(bs))
        for t, x in enumerate(xs[:-1]):
            d = depth(x)
            if d and t + d <= len(bs):
                markers &= bs[t : t + d] == (0,) * (d - 1) + (1,)
        # H_0=X/2, H_1=(3X+1)/2 gives y_t=x_(t+1).
        # Its state potential is h_s=s, so output-minus-input counts telescope.
        difference = 0
        for t in range(len(xs) - 2):
            w, b = bits[t], bits[t + 1]
            companion = (3**w * xs[t] + w) // 2
            affine &= companion == xs[t + 1] and companion % 2 == b
            affine &= (3**b * companion + b) // 2 == xs[t + 2]
            difference += b - w
            affine &= difference == bits[t + 1] - bits[0]
        for window in (xs[:129], xs[end : end + 129]):
            windows += 1
            rows = run_pairs(window)
            pairs += len(rows)
            primes &= check_run_rows(rows)
            for x, nx in pairwise(window):
                z, nz = Fraction(1, x + 1), Fraction(1, nx + 1)
                reciprocal &= nz == (2 * z / 3 if x % 2 else 2 * z / (1 + z))
                reciprocal &= z.denominator == x + 1 and vp(z.denominator, 2) == depth(
                    x
                )
        if offset:
            exponent = a // 2 - 9 - 2 * offset
            halo_ok &= (
                (a, k, r, offset) == (1054, 665, 3, 131)
                and abs(y) > 1
                and exponent >= 0
                and (1 << (a - 2)) <= 3**k <= (1 << (a + 2))
                and (1 << exponent) >= 4320 * (3 * (a + offset)) ** 15
            )
    checks.check(
        'all 40 specified old events have literal positive realizations',
        len(events) == 40 and words,
    )
    checks.check(
        'both signed lift equations and all designated maximal exits', lifts and maximal
    )
    checks.check(
        'literal run-end markers have no 11 and the exact depth prefix', markers
    )
    checks.check(
        'two-state affine companion preserves counts on every actual control', affine
    )
    checks.check(
        'actual run equations and prime valuations on both 128-step windows',
        primes and windows == 80 and pairs > 0,
        f'{pairs} consecutive pairs',
    )
    checks.check(
        'L886 is used only at its certified halo and oversized old lift', halo_ok
    )
    checks.check(
        'nonlinear reciprocal companion keeps its exact growing denominator', reciprocal
    )


def marker(seed: int) -> tuple[list[int], list[Fraction]]:
    """Exact rational reconstruction on a control reaching the known 1,2 cycle."""
    xs = [seed]
    while xs[-1] != 1 and len(xs) <= 10000:
        xs.append(step(xs[-1]))
    if xs[-1] != 1:
        raise RuntimeError('finite convergence guard exhausted')
    zs = [Fraction(1)]
    for x, nx in reversed(list(pairwise(xs))):
        b = (x % 2) * (1 - nx % 2)
        zs.append((2 * zs[-1] - b) / 3**b)
    return xs, list(reversed(zs))


def interpolate(nodes: list[tuple[int, Fraction]], x: int) -> Fraction:
    """Exact Lagrange evaluation of a finite interpolant."""
    total = Fraction(0)
    for i, (xi, yi) in enumerate(nodes):
        term = yi
        for j, (xj, _) in enumerate(nodes):
            if i != j:
                term *= Fraction(x - xj, xi - xj)
        total += term
    return total


def check_rational_boundaries(checks: Checker) -> None:
    """Keep genuine rational controls, constants and finite-only fitting separate."""
    good = True
    for seed in (1, 3, 7, 9, 37, 63, 127):
        xs, zs = marker(seed)
        origin = zs[0]
        a, q = origin.numerator, origin.denominator
        for t, (x, z) in enumerate(zip(xs, zs, strict=True)):
            good &= z.denominator % 2 == 1 and q % z.denominator == 0
            good &= abs(z) <= 2 * abs(origin) + 4
            d = depth(x)
            if d:
                good &= z != 0 and vp(z.numerator, 2) == d - 1
                good &= 1 << (d - 1) <= 2 * abs(a) + 4 * q
            if t + 1 < len(xs):
                b = (x % 2) * (1 - xs[t + 1] % 2)
                good &= z.numerator % 2 == b and (3**b * z + b) / 2 == zs[t + 1]
    checks.check(
        'rational marker depth and denominator bounds on seven convergent seeds', good
    )
    checks.check(
        'specified marker fractions fix normalization',
        [marker(n)[1][0] for n in (3, 7, 9, 37)]
        == [Fraction(10), Fraction(68), Fraction(271, 3), Fraction(1087, 3)],
    )

    xs, zs = marker(7)
    nodes = list(zip(xs[:6], zs[:6], strict=True))
    fitted = all(interpolate(nodes, x) == y for x, y in nodes)
    prefix = all(
        interpolate(nodes, xs[t + 1])
        == (
            3 ** ((xs[t] % 2) * (1 - xs[t + 1] % 2)) * interpolate(nodes, xs[t])
            + (xs[t] % 2) * (1 - xs[t + 1] % 2)
        )
        / 2
        for t in range(5)
    )
    checks.check(
        'finite exact fitting does not create an odd-to-even rational identity',
        fitted and prefix and interpolate(nodes, 5) != interpolate(nodes, 3) / 2,
    )
    checks.check(
        'valid constant-state rational cycles cannot be dropped from the theorem',
        step(1) == 2 and step(2) == 1 and [z.numerator % 2 for z in zs[:2]] == [0, 0],
    )


def check_prime_boundaries(checks: Checker) -> None:
    """Pin births, equal-valuation cancellation and escaping finite projections."""
    rows = {n: run_pairs(trace(n, 16))[0] for n in (3, 7, 13, 517)}
    checks.check(
        'explicit actual valuation witnesses retain both summands',
        rows[7] == (3, 1, 1, 1, 7)
        and rows[517] == (1, 3, 1, 259, 49)
        and all(check_run_rows([row]) for row in rows.values()),
    )
    checks.check(
        'p=7 is born at two zero valuations and can gain at equal positive ones',
        vp(rows[7][3], 7) == vp((1 << rows[7][1]) - 1, 7) == 0
        and vp(rows[7][4], 7) == 1
        and vp(rows[517][3], 7) == vp((1 << rows[517][1]) - 1, 7) == 1
        and vp(rows[517][4], 7) == 2,
    )
    fs = [(1 << (1 << i)) + 1 for i in range(1, 9)]
    checks.check(
        'Fermat metric controls have disjoint support outside 2 and 3',
        all(gcd(f, 6) == 1 for f in fs)
        and all(gcd(a, b) == 1 for i, a in enumerate(fs) for b in fs[i + 1 :]),
    )
    checks.check(
        'finite prime projections can agree while the full core product grows',
        all(f % p for f in fs[3:] for p in PRIMES)
        and all(a * b > a * a for a, b in pairwise(fs[3:])),
    )


def run_checks(checks: Checker) -> None:
    """Aggregate the full finite scope without treating it as an infinite proof."""
    check_old_events(checks)
    check_rational_boundaries(checks)
    check_prime_boundaries(checks)


def main() -> int:
    """Use exit-determining checks, also under Python optimization."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    run_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
