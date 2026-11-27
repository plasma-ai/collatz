"""Check the binary-burst nonvanishing coset and finite ordinary costs.

From the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence/main.py

Checks source conversion through degree 1600 for four binary sequences;
the normalized parity pattern at orders 1--16 on sixteen explicit words;
and saturated-kernel witnesses at orders 1, 2, 4 and 8 for the popcount
parity sequence. It also exhausts all 3n-bit tails at orders 1, 2 and 3,
bounding every earlier prefix. All arithmetic deciding a check is exact. Binary weights
used to find witnesses are powers of two; the resulting cost is checked
exactly. Runtime is about 20 seconds. The all-order and infinite-tail
arguments are in the proof, not inferred from this finite grid.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from fractions import Fraction as F

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
QBASE, ZBASE, UBASE = F(2**36, 3**29), F(2**19, 3**18), F(8, 9)


def ck(ok: bool, label: str) -> None:
    """Record a check that remains active under optimized Python."""
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def v2(x: int | F) -> int:
    """Return the dyadic valuation of a nonzero rational."""
    x = F(x)
    if not x:
        raise ArithmeticError('valuation of zero')
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def conv(a: list[F], b: list[F]) -> list[F]:
    """Multiply two finite rational coefficient lists."""
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def floorlog(x: F) -> int:
    """Return the exact floor of the base-two logarithm."""
    exponent = x.numerator.bit_length() - x.denominator.bit_length()
    power = F(2**exponent) if exponent >= 0 else F(1, 2 ** (-exponent))
    return exponent - int(power > x)


def v3(x: F) -> int:
    """Return the valuation at three of a nonzero rational."""
    a, b = abs(x.numerator), x.denominator
    value = 0
    while a and a % 3 == 0:
        a //= 3
        value += 1
    while b % 3 == 0:
        b //= 3
        value -= 1
    return value


def tm(b: int) -> int:
    """Return the parity of the binary digit count."""
    return b.bit_count() % 2


def coefficients(length: int, bit: Callable[[int], int]) -> tuple[list[F], list[int]]:
    """Generate complete boundary coefficients and their prefix counts."""
    counts = [0]
    h = []
    for b in range(length + 1):
        h.append(
            QBASE ** (b * (b - 1) // 2)
            * ZBASE**b
            * UBASE ** counts[b]
            * (1 - UBASE ** (7 * b + bit(b) + 1))
        )
        ck(
            v2(h[-1]) == 36 * b * (b - 1) // 2 + 19 * b + 3 * counts[b],
            'source valuation',
        )
        counts.append(counts[-1] + bit(b))
        ck(
            -v3(h[-1]) == 29 * b * (b - 1) // 2 + 32 * b + 2 * counts[b + 1] + 2,
            'exact source denominator exponent',
        )
    return h, counts


def source(bit: Callable[[int], int]) -> None:
    """Check the boundary series against the original reset coefficients."""
    length = 1600
    ds = []
    b = total = 0
    while total <= length + 3:
        block = [15 * b + 3] + [2] * (7 * b + bit(b))
        ds.extend(block)
        total += sum(block)
        b += 1
    phi = [0] * (length + 1)
    phi[0] = 1
    exponent = 0
    for index, d in enumerate(ds[1:], 1):
        exponent += d
        if exponent > length:
            break
        phi[exponent] = 2**index
    actual = [phi[j] - (2 * phi[j - 2] if j >= 2 else 0) for j in range(length + 1)]
    expected = [0] * (length + 1)
    h, counts = coefficients(b, bit)
    for k in range(b):
        ee = 29 * k * (k - 1) // 2 + 18 * k + 2 * counts[k]
        jj = 7 * k * (k - 1) // 2 + k + counts[k]
        mm = 7 * k + bit(k)
        ck(
            2**jj * F(2, 3) ** ee * (1 - UBASE ** (mm + 1)) == h[k],
            'complete evaluated boundary term',
        )
        if ee <= length:
            expected[ee] += 2**jj
        end = ee + 2 * mm + 2
        if end <= length:
            expected[end] -= 2 ** (jj + mm + 1)
        ck(
            3 * (15 * (k + 1) + 3) - 2 * (1 + 3 * mm) == 3 * k + 52 - 6 * bit(k),
            'H1 clearance',
        )
        start = 36 * k * (k - 1) // 2 + 4 * k + 3 * counts[k]
        next_start = start + 36 * k + 4 + 3 * bit(k)
        score_change = (
            3 * (15 * (k + 1) + 3) - 2 * next_start - (3 * (15 * k + 3) - 2 * start)
        )
        ck(score_change == 37 - 72 * k - 6 * bit(k), 'deep-start score difference')
    ck(actual == expected, 'full source filter through degree 1600')


def parity_pattern() -> None:
    """Check the valuation proof's disjoint parity pivots."""
    for n in range(1, 17):
        for seed in range(16):
            bits = [
                ((j * 0x9E3779B9 + seed * 0x85EBCA6B) & 0xFFFFFFFF).bit_count() % 2
                for j in range(5 * n + 1)
            ]
            counts = [0]
            for bit in bits:
                counts.append(counts[-1] + bit)
            for r in range(n):
                k = 4 * n + r
                mu = (
                    36 * (k * (k - 1) // 2 - r * r - r)
                    + 19 * k
                    + 21 * r
                    + 3 * counts[4 * n - r - 1]
                )
                vals = [
                    36 * (k * (k - 1) // 2 - r * j + (j - 1) ** 2 // 4)
                    + 19 * k
                    + 21 * (j // 2)
                    + 3 * counts[k - j]
                    for j in range(2 * n + 1)
                ]
                wanted = [
                    int(j == 2 * r + 1 or (j == 2 * r and not bits[4 * n - r - 1]))
                    for j in range(2 * n + 1)
                ]
                ck(
                    min(vals) == mu and [int(v == mu) for v in vals] == wanted,
                    'normalized parity row',
                )


def witness(n: int) -> None:
    """Find and exactly check a finite nonperiodic parity-class witness."""
    m = 4 * n
    h, counts = coefficients(5 * n + 5, tm)
    pref = [
        QBASE ** (j * m + (j - 1) ** 2 // 4 - j * (j + 1) // 2)
        * ZBASE**j
        * UBASE ** (7 * (j // 2))
        for j in range(2 * n + 1)
    ]
    integer_rows = []
    for k in range(m, m + n):
        row = [pref[j] * h[k - j] for j in range(2 * n + 1)]
        den = math.lcm(*(x.denominator for x in row))
        ints = [int(x * den) for x in row]
        common = math.gcd(*ints)
        integer_rows.append([x // common for x in ints])
    matrix = fmpz_mat(integer_rows).transpose()
    hh, change = matrix.hnf(transform=True)
    ck(
        change * matrix == hh and abs(int(change.det())) == 1,
        'unimodular saturated-kernel construction',
    )
    zeros = [i for i in range(2 * n + 1) if not any(hh[i, j] for j in range(n))]
    ck(len(zeros) == n + 1, 'kernel dimension')
    basis = [[int(change[i, j]) for j in range(2 * n + 1)] for i in zeros]
    # Exact binary weights approximating pref[j]/pref[-1].
    weights = []
    for x in pref:
        ratio = x / min(pref)
        exponent = max(0, ratio.numerator.bit_length() - ratio.denominator.bit_length())
        if F(2**exponent) < ratio:
            exponent += 1
        ck(ratio <= 2**exponent < 2 * ratio, 'exact binary search weight')
        weights.append(2**exponent)
    weighted = fmpz_mat([[x * w for x, w in zip(row, weights)] for row in basis]).lll()
    records = []
    for i in range(n + 1):
        ck(
            all(int(weighted[i, j]) % weights[j] == 0 for j in range(2 * n + 1)),
            'reduced weight divisibility',
        )
        ts = [int(weighted[i, j]) // weights[j] for j in range(2 * n + 1)]
        if not ts[-1] % 2:
            continue
        qq = [p * t for p, t in zip(pref, ts)]
        product = conv(qq, h)
        ck(not any(product[m : 5 * n]), 'exact coupled contact')
        pp = product[:m]
        precision = 414 * n * n - 10 * n + 3 * counts[3 * n]
        for k in range(5 * n, 5 * n + 5):
            expected = (
                36 * (7 * n * n - 2 * n + (k - 2 * n) * (k - 2 * n - 1) // 2)
                + 19 * k
                + 21 * n
                + 3 * counts[k - 2 * n]
            )
            ck(v2(product[k]) == expected, 'coset remainder coefficient valuation')
        ck(v2(product[5 * n]) == precision, 'first error matches all-order formula')
        den = math.lcm(*(x.denominator for x in pp + qq))
        ck(den % 2 == 1, 'odd complete denominator')
        bound = 3 ** (261 * n * n - 31 * n - 1 + 2 * counts[2 * n])
        ck(
            all((x * bound).denominator == 1 for x in pp + qq),
            'all-order coefficient denominator bound',
        )
        integers = [int(x * den) for x in pp + qq]
        norm = sum(abs(x) for x in integers)
        common = math.gcd(*integers)
        odd = common >> v2(common)
        aa, bb = int(den * sum(pp)), int(den * sum(qq))
        pair_content = math.gcd(aa, bb)
        pair_precision = precision - v2(pair_content)
        pair_height = max(
            abs(aa // pair_content).bit_length(), abs(bb // pair_content).bit_length()
        )
        records.append(
            {
                'precision': precision,
                'coefficient_norm_bits': norm.bit_length(),
                'raw_margin': precision - norm.bit_length(),
                'odd_coefficient_content_bits': odd.bit_length(),
                'primitive_precision': pair_precision,
                'primitive_height': pair_height,
                'primitive_margin': pair_precision - pair_height,
            }
        )
    ck(bool(records), 'odd final-coordinate class survives basis reduction')
    best = max(records, key=lambda r: r['raw_margin'])
    ck(best['raw_margin'] > 0, 'finite positive ordinary-cost surplus')
    if n == 8:
        ck(best['raw_margin'] >= 770, 'order-eight full-cost finite witness')
    print({'order': n, 'best_odd_coset_row': best})


def word_cost(n: int, mask: int) -> tuple[int, int]:
    """Bound one tail word's price uniformly over every earlier prefix."""
    bits = [0] * (2 * n) + [(mask >> j) & 1 for j in range(3 * n)] + [0] * 3
    counts = [0]
    h = []
    for k, bit in enumerate(bits):
        h.append(
            QBASE ** (k * (k - 1) // 2)
            * ZBASE**k
            * UBASE ** counts[-1]
            * (1 - UBASE ** (7 * k + bit + 1))
        )
        counts.append(counts[-1] + bit)
    pref = [
        QBASE ** (4 * n * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2)
        * ZBASE**j
        * UBASE ** (7 * (j // 2))
        for j in range(2 * n + 1)
    ]
    rows = []
    for k in range(4 * n, 5 * n):
        row = [pref[j] * h[k - j] for j in range(2 * n + 1)]
        den = math.lcm(*(a.denominator for a in row))
        integers = [int(a * den) for a in row]
        common = math.gcd(*integers)
        rows.append([a // common for a in integers])
    matrix = fmpz_mat(rows).transpose()
    hh, change = matrix.hnf(transform=True)
    ck(
        change * matrix == hh and abs(int(change.det())) == 1,
        'finite-word saturated kernel',
    )
    zeros = [i for i in range(2 * n + 1) if not any(hh[i, j] for j in range(n))]
    ck(len(zeros) == n + 1, 'finite-word kernel rank')
    weights = []
    for p in pref:
        ratio = p / min(pref)
        exponent = floorlog(ratio)
        exponent += int(F(2**exponent) < ratio)
        weights.append(2**exponent)
    lattice = fmpz_mat(
        [[int(change[i, j]) * weights[j] for j in range(2 * n + 1)] for i in zeros]
    ).lll()
    coarse_best = column_best = None
    for i in range(n + 1):
        ck(
            all(int(lattice[i, j]) % weights[j] == 0 for j in range(2 * n + 1)),
            'finite-word weight divisibility',
        )
        ts = [int(lattice[i, j]) // weights[j] for j in range(2 * n + 1)]
        if not ts[-1] % 2:
            continue
        qq = [p * t for p, t in zip(pref, ts)]
        ck(
            all(
                sum(qq[j] * h[k - j] for j in range(2 * n + 1)) == 0
                for k in range(4 * n, 5 * n)
            ),
            'finite-word odd-coset contact',
        )
        qnorm = sum(abs(a) for a in qq)
        coarse = F(2 ** (414 * n * n - 4 * n + 3 * counts[3 * n])) / (
            F(5, 4) * 3 ** (261 * n * n - 27 * n - 1) * qnorm
        )
        gain = floorlog(coarse)
        coarse_best = gain if coarse_best is None else max(coarse_best, gain)
        valuations = [None if not a else v3(a) for a in qq]
        gains = []
        for s in range(2 * n + 1):
            exponent = max([0] + [-a for a in valuations if a is not None])
            for j, val in enumerate(valuations):
                if val is None:
                    continue
                for b in range(4 * n - j):
                    prefix = min(s, b + 1) if b + 1 <= 2 * n else s + counts[b + 1]
                    source_den = 29 * b * (b - 1) // 2 + 32 * b + 2 * prefix + 2
                    exponent = max(exponent, source_den - val)
            price = F(5, 4) * 3**exponent * qnorm
            error = 414 * n * n - 10 * n + 3 * (s + counts[3 * n])
            gains.append(floorlog(F(2**error) / price))
        gain = min(gains)
        column_best = gain if column_best is None else max(column_best, gain)
    ck(column_best is not None, 'finite-word nonempty parity class')
    if coarse_best is None or column_best is None:
        raise ArithmeticError('no parity-class witness found')
    return coarse_best, column_best


def decimation() -> None:
    """Check the signed section identities and distinct argument classes."""
    counts = [0]
    for k in range(256):
        counts.append(counts[-1] + tm(k))
    for r in range(128):
        ck(
            counts[2 * r] == r and counts[2 * r + 1] == r + tm(r),
            'two-section prefix counts',
        )
    ck(
        30 * (-116) - (-30) * 144 != 0,
        'two signed arguments have independent valuation directions',
    )
    for size in (1, 2, 4, 8, 16):
        arguments = []
        for aa, bb in [(149, -125), (119, -95)]:
            for r in range(size):
                shift = size * (size - 1) // 2 + size * r
                arguments.append((size * aa + 144 * shift, size * bb - 116 * shift))
                for s in range(8):
                    k = size * s + r
                    ck(tm(k) == (tm(s) ^ tm(r)), 'signed residue-class splitting')
                    ck(
                        k * (k - 1) // 2
                        == size * size * s * (s - 1) // 2
                        + shift * s
                        + r * (r - 1) // 2,
                        'quadratic residue-class clock',
                    )
        ck(
            len(set(arguments)) == 2 * size,
            'distinct signed arguments after decimation',
        )
        for i, aa in enumerate(arguments):
            for bb in arguments[:i]:
                diff = (aa[0] - bb[0], aa[1] - bb[1])
                multiple = diff[0] % (144 * size * size) == 0 and diff[1] * 144 == diff[
                    0
                ] * (-116)
                ck(not multiple, 'distinct arguments modulo the new base')


def main() -> int:
    """Run the stated finite evidence grid."""
    evidence_parser(__doc__).parse_args()
    for bit in (
        lambda b: 0,
        lambda b: 1,
        tm,
        lambda b: (b * b + 3 * b + 1).bit_count() % 2,
    ):
        source(bit)
    parity_pattern()
    decimation()
    for n in (1, 2, 4, 8):
        witness(n)
    for n, expected in [(1, 11), (2, 37), (3, 62)]:
        costs = [word_cost(n, word) for word in range(2 ** (3 * n))]
        coarse = min(row[0] for row in costs)
        repaired = min(row[1] for row in costs)
        ck(repaired >= expected, 'uniform finite-word full-prefix cost bound')
        print(
            {
                'order': n,
                'tail_words': len(costs),
                'coarse_margin': coarse,
                'column_margin': repaired,
            }
        )
    # The new growing-depth class does not replace the geometric controls.
    for p, d, g, toll in [(3, 1, 1, 1), (3, 2, 1, -1), (5, 2, 3, 7)]:
        factor = 1 - 2**g * F(2, p) ** d
        value = F(toll) / factor
        ck(value == -(p**d) and factor * value == toll, 'cycle filter remains captured')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
