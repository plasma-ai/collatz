"""Exact finite evidence for L778 and centered overlap cancellation.

Domain: all 3r-bit binary prefixes for r=1,2,3; sixteen literal finite
positive cylinders; box inequalities through r=64; the specified overlap
frames and failure controls; and the retained 511-bit source at r=128.
Arithmetic: integers, Fraction, and exact FLINT rank. Run from the root:
uv run --no-sync python -O <this path>. Expected full runtime <1 minute.
No files are written. Inputs: assets/chain_pair.json and
../../evidence/assets/normal_plane_obstruction.json. --quick omits r=3 enumeration
and the two full degree-256 overlap reconstructions; the two retained
forms are still checked directly. No asymptotic selection is inferred.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from functools import reduce
from itertools import pairwise, product
from math import gcd
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

X = F(512, 729)


def counts(bits: list[int] | tuple[int, ...]) -> list[int]:
    """Exclusive cumulative counts, including the endpoint."""
    s = [0]
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError('nonbinary source')
        s.append(s[-1] + bit)
    return s


def v2(value: int | F) -> int:
    """Finite valuation, with zero rejected."""
    value = F(value)
    if not value:
        raise ValueError('zero valuation')
    a, b = abs(value.numerator), value.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def v3(value: int) -> int:
    """Finite three-adic valuation, used on actual integer macro anchors."""
    if not value:
        raise ValueError('zero valuation')
    value = abs(value)
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent


def centered(s: list[int], r: int) -> tuple:
    """The integral matrix, ordered for the stated overlap construction."""
    d = 2 * r
    a = d + (r + 1) // 2
    indices = sorted(range(d + 1, 3 * r + 1), key=lambda j: (abs(j - a), j))
    rows = []
    for j in indices:
        h = j - a
        row = []
        for k in range(d + 1):
            e = s[j - k] - s[a - k]
            row.append(2**e * 3 ** (h - e) if h >= 0 else 2 ** (-h + e) * 3 ** (-e))
        rows.append(row)
    m = min(s[a - k] - s[d - k] for k in range(d + 1))
    lift = [2 ** (s[a] - s[a - k]) * 3 ** (s[a - k] - m) for k in range(d + 1)]
    return rows, lift, a, m, indices


def original(s: list[int], r: int) -> list[list[int]]:
    """L777's different row normalization, used only for its stated control."""
    d = 2 * r
    return [
        [2 ** (s[j - k] - s[j - d]) * 3 ** (s[j] - s[j - k]) for k in range(d + 1)]
        for j in range(d + 1, 3 * r + 1)
    ]


