"""Exact controls and replay inputs for the weighted-kernel refinements.

All obligations use Checker through require, including under python -O.
Rational source evaluation and whole-pair normalization reuse quadratic.py.
No lattice search is needed to replay the retained common-root witnesses.
"""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import CS, Q, comb, direct_pair, heads, primitive_pair, read, thue


def valuation(x: F | int, p: int) -> int | float:
    """Return the exact local valuation, with infinity for zero."""
    x = F(x)
    if not x:
        return math.inf

    def integer(n: int) -> int:
        n = abs(n)
        if p == 2:
            return (n & -n).bit_length() - 1
        lo, hi = 0, n.bit_length() + 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if n % p**mid == 0:
                lo = mid
            else:
                hi = mid
        return lo

    return integer(x.numerator) - integer(x.denominator)


def tape(kind: str, length: int) -> list[int]:
    """Build a specified deterministic binary tape prefix."""
    if kind == 'thue':
        return thue(length)
    if kind in ('zero', 'one'):
        return [int(kind == 'one')] * length
    require(kind == 'random354', 'specified deterministic tape')
    rng = random.Random(354)
    return [rng.randrange(2) for _ in range(length)]


def control(bits: list[int], length: int) -> tuple[int, list[F], list[F]]:
    """Construct positive deposits at one fixed integer original."""
    require(
        len(bits) > length and all(x in (0, 1) for x in bits),
        'profile-control binary domain',
    )
    cumulative = list(itertools.accumulate(bits))
    aa = [10 * comb(k) + 38 * k + cumulative[k] for k in range(length + 1)]
    bb = [8 * comb(k) + 30 * k + cumulative[k] + 15 for k in range(length)]
    original = 1895 if bits[0] == 0 else 8039
    tail = -F(27 * original + 35) / CS
    require(valuation(tail, 2) == aa[0], 'fixed positive control original')
    deposits, partial = [], [F(0)]
    for k in range(length):
        delta = aa[k + 1] - aa[k]
        x = tail * 3 ** bb[k] / 2 ** aa[k]
        residue = x.numerator * pow(x.denominator, -1, 1 << delta) % (1 << delta)
        candidates = [residue + (s << delta) for s in range(6)]
        numerator = next(
            (v for v in candidates if v % 3 and valuation(x - v, 2) == delta), None
        )
        require(numerator is not None, 'one of six lifts has both required residues')
        require(
            0 < numerator < 2 ** (10 * k + 42) and numerator % 2,
            'positive bounded odd control numerator',
        )
        deposit = F(2 ** aa[k] * numerator, 3 ** bb[k])
        require(
            valuation(deposit, 2) == aa[k] and valuation(deposit, 3) == -bb[k],
            'both exact control valuations',
        )
        deposits.append(deposit)
        partial.append(partial[-1] + deposit)
        tail -= deposit
        require(valuation(tail, 2) == aa[k + 1], 'next tail at the same fixed original')
    h = [f / Q ** comb(k) for k, f in enumerate(deposits)]
    return original, h, partial


def matrix(h: list[F], n: int, d: int, start: int) -> list[list[F]]:
    """Form the complete rational cancellation matrix."""
    return [[Q ** (t * j) * h[start + t + j] for j in range(d + 1)] for t in range(n)]


