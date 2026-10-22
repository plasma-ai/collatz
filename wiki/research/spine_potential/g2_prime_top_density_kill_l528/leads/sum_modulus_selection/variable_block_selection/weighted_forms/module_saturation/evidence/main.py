"""Exact controls for polynomial defect and integral root-relation costs.

Domain: the literal prefix 010110010111 at r=4 and the one-event
prefixes at r=5,7,15,31,63,127. Integer and Fraction arithmetic;
exact FLINT determinants for normality. From the repository root:
uv run --no-sync python -O <this path>. Expected runtime below a minute.
--quick omits r=15,31,63 but retains the r=127 failure witness.
No files are written. Helpers are imported from the sibling
root_division/evidence/main.py; no private input or source fetch is used.
The checks do not prove uniform integral saturation, an unbounded
height supplier, or exclusion.
"""

from __future__ import annotations

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from flint import ctx, fmpz_mat, nmod_mat

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'root_division' / 'evidence' / 'main.py'
SPEC = spec_from_file_location('weighted_root_division_evidence', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f'cannot load declared helper {SOURCE}')
ev = module_from_spec(SPEC)
SPEC.loader.exec_module(ev)
ctx.threads = 1


def trim(poly):
    a = list(map(F, poly))
    while a and not a[-1]:
        a.pop()
    return a


def add(a, b, scale=1):
    c = [F(0)] * max(len(a), len(b))
    for i, value in enumerate(a):
        c[i] += value
    for i, value in enumerate(b):
        c[i] += scale * value
    return trim(c)