def overlap_kernel(rows: list[list[int]]) -> list[list[int]]:
    """Adjacent nonzero gcd cancellations; rational span, not saturation."""
    n = len(rows[0])
    vectors = [[int(i == k) for i in range(n)] for k in range(n)]
    images = [list(col) for col in zip(*rows, strict=True)]
    for h in range(len(rows)):
        new_vectors, new_images = [], []
        previous = None
        for k, vector in enumerate(vectors):
            value = images[k][h]
            if not value:
                new_vectors.append(vector)
                new_images.append(images[k])
                continue
            if previous is not None:
                left = images[previous][h]
                common = gcd(left, value)
                u, v = value // common, -left // common
                result = [
                    u * x + v * y
                    for x, y in zip(vectors[previous], vector, strict=True)
                ]
                content = reduce(gcd, result)
                if not content:
                    raise ValueError('a nontrivial cancellation lifted to zero')
                result = [x // content for x in result]
                image = [
                    u * x + v * y
                    for x, y in zip(images[previous], images[k], strict=True)
                ]
                if any(x % content for x in image):
                    raise ValueError('nonintegral primitive lift')
                image = [x // content for x in image]
                if any(image[: h + 1]):
                    raise ValueError('lost order equation')
                new_vectors.append(result)
                new_images.append(image)
            previous = k
        vectors, images = new_vectors, new_images
    return vectors


def lift_pair(u: list[int], s: list[int], r: int) -> tuple[list[int], list[int]]:
    """Compute the integral lift without a rational numerator approximation."""
    _, lift, a, m, _ = centered(s, r)
    d = 2 * r
    q = [v * w for v, w in zip(u, lift, strict=True)]
    p = [
        sum(
            u[k] * 2 ** (s[a] - s[a - k] + s[j - k]) * 3 ** (s[a - k] - s[j - k] - m)
            for k in range(j + 1)
        )
        for j in range(d + 1)
    ]
    return q, p


def coefficient(q: list[int], s: list[int], j: int) -> F:
    """Direct convolution in Q, independent of the lift's numerator formula."""
    return sum((F(v) * F(2, 3) ** s[j - k] for k, v in enumerate(q[: j + 1])), F(0))


def cleared_evaluation(poly: list[int], degree: int) -> int:
    """Return 729^degree times evaluation at 512/729."""
    return sum(v * 512**k * 729 ** (degree - k) for k, v in enumerate(poly))


def positive_anchor(bits: tuple[int, ...] | list[int]) -> int:
    """Invert the full literal shortcut parity cylinder, choosing a positive lift."""
    parity = [b for e in bits for depth in (2 + e, 2, 2) for b in [1] * depth + [0]]
    carry, odds = 0, 0
    for j, bit in enumerate(parity):
        carry = 3**bit * carry + bit * (1 << j)
        odds += bit
    modulus = 1 << len(parity)
    return (-carry * pow(3**odds, -1, modulus) % modulus) + 1 + modulus


def check_small(checker: Checker, quick: bool) -> None:
    """Compare every small lift with direct rational convolution."""
    total = 0
    for r in range(1, 3 if quick else 4):
        d, n = 2 * r, 2 * r + 1
        for bits in product((0, 1), repeat=3 * r):
            s = counts((*bits, 0, 1, 1, 0, 1))
            rows, lift, a, m, indices = centered(s, r)
            checker.check(
                'centered integer row bounds',
                all(
                    1 <= v <= 3 ** abs(j - a)
                    for row, j in zip(rows, indices, strict=True)
                    for v in row
                ),
            )
            checker.check(
                'centered height exponent sum',
                sum(abs(j - a) for j in indices) == r * r // 4,
            )
            checker.check(
                'common three-content and complement bound',
                0 <= m <= s[a - d] and s[a] - m <= d,
            )
            checker.check(
                'exact diagonal and row scaling',
                all(
                    F(rows[i][k])
                    == F(2, 3) ** (s[j - k] - s[a - k])
                    * (3 ** (j - a) if j >= a else 2 ** (a - j))
                    for i, j in enumerate(indices)
                    for k in range(n)
                ),
            )
            family = overlap_kernel(rows)
            checker.check(
                'small integer family has full rational span',
                fmpz_mat(family).rank() == n - fmpz_mat(rows).rank(),
            )
            for u in family:
                q, p = lift_pair(u, s, r)
                checker.check(
                    'integral lift coefficients',
                    all(isinstance(v, int) for v in q + p)
                    and q == [v * w for v, w in zip(u, lift, strict=True)],
                )
                checker.check(
                    'direct numerator convolution',
                    all(coefficient(q, s, j) == p[j] for j in range(d + 1)),
                )
                checker.check(
                    'direct formal order',
                    all(coefficient(q, s, j) == 0 for j in range(d + 1, 3 * r + 1)),
                )
                checker.check(
                    'actual integral norm bound',
                    sum(map(abs, q + p))
                    <= (n + 1) * 3 ** (s[a] - m) * sum(map(abs, u)),
                )
                tail = [coefficient(q, s, j) for j in range(3 * r + 1, 3 * r + 5)]
                checker.check(
                    'tail coefficient valuation',
                    all(not v or v2(v) >= s[a] for v in tail),
                )
            total += 1
    print(f'Checked centered lift and direct convolution on {total} binary prefixes.')


def check_cylinders(checker: Checker) -> None:
    """Check the valuation against independently inverted parity cylinders."""
    cases = 0
    prime_three_witnesses = 0
    for r in range(1, 5):
        size = 3 * r + 3
        for seed in range(4):
            bits = tuple(((j * j + seed * j + seed) % 7) % 2 for j in range(size))
            s = counts(bits)
            rows, _, a, _, _ = centered(s, r)
            z0 = positive_anchor(bits)
            z = F(z0)
            anchors = [z0]
            for macro, e in enumerate(bits):
                old = z
                for depth in (2 + e, 2, 2):
                    checker.check(
                        'literal positive depth',
                        z > 0 and z.denominator == 1 and v2(z) == depth,
                    )
                    z = (3**depth * z + 2**depth) / 2 ** (depth + 1)
                checker.check(
                    'macro prime-three identity',
                    217 - 128 * z == -F(3 ** (6 + e), 2 ** (2 + e)) * old
                    and (z + 4) % 729 == 0,
                )
                if macro:
                    checker.check(
                        'exact seed valuation after two macros',
                        z.denominator == 1 and v3(int(217 - 128 * z)) == 6 + e,
                    )
                anchors.append(int(z))
            psi = sum((X**j * F(2, 3) ** s[j] for j in range(1, size + 1)), F(0))
            checker.check(
                'finite literal telescope',
                z0 == X**size * F(2, 3) ** s[-1] * z - F(217, 128) * psi,
            )
            for u in overlap_kernel(rows):
                q, p = lift_pair(u, s, r)
                value = (217 - 128 * z0) * cleared_evaluation(
                    q, 2 * r
                ) - 217 * cleared_evaluation(p, 2 * r)
                checker.check(
                    'finite evaluated valuation',
                    not value or v2(value) >= 27 * r + 9 + s[a],
                )
            shifted = counts(bits[2:])
            shifted_rows, _, _, _, _ = centered(shifted, r)
            seed = 217 - 128 * anchors[2]
            checker.check('shifted seed is divisible by 729', seed % 729 == 0)
            for u in overlap_kernel(shifted_rows):
                q, p = lift_pair(u, shifted, r)
                value = seed * cleared_evaluation(q, 2 * r) - 217 * cleared_evaluation(
                    p, 2 * r
                )
                residue = -217 * 512 ** (2 * r) * p[-1]
                checker.check(
                    'leading numerator congruence', (value - residue) % 729 == 0
                )
                if p[-1] % 729:
                    prime_three_witnesses += 1
                    checker.check(
                        'prime-three selection really escapes',
                        value != 0 and v3(value) < 6,
                    )
            cases += 1
    checker.check(
        'the prime-three selection test is exercised', prime_three_witnesses > 0
    )
    print(f'Checked {cases} literal positive finite cylinders.')


def check_counting_and_controls(checker: Checker) -> None:
    """Exercise count boundaries, the frame quotient and deliberate failures."""
    for r in range(1, 65):
        n, rr = 2 * r + 1, r * r // 4
        h0 = n * 3 ** ((r + 3) // 4)
        checker.check(
            'anisotropic one-vector count', (h0 + 1) ** (r + 1) > n**r * 3**rr
        )
        for p in range(1, 5):
            h = n ** (4 * p) * 3 ** (p * r)
            codim = (r + 4 * p - 1) // (4 * p)
            checker.check('short-span boundary count', (h + 1) ** codim > n**r * 3**rr)
    checker.check('forcing exponential margin', 3**18 == 387420489 < 536870912 == 2**29)
    s = counts((1, 1, 1))
    rows, lift, _, _, _ = centered(s, 1)
    u = [0, 1, -1]
    q, p = lift_pair(u, s, 1)
    checker.check(
        'literal centered all-one example',
        rows == [[1, 1, 1]]
        and lift == [9, 6, 4]
        and q == [0, 6, -4]
        and p == [0, 6, 0],
    )
    checker.check(
        'omitted lift powers fail order', coefficient([0, 3, -1], s, 3) == F(2, 3) != 0
    )
    checker.check(
        'excess content removal is nonintegral',
        any(F(v, 3).denominator != 1 for v in q),
    )
    checker.check(
        'wrong negative row scale is nonintegral', (3 * F(3, 2)).denominator != 1
    )
    for r in (1, 2):
        for bits in product((0, 1), repeat=3 * r):
            mat = original(counts(bits), r)
            for row in mat:
                for left, right in pairwise(row):
                    u0, v0 = right - left, 3 * left - 2 * right
                    checker.check(
                        'original split and inverse',
                        u0 >= 0
                        and v0 >= 0
                        and u0 * v0 == 0
                        and 2 * u0 + v0 == left
                        and 3 * u0 + v0 == right,
                    )
    control = original(counts(tuple(map(int, '00101101100010'))), 4)[0]
    checker.check(
        'failed second split on literal row',
        control[:4] == [32, 48, 72, 72]
        and (control[1] - control[0], control[3] - control[2]) == (16, 0)
        and (0 - 16, 3 * 16 - 2 * 0) == (-16, 48),
    )
    const = original(counts((1, 1, 1)), 1)[0]
    checker.check(
        'discarded-overlap control', const == [4, 6, 9] and F(9, 2) not in (1, F(3, 2))
    )
    for d in range(2, 9):
        u = [[int(j == k + 1) - int(j == k) for j in range(d + 1)] for k in range(d)]
        v = [
            [3 * int(j == k) - 2 * int(j == k + 1) for j in range(d + 1)]
            for k in range(d)
        ]
        checker.check(
            'integral frame generators',
            all(
                3 * u[k][j] + v[k][j] - 2 * u[k + 1][j] - v[k + 1][j] == 0
                for k in range(d - 1)
                for j in range(d + 1)
            ),
        )
        checker.check(
            'explicit frame quotient',
            all(
                v[k][j]
                == v[0][j]
                + 3 * u[0][j]
                + sum(u[i][j] for i in range(1, k))
                - 2 * u[k][j]
                for k in range(1, d)
                for j in range(d + 1)
            ),
        )


def check_retained(checker: Checker, quick: bool) -> None:
    """Replay the fixed overlap failure and its two deflated arithmetic forms."""
    here = Path(__file__).resolve().parent
    witness = json.loads((here / 'assets' / 'chain_pair.json').read_text())
    source = json.loads(
        (
            here.parent.parent / 'evidence' / 'assets' / 'normal_plane_obstruction.json'
        ).read_text()
    )
    bits = tuple(map(int, source['eta_prefix']))
    r, d, n = witness['r'], 2 * witness['r'], 2 * witness['r'] + 1
    checker.check(
        'retained input identity by mathematical data',
        r == 128
        and len(bits) == 511
        and witness['indices'] == [125, 128]
        and len(witness['u']) == 2,
    )
    s = counts(bits)
    rows, _, a, _, _ = centered(s, r)
    checker.check('hard prefix rank', fmpz_mat(rows).rank() == r)
    checker.check(
        'counting supplies 122 short directions here',
        n - r - ((r + 15) // 16 - 1) == 122,
    )
    if not quick:
        family = overlap_kernel(rows)
        norms = [sum(map(abs, u)) for u in family]
        h = n**16 * 3 ** (4 * r)
        checker.check('centered family cardinality', len(family) == 129)
        checker.check(
            'centered primitive family exact order',
            all(
                not sum(v * w for v, w in zip(row, u, strict=True))
                for row in rows
                for u in family
            ),
        )
        checker.check(
            'centered family norm endpoints',
            (min(norms).bit_length(), max(norms).bit_length(), h.bit_length())
            == (1049, 1619, 940),
        )
        checker.check(
            'every constructed centered column misses the box',
            min(norms) > n * h and all(max(map(abs, u)) > h for u in family),
        )
        checker.check(
            'literal selected columns',
            witness['u'] == [family[i] for i in witness['indices']],
        )
        old = overlap_kernel(original(s, r))
        old_norms = [sum(map(abs, u)) for u in old]
        checker.check(
            'uncentered family norm endpoints',
            (min(old_norms).bit_length(), max(old_norms).bit_length()) == (1158, 1713),
        )
        checker.check(
            'uncentered family misses the stated polynomial budget',
            min(old_norms) > n**16 * 5 ** (2 * r),
        )
        print(
            'Reconstructed both degree-256 primitive overlap families; neither meets its stated fixed box.'
        )
    evaluated = []
    for offset, u in enumerate(witness['u']):
        checker.check(
            'retained u is a nonzero integral order vector',
            len(u) == n
            and any(u)
            and all(isinstance(v, int) for v in u)
            and all(
                not sum(v * w for v, w in zip(row, u, strict=True)) for row in rows
            ),
        )
        q, p = lift_pair(u, s, r)
        checker.check(
            'retained pair direct numerator',
            all(coefficient(q, s, j) == p[j] for j in range(d + 1)),
        )
        checker.check(
            'retained pair direct order',
            all(coefficient(q, s, j) == 0 for j in range(d + 1, 3 * r + 1)),
        )
        content = reduce(gcd, q + p)
        q, p = [v // content for v in q], [v // content for v in p]
        first = next(k for k in range(n) if q[k] or p[k])
        last = max(k for k in range(n) if q[k] or p[k])
        q, p = q[first : last + 1], p[first : last + 1]
        degree, order = last - first, 3 * r + 1 - first
        valuation = 9 * order + s[a] - v2(content)
        checker.check(
            'primitive and monomial deflation',
            reduce(gcd, q + p) == 1
            and (first, degree, order, valuation)
            == [(119, 137, 266, 2503), (128, 128, 257, 2419)][offset],
        )
        qv, pv = cleared_evaluation(q, degree), cleared_evaluation(p, degree)
        checker.check(
            'finite evaluated size with all losses paid',
            abs(217 * (qv - pv)) + 128 * 2**33 * abs(qv) < 2**valuation,
        )
        evaluated.append((qv, pv))
    checker.check(
        'arithmetic nonvanishing of at least one form',
        evaluated[0][0] * evaluated[1][1] != evaluated[1][0] * evaluated[0][1],
    )
    changed = witness['u'][0].copy()
    changed[0] += 1
    checker.check(
        'coefficient mutation fails order',
        any(sum(v * w for v, w in zip(row, changed, strict=True)) for row in rows),
    )
    checker.check(
        'finite cylinder precision covers both forms',
        9 * 385 + s[385] >= 27 * r + 9 + s[a],
    )
    print(
        'Checked the retained two deflated forms: degrees 137/128, orders 266/257, valuation bounds 2503/2419, and z<=2^33 size exclusion.'
    )


def main() -> int:
    """Run all declared checks and propagate their actual verdict."""
    args = evidence_parser(
        'Check centered weighted integral forms and finite overlap tests.'
    ).parse_args()
    checker = Checker(quiet=True)
    check_small(checker, args.quick)
    check_cylinders(checker)
    check_counting_and_controls(checker)
    check_retained(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