def introws(rows: list[list[F | int]]) -> list[list[int]]:
    """Clear each whole row and remove its full integer content."""
    out = []
    for row in rows:
        row = list(map(F, row))
        den = math.lcm(*(x.denominator for x in row))
        vals = [int(x * den) for x in row]
        g = math.gcd(*vals)
        if g:
            out.append([x // g for x in vals])
    return out


def kernel(rows: list[list[F | int]]) -> list[list[int]]:
    """Compute the saturated integer kernel using a unimodular HNF transform."""
    cols = len(rows[0])
    hnf, transform = flint.fmpz_mat(introws(rows)).transpose().hnf(transform=True)
    return [
        [int(transform[i, j]) for j in range(cols)]
        for i in range(cols)
        if all(hnf[i, j] == 0 for j in range(hnf.ncols()))
    ]


def weights(length: int, start: int) -> list[F]:
    """Return the actual rational diagonal weights."""
    return [Q ** (-comb(j) - start * j) for j in range(length)]


def pair(vec: list[F | int], partial: list[F], start: int) -> tuple[F, F, list[F]]:
    """Return the two complete source coefficients and weighted vector."""
    mu = [x * w for x, w in zip(vec, weights(len(vec), start))]
    return sum(mu), sum(x * partial[start + j] for j, x in enumerate(mu)), mu


def annihilates(vec: list[int], h: list[F], n: int, start: int) -> None:
    """Check every required cancellation row for a nonzero vector."""
    require(any(vec), 'nonzero vector')
    for row in matrix(h, n, len(vec) - 1, start):
        require(sum(x * y for x, y in zip(row, vec)) == 0, 'complete cancellation row')


def divide(vec: list[int], partial: list[F], start: int) -> list[int]:
    """Remove one common root and verify its entire integral content refund."""
    u, v, mu = pair(vec, partial, start)
    require(u == v == 0, 'both common-root conditions')
    ww = weights(len(vec), start)
    raw, acc = [], F(0)
    for j in range(len(vec) - 1):
        acc += mu[j]
        x = acc / ww[j]
        require(x == -sum(mu[j + 1 :]) / ww[j], 'complementary sum identity')
        require(x.denominator == 1, 'raw quotient is integral')
        require(
            int(x) % 3 ** (8 * (start + j)) == 0, 'entire coordinate denominator refund'
        )
        raw.append(int(x))
    require(any(raw), 'quotient is nonzero')
    g = math.gcd(*raw)
    require(g % 3 ** (8 * start) == 0, 'whole gcd includes the mandatory content')
    out = [x // g for x in raw]
    require(math.gcd(*out) == 1, 'quotient divides the complete integer content')
    norm = max(map(abs, mu))
    newnorm = max(abs(x * w) for x, w in zip(out, ww))
    require(newnorm * 3 ** (8 * start) <= len(vec) * norm, 'exact weighted contraction')
    return out


def replay_common_roots() -> dict[str, object]:
    """Replay the full retained grid and the five boundary fixtures."""
    grid = read('common_root_true.json') + read('common_root_control.json')
    expected = {
        (n, kind, variant)
        for n in [3, 4, 6, 8, 10]
        for kind, variant in [
            ('thue', 'true'),
            ('zero', 'true'),
            ('random354', 'true'),
            ('thue', 'control'),
        ]
    }
    require(
        len(grid) == 20
        and {(r['n'], r['kind'], r['variant']) for r in grid} == expected,
        'complete common-root parameter grid',
    )
    totals, signs = {'true': 0, 'control': 0}, {'true': 0, 'control': 0}
    for row in grid:
        n, d, start, bits = row['n'], row['d'], row['J'], row['bits']
        require((d, start) == ((5 * n + 2) // 3, 12 * n // 5), 'designated proportions')
        require(bits == tape(row['kind'], len(bits)), 'exact tape prefix')
        if row['variant'] == 'true':
            h, partial = heads(bits, len(bits) - 1)
        else:
            _, h, partial = control(bits, len(bits) - 1)
        inputs = [r['input'] for r in row['vectors']]
        require(len(inputs) == d - n - 1, 'joint-zero subspace dimension')
        require(
            flint.fmpz_mat(inputs).rank() == len(inputs), 'retained input independence'
        )
        for fixture in row['vectors']:
            vec = fixture['input']
            require(len(vec) == d + 1, 'input dimension')
            annihilates(vec, h, n, start)
            require(pair(vec, partial, start)[:2] == (0, 0), 'input is joint zero')
            steps = 0
            while pair(vec, partial, start)[:2] == (0, 0):
                vec = divide(vec, partial, start)
                steps += 1
                require(
                    steps <= (d - n) // 2, 'finite termination from full-rank minors'
                )
                annihilates(vec, h, n + steps, start)
            require(vec == fixture['output'], 'exact retained quotient')
            u, v, _ = pair(vec, partial, start)
            a, b, _, _ = primitive_pair(u, v)
            totals[row['variant']] += 1
            signs[row['variant']] += int(a * b > 0)
    require(totals == {'true': 51, 'control': 17}, 'all 68 quotient inputs replayed')
    require(signs == {'true': 51, 'control': 8}, 'finite sign observation')

    fixtures = read('common_root_fixtures.json')
    require(len(fixtures) == 5, 'all necessity and source-value fixtures')
    for label, row in fixtures.items():
        n, d, start = row['n'], row['d'], row['J']
        bits = thue(180)
        if label == 'control_witness':
            original, h, partial = control(bits, 160)
            require(original == row['M'] == 1895, 'same positive control source')
        else:
            h, partial = heads(bits, 160)
        vec = row.get('input', row.get('lambda'))
        require(len(vec) == d + 1, 'fixture dimensions')
        annihilates(vec, h, n, start)
        if label == 'U_only_does_not_preserve_kernel':
            u, v, mu = pair(vec, partial, start)
            require(u == 0 and v != 0, 'only one common-root condition')
            ww = weights(len(vec), start)
            raw = [sum(mu[: j + 1]) / ww[j] for j in range(d)]
            require(all(x.denominator == 1 for x in raw), 'U-only quotient integrality')
            first = sum(x * y for x, y in zip(matrix(h, 1, d - 1, start)[0], raw))
            require(
                first == -v / Q ** comb(start) and first != 0,
                'missing V creates a boundary row',
            )
            continue
        steps = 3 if label == 'multiplicity_three' else 1
        for s in range(steps):
            vec = divide(vec, partial, start)
            annihilates(vec, h, n + s + 1, start)
        u, v, _ = pair(vec, partial, start)
        require((u, v) != (0, 0), 'all common roots removed')
        if 'output' in row:
            require(vec == row['output'], 'retained fixture output')
        a, b, _, _ = primitive_pair(u, v)
        if 'a' in row:
            require((a, b) == (row['a'], row['b']), 'complete primitive original pair')
        if label in ('true_source_negative_pair_counterexample', 'control_witness'):
            require(
                (a, b) in [(1, -1895), (-1, 1895)], 'nonzero pair with positive root'
            )
        if label == 'control_witness':
            require(
                a * original + b == 0, 'value zero at the actual fixed integer original'
            )
        if label == 'true_witness':
            require(a * b > 0, 'positive-original nonvanishing guard')
            direct_pair(a, b, bits, 13333, 12708)
        if label == 'true_source_negative_pair_counterexample':
            direct_pair(a, b, bits, 13, 11)
    return {
        'vectors': totals,
        'same_sign': signs,
        'fixtures': 5,
        'positive_valuation': 13333,
        'positive_height': 12708,
    }


def replay_profiles() -> dict[str, object]:
    """Recompute the local flag and fixed-integer control grids."""
    cases = 0
    minors = 0
    for n in range(1, 6):
        d, start = n + 2, n // 2
        for kind in ('thue', 'zero', 'one', 'random354'):
            bits = tape(kind, start + n + d + 23)
            for variant in ('true', 'control'):
                if variant == 'true':
                    h, _ = heads(bits, len(bits) - 1)
                else:
                    _, h, _ = control(bits, len(bits) - 1)
                aa = matrix(h, n, d, start)
                ker = kernel(aa)
                require(len(ker) == d + 1 - n, 'full kernel rank')
                flag = flint.fmpz_mat([list(reversed(r)) for r in ker]).hnf()
                indices = []
                for row in flag.tolist():
                    pivot = next(i for i, x in enumerate(row) if x)
                    j, g = d - pivot, abs(int(row[pivot]))
                    indices.append(j)
                    value = (
                        8 * comb(n)
                        + 30 * n
                        + sum(bits[start + j - n + 1 + 2 * t] for t in range(n))
                    )
                    require(
                        g % 2 == 1 and valuation(g, 3) == value,
                        'exact coordinate ideal profile',
                    )
                require(
                    sorted(indices) == list(range(n, d + 1)), 'all flag coordinates'
                )
                for cols in itertools.combinations(range(d + 1), n):
                    mat = flint.fmpq_mat(
                        [
                            [
                                flint.fmpq(aa[t][j].numerator, aa[t][j].denominator)
                                for j in cols
                            ]
                            for t in range(n)
                        ]
                    )
                    det = mat.det()
                    value = F(int(det.p), int(det.q))
                    require(value != 0, 'nonzero square minor')
                    require(
                        valuation(value, 3)
                        == sum(valuation(aa[t][cols[t]], 3) for t in range(n)),
                        'increasing ternary assignment',
                    )
                    require(
                        valuation(value, 2)
                        == sum(valuation(aa[t][cols[n - 1 - t]], 2) for t in range(n)),
                        'reversing binary assignment',
                    )
                    minors += 1
                cases += 1
    for kind in ('thue', 'zero', 'one', 'random354'):
        control(tape(kind, 121), 120)
    require(cases == 40 and minors == 1000, 'complete finite minor grid')
    require(F(1001) > 10 + 10 * Q, 'generic flag-to-metric counterexample')
    return {'profile_cases': cases, 'square_minors': minors, 'long_controls': 4}


def replay_rudin() -> dict[str, object]:
    """Check the coupled and scalar Rudin identities coefficient by coefficient."""
    length = 512
    rr = [(-1) ** ((n & (n >> 1)).bit_count()) for n in range(length)]
    ss = [(-1) ** n * x for n, x in enumerate(rr)]
    for n in range(length):
        require(
            rr[n] == (rr[n // 2] if n % 2 == 0 else ss[n // 2]),
            'Rudin first system row',
        )
        require(
            ss[n] == (rr[n // 2] if n % 2 == 0 else -ss[n // 2]),
            'Rudin second system row',
        )
        scalar = rr[n // 2] if n % 2 == 0 else -rr[(n - 1) // 2]
        if n % 4 == 1:
            scalar += 2 * rr[(n - 1) // 4]
        require(
            rr[n] == scalar, 'second-order scalar equation, not first-order closure'
        )
        require(
            rr[n] + ss[n] == (2 * rr[n // 2] if n % 2 == 0 else 0),
            'identity giving the exact triangular gauge',
        )
    # Compute the quotient independently, then check the projective repair
    # after clearing every formal denominator. The source controls R, not phi.
    phi = []
    for n in range(128):
        phi.append(ss[n] - sum(rr[j] * phi[n - j] for j in range(1, n + 1)))
    for n in range(128):
        left = 0
        if n:
            left = sum(
                phi[k] * ((1 if n - 1 - 2 * k == 0 else 0) + phi[n - 1 - 2 * k])
                for k in range((n - 1) // 2 + 1)
            )
        right = (1 if n == 0 else 0) - phi[n]
        require(
            left == right,
            'projective first-order equation with full denominator clearing',
        )
    return {
        'coefficients': length,
        'projective_coefficients': 128,
        'formal_obstruction': 'proved in rudin_lifting.md',
    }