def multiply(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def divide(a, b):
    a, b = trim(a), trim(b)
    ev.require(bool(b), 'division by zero')
    q = [F(0)] * max(0, len(a) - len(b) + 1)
    while a and len(a) >= len(b):
        h, z = len(a) - len(b), a[-1] / b[-1]
        q[h] += z
        a = add(a, [F(0)] * h + [z * x for x in b], -1)
    return trim(q), a


def polynomial_gcd(a, b):
    while b:
        a, b = b, divide(a, b)[1]
    return [x / a[-1] for x in a] if a else []


def determinant_divisor(pairs):
    result = []
    for (q, p), (v, w) in combinations(pairs, 2):
        result = polynomial_gcd(result, add(multiply(q, w), multiply(p, v), -1))
    return result


def primitive_polynomial(a):
    scale = lcm(*(x.denominator for x in a))
    raw = [int(scale * x) for x in a]
    content = gcd(*raw)
    ev.require(content > 0, 'zero polynomial content')
    return [x // content for x in raw]


def padded(a, width):
    ev.require(len(trim(a)) <= width, 'degree exceeds cutoff')
    ev.require(all(F(z).denominator == 1 for z in a), 'nonintegral polynomial')
    return [int(z) for z in a[:width]] + [0] * max(0, width - len(a))


def coordinates(q, lift):
    q = padded(q, len(lift))
    ev.require(
        all((F(x) / z).denominator == 1 for x, z in zip(q, lift, strict=True)),
        'nonintegral centered vector',
    )
    return [int(F(x) / z) for x, z in zip(q, lift, strict=True)]


def check_pair(checker, q, p, data):
    _, lift, b, rows, _, _, _ = data
    q, p = padded(q, len(lift)), padded(p, len(lift))
    u = coordinates(q, lift)
    checker.check(
        'explicit numerator equals convolution', ev.pair(u, lift, b) == (q, p)
    )
    checker.check(
        'exact centered order equations',
        all(sum(x * y for x, y in zip(row, u, strict=True)) == 0 for row in rows),
    )
    return u


def rank(rows, width):
    return width - len(ev.nullspace(rows, width))


def check_literal_control(checker):
    bits = tuple(map(int, '010110010111'))
    data = ev.centered_data(bits, 4)
    _, lift, b, rows, _, _, _ = data
    n, d, order, s = 9, 8, 13, 6
    full = ev.nullspace(rows, n)
    lower = ev.nullspace(
        rows + [[0] * d + [1], [lift[k] * b[d - k] for k in range(n)]], n
    )
    checker.check('full and lower dimensions', (len(full), len(lower)) == (5, 3))
    checker.check(
        'actual all-H1 span is full', max(abs(z) for u in full for z in u) == 3
    )
    scale = 3 ** sum(bits)
    normal = F(
        int(
            fmpz_mat(
                [[int(scale * b[i + j + 1]) for j in range(s)] for i in range(s)]
            ).det()
        ),
        scale**s,
    )
    checker.check('literal normal determinant', normal == F(327680, 10460353203))
    roots, pairs, wrong = [], [], None
    for v in lower:
        q, p = ev.pair(v, lift, b)
        checker.check('both degrees permit multiplication', q[-1] == p[-1] == 0)
        q2, p2 = multiply(q, [-1024, 1458]), multiply(p, [-1024, 1458])
        u = check_pair(checker, q2, p2, data)
        checker.check(
            '2C multiplication norm', max(map(abs, u)) <= 3211 * max(map(abs, v))
        )
        checker.check(
            'division recovers twice the original',
            ev.check_division(checker, u, data) == [2 * z for z in v],
        )
        if wrong is None and any(z % 2 for z in u):
            k = next(k for k, z in enumerate(u) if z % 2)
            wrong = (v, k, F(u[k], 2))
        roots.append(u)
        pairs.append(ev.pair(u, lift, b))
    base = next(v for v in full if ev.cleared(ev.pair(v, lift, b)[0]))
    chosen = roots + [base]
    pairs.append(ev.pair(base, lift, b))
    checker.check(
        'chosen span dimension and evaluated rank',
        rank(chosen, n) == 4
        and rank([[ev.cleared(q), ev.cleared(p)] for q, p in pairs], 2) == 1,
    )
    divisor = determinant_divisor(pairs)
    checker.check(
        'minor gcd is X^N C',
        divisor[:order] == [0] * order
        and primitive_polynomial(divisor[order:]) == [-512, 729],
    )
    repair = [ev.pair(v, lift, b) for v in lower] + [ev.pair(base, lift, b)]
    checker.check(
        'repaired minor gcd is X^N', determinant_divisor(repair) == [0] * order + [F(1)]
    )
    checker.check(
        'repaired evaluation rank is two',
        rank([[ev.cleared(q), ev.cleared(p)] for q, p in repair], 2) == 2,
    )
    checker.check(
        'multiplication by C alone is not integral',
        wrong == ([1, -1, -1, 0, 1, 0, 0, 0, 0], 1, F(3211, 2)),
    )
    z0 = ev.positive_anchor(bits)
    ev.literal_end(checker, bits, z0)


def check_derivative(checker, q, p, quotient_q, quotient_p, seed):
    d = len(q) - 1
    q_prime = [k * q[k] for k in range(1, d + 1)]
    p_prime = [k * p[k] for k in range(1, d + 1)]
    derivative_value = seed * ev.cleared(q_prime) - 217 * ev.cleared(p_prime)
    quotient_value = seed * ev.cleared(quotient_q) - 217 * ev.cleared(quotient_p)
    checker.check(
        'derivative functional equals cleared quotient',
        derivative_value == quotient_value,
    )
    checker.check(
        'wrong omitted derivative scale is detected',
        derivative_value != 0 and 729 * derivative_value != quotient_value,
    )


def check_family(checker, r):
    j = (r - 1) // 2
    s, d, h = 3 * j + 2, 2 * r, j - 1
    n = d + 1
    bits = tuple(int(i == s - 1) for i in range(3 * r))
    data = ev.centered_data(bits, r)
    _, lift, b, _, a, m, _ = data
    checker.check(
        'normal alignment and centered factors',
        3 * r + 1 == 2 * s
        and a - s == r
        and m == 0
        and lift == [3 if k <= r else 2 for k in range(n)],
    )
    b1 = ([3, -3], [3] + [0] * (s - 1) + [-1])
    b2 = ([-3] + [0] * (s - 1) + [2], [-3] * s)
    check_pair(checker, *b1, data)
    check_pair(checker, *b2, data)
    determinant = add(multiply(b1[0], b2[1]), multiply(b1[1], b2[0]), -1)
    checker.check('basis monomial determinant', determinant == [0] * (2 * s) + [2])
    prime = 101
    normal = nmod_mat(
        [
            [
                int(F(b[i + k + 1]).numerator)
                * pow(F(b[i + k + 1]).denominator, -1, prime)
                % prime
                for k in range(s)
            ]
            for i in range(s)
        ],
        prime,
    ).det()
    expected = (-1) ** ((s - 1) * (s - 2) // 2) * 2 * pow(3, -s, prime) % prime
    checker.check('closed normal determinant modulo 101', int(normal) == expected != 0)
    full = [coordinates([0] * k + q, lift) for q, _ in (b1, b2) for k in range(j + 1)]
    checker.check(
        'full rational basis has unit centered norm',
        len(full) == r + 1 and max(abs(z) for u in full for z in u) == 1,
    )
    c = [-512, 729]
    cb2 = (multiply(c, b2[0]), multiply(c, b2[1]))
    chosen = [
        ([0] * k + q, [0] * k + p)
        for q, p, count in ((*b1, j + 1), (*cb2, j))
        for k in range(count)
    ]
    chosen_norm = 0
    base_eval = ev.cleared(padded(b1[0], n)), ev.cleared(padded(b1[1], n))
    for q, p in chosen:
        u = coordinates(q, lift)
        chosen_norm = max(chosen_norm, max(map(abs, u)))
        checker.check(
            'chosen span evaluates on one line',
            ev.cleared(padded(q, n)) * base_eval[1]
            == ev.cleared(padded(p, n)) * base_eval[0],
        )
    checker.check(
        'chosen codimension-one basis norm', len(chosen) == r and chosen_norm == 729
    )
    checker.check(
        'chosen module determinant is C X^N',
        add(multiply(b1[0], cb2[1]), multiply(b1[1], cb2[0]), -1)
        == [0] * (2 * s) + [-1024, 1458],
    )
    rp = tuple(padded([0] * h + poly, n) for poly in b1)
    tp = tuple(padded(add(poly, cp), n) for poly, cp in zip(b1, cb2, strict=True))
    ru = check_pair(checker, *rp, data)
    tu = check_pair(checker, *tp, data)
    q_r, q_t = ev.cleared(rp[0]), ev.cleared(tp[0])
    g = gcd(abs(q_r), abs(q_t))
    checker.check(
        'exact primitive cancellation coefficients',
        (q_r // g, q_t // g) == (512**h, 729**h),
    )
    checker.check(
        'small primitive-repair input rows',
        max(map(abs, ru)) == 1 and max(map(abs, tu)) == 730,
    )
    wu = [729**h * z - 512**h * w for z, w in zip(ru, tu, strict=True)]
    vu = ev.check_division(checker, wu, data)
    checker.check('ambient-degree quotient coordinate', vu[h] == -(729 ** (h - 1)))
    checker.check(
        'quotient has no scalar-content repair',
        gcd(*(z * factor for z, factor in zip(vu, lift, strict=True))) == 1,
    )
    checker.check(
        'cheap all-generator repair',
        (ev.divide(padded(cb2[0], n)), ev.divide(padded(cb2[1], n)))
        == (padded(b2[0], n), padded(b2[1], n)),
    )
    if r in (5, 7):
        z0 = ev.positive_anchor(bits)
        ev.literal_end(checker, bits, z0)
        wq, wp = ev.pair(wu, lift, b)
        vq, vp = ev.pair(vu, lift, b)
        check_derivative(checker, wq, wp, vq, vp, 217 - 128 * z0)
    h1, h4 = n**4 * 3**r, n**16 * 3 ** (4 * r)
    for k in (1, r, n):
        box = 217 * h4 // (k * h1)
        checker.check('relation height is paid', k * box * h1 <= 217 * h4)
        checker.check(
            'four-direction count comparison', (box + 1) ** 5 > k * n**5 * 3 ** (15 * r)
        )
    if r == 127:
        checker.check('named quadratic-cost failure', abs(vu[h]) > n**8 * h1**2 * 3211)
        print(
            'r=127: primitive quotient maxnorm has',
            max(map(abs, vu)).bit_length(),
            'bits; suggested allowance has',
            (n**8 * h1**2 * 3211).bit_length(),
            'bits; cheap repair has norm 1.',
        )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_literal_control(checker)
    for r in (5, 7, 127) if args.quick else (5, 7, 15, 31, 63, 127):
        check_family(checker, r)
    print(
        'The deliberately trapped spans are not the actual spans of all bounded generators; the latter are full in these controls.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
