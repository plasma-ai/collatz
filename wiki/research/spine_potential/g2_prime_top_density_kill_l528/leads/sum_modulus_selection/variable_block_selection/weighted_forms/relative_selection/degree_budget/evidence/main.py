"""Exact actual-degree, simultaneous-relation and exceptional-prime checks.

From the repository root: uv run --no-sync python -O <this path>.
Integer, Fraction and exact FLINT arithmetic, one thread; a few seconds.
All retained cases run in both default and quick modes. No files are written.
The declared helper is relative_selection/evidence/main.py and its public
jet_selection -> module_saturation -> root_division import chain.
Finite controls are not infinite positive realizers or a uniform selector.
"""

from __future__ import annotations

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, gcd
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat, nmod_poly

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'evidence' / 'main.py'
SPEC = spec_from_file_location('degree_budget_relative_helpers', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f'cannot load declared helper {SOURCE}')
rel = module_from_spec(SPEC)
SPEC.loader.exec_module(rel)
ev = rel.ev
ctx.threads = 1


def value(poly):
    result = F(0)
    for z in reversed(list(poly)):
        result = result * F(512, 729) + int(z)
    return result


def degree(pair):
    return max(p.degree() for p in pair)


def paired(checker, pair, data, r, label):
    """Check the same vector's centered integrality, numerator and order."""
    q, p = pair
    u = rel.coordinates(q, data[1])
    checker.check(
        f'{label}: integral numerator identity',
        tuple(map(fmpz_poly, ev.pair(u, data[1], data[2]))) == pair,
    )
    checker.check(
        f'{label}: all original order equations',
        all(sum(a * z for a, z in zip(row, u, strict=True)) == 0 for row in data[3]),
    )
    checker.check(f'{label}: original degree bound', degree(pair) <= 2 * r)
    return u


def check_actual_degree(checker):
    x = fmpz_poly([0, 1])
    cases = []
    for r in (1, 2, 4, 8):
        for bit in (0, 1):
            bits = (bit,) * (3 * r + 1)
            if bit:
                pair = (3 ** (2 * r - 1) * (3 - 2 * x), fmpz_poly([3 ** (2 * r)]))
            else:
                pair = (1 - x, fmpz_poly([1]))
            cases.append((r, bits, pair))
    for r in (9, 17):
        s = (3 * r + 1) // 2
        _, b1, b2, _, _ = rel.one_event(r, s)
        bits = tuple(int(j == s - 1) for j in range(3 * r + 1))
        cases.extend((r, bits, pair) for pair in (b1, b2))
    for i, (r, bits, pair) in enumerate(cases):
        data = ev.centered_data(bits, r)
        u = paired(checker, pair, data, r, f'degree case {i}')
        z = ev.positive_anchor(bits)
        ev.literal_end(checker, bits, z)
        a, d, n, actual = 217 - 128 * z, 2 * r, 2 * r + 1, degree(pair)
        raw = a * value(pair[0]) - 217 * value(pair[1])
        exact, padded = 729**actual * raw, 729**d * raw
        checker.check(
            'actual-degree integer and nonzero finite value',
            exact.denominator == 1 and exact != 0,
        )
        checker.check(
            'exact degree normalization', padded == 729 ** (d - actual) * exact
        )
        checker.check(
            'unchanged original center',
            len(u) == d + 1 and all(z == 0 for z in u[actual + 1 :]),
        )
        sa, minimum = data[0][data[4]], data[5]
        integer = int(exact)
        valuation = (abs(integer) & -abs(integer)).bit_length() - 1
        checker.check(
            'same centered valuation with actual degree', valuation >= 27 * r + 9 + sa
        )
        j = F(integer, 2**sa)
        bound = F(
            (abs(a) + 217)
            * n
            * (n + 1)
            * 729**actual
            * 3 ** (sa - minimum)
            * rel.norm(u),
            2**sa,
        )
        checker.check(
            'actual integer J and coefficient bound',
            j.denominator == 1 and abs(j) <= bound,
        )
        checker.check('missing degree factor rejected', actual < d and exact != padded)
        if i == len(cases) - 1:
            checker.check(
                'one fewer clearing power fails',
                (729 ** (actual - 1) * value(pair[0])).denominator != 1,
            )
    checker.check('declared actual-degree coverage', len(cases) == 12)
    checker.check(
        'strict unbounded forcing margin', 3**18 < 2**29 and 217 * 729 == 158193
    )


def inverse(checker, e, ell):
    modulus, h = 3**ell, (ell + 5) // 6
    inv = pow(1024, -1, modulus)
    b = fmpz_poly(
        [
            ((-1) ** e * comb(e + j - 1, j) * 729**j * pow(inv, e + j, modulus))
            % modulus
            for j in range(h)
        ]
    )
    k = fmpz_poly([-1024, 729])
    remainder = 1 - b * k**e
    ev.require(
        all(int(z) % modulus == 0 for z in remainder), 'nonintegral inverse quotient'
    )
    d = fmpz_poly([int(z) // modulus for z in remainder])
    checker.check('exact modular inverse identity', b * k**e + modulus * d == 1)
    checker.check(
        'inverse degree payment', b.degree() <= h - 1 and d.degree() <= h + e - 1
    )
    checker.check(
        'prime-three gain is already a degree gain',
        modulus <= 729**h <= 729 ** (h - 1 + e),
    )
    return b, d, h


def at_twice_x(poly):
    return fmpz_poly([int(z) * 2**j for j, z in enumerate(poly)])


def hermite(checker, e, h):
    r, s = 2 * h + 2 * e + 1, 3 * h + 3 * e + 2
    x, b1, b2, data, bits = rel.one_event(r, s)
    c, modulus = 729 * x - 512, 729**h + 512**h
    coefficients = [modulus ** (e - 1)]
    for j in range(1, e):
        numerator = -sum(
            comb(h, i) * 512 ** (h - i) * coefficients[j - i]
            for i in range(1, min(h, j) + 1)
        )
        ev.require(numerator % modulus == 0, 'nonintegral Hermite coefficient')
        coefficients.append(numerator // modulus)
    f = 729**h * sum((coefficients[j] * c**j for j in range(e)), fmpz_poly())
    content = gcd(*(int(z) for z in 2**e * f))
    primitive = fmpz_poly([-int(z) // content for z in 2**e * f])
    pair = (primitive * b2[0], primitive * b2[1])
    u = paired(checker, pair, data, r, f'Hermite e={e},h={h}')
    checker.check('complete projected scalar content removed', gcd(*u) == 1)
    checker.check(
        'Hermite quotient remains nonzero on the line',
        value(b1[0] * pair[1] - b1[1] * pair[0]) != 0,
    )
    checker.check('actual Hermite degree', degree(pair) == s + e - 1)
    return r, s, x, b1, b2, data, bits, primitive, pair, u


def check_inverse_and_rays(checker):
    cases = [(e, ell) for e in (1, 2, 3, 4, 8) for ell in (1, 5, 6, 7, 12, 13, 60, 186)]
    for e, ell in cases:
        inverse(checker, e, ell)
    checker.check('declared inverse coverage', len(cases) == 40)
    b, _, _ = inverse(checker, 1, 7)
    k = fmpz_poly([-1024, 729])
    wrong = fmpz_poly([int(z) * (-1) ** j for j, z in enumerate(b)])
    checker.check(
        'wrong geometric sign rejected', any(int(z) % 3**7 for z in 1 - wrong * k)
    )
    checker.check(
        'missing factor two rejected',
        any(int(z) % 3**7 for z in 1 - b * fmpz_poly([-512, 729])),
    )
    checker.check(
        'insufficient inverse degree rejected',
        any(int(z) % 3**7 for z in 1 - fmpz_poly([b[0]]) * k),
    )

    expected = {
        (3, 32): (608, 879),
        (3, 64): (1216, 1604),
        (4, 32): (914, 892),
        (4, 64): (1826, 1617),
        (4, 128): (3652, 3052),
        (8, 32): (2140, 945),
    }
    first = None
    for (e, h), sizes in expected.items():
        result = hermite(checker, e, h)
        r, _, _, _, _, _, _, _, pair, u = result
        budget = 729 ** (2 * r - degree(pair)) * (2 * r + 1) ** 16 * 3 ** (4 * r)
        checker.check(
            'displayed Hermite bit lengths',
            (rel.norm(u).bit_length(), budget.bit_length()) == sizes,
        )
        checker.check(
            'displayed exact budget outcome', (rel.norm(u) <= budget) == (e == 3)
        )
        if (e, h) == (3, 32):
            first = result
    ev.require(first is not None, 'missing relative rounding control')
    r, _, x, b1, b2, data, _, f, pair, u = first
    c, e, ell = 729 * x - 512, 3, 186
    root = ((2 * c) ** e * b2[0], (2 * c) ** e * b2[1])
    base = rel.coordinates(root[0], data[1])
    top = degree(root) + f.degree()
    b, d, h = inverse(checker, e, ell)
    q = 3**ell
    bx, dx = at_twice_x(b), at_twice_x(d)
    w0 = tuple(dx * p for p in pair)
    correction = -bx * f
    rounded = fmpz_poly(
        [rel.nearest(F(int(z), q * 2**j)) * 2**j for j, z in enumerate(correction)]
    )
    output = tuple(w0[j] - rounded * root[j] for j in (0, 1))
    v = paired(checker, output, data, r, 'relative rounded output')
    checker.check(
        'exact unrounded class identity',
        all(q * w0[j] - pair[j] == correction * root[j] for j in (0, 1)),
    )
    checker.check(
        'all degrees used in the correction',
        top == 112 and h == 31 and top + h - 1 == 2 * r,
    )
    lhs, rhs = b1[0] * output[1] - b1[1] * output[0], b1[0] * pair[1] - b1[1] * pair[0]
    checker.check(
        'determinant functional divides exactly', q * value(lhs) == value(rhs) != 0
    )
    generators = [
        rel.coordinates((2 * x) ** j * root[0], data[1])
        for j in range(correction.degree() + 1)
    ]
    bound = F(rel.norm(u), q) + F(sum(rel.norm(v) for v in generators), 2)
    checker.check(
        'legal rounding norm bound',
        rel.norm(v) <= bound < (2 * r + 1) ** 16 * 3 ** (4 * r),
    )
    checker.check(
        'integer shifted correction norm bounds',
        all(rel.norm(v) <= 3**j * rel.norm(base) for j, v in enumerate(generators)),
    )
    checker.check(
        'relative rounding displayed sizes',
        rel.norm(u).bit_length() == 608 and rel.norm(v).bit_length() == 313,
    )
    checker.check(
        'input already fits direct degree allowance',
        rel.norm(u) < 729 ** (2 * r - degree(pair)) * (2 * r + 1) ** 16 * 3 ** (4 * r),
    )


def check_simultaneous(checker):
    expected = {
        (33, 3): (139, 349, 430, 127),
        (65, 4): (248, 855, 791, 225),
        (129, 4): (458, 1698, 1517, 435),
    }
    for (r, e), sizes in expected.items():
        s = (3 * r + 1) // 2
        x, b1, b2, data, bits = rel.one_event(r, s)
        c, k = 729 * x - 512, 1458 * x - 1024
        h2 = (2 * r + 1) ** 8 * 3 ** (2 * r)
        m = h2 // (4 * 3211**e)
        alphas = (
            [fmpz_poly([m])]
            + [m * k**i - k ** (i - 1) for i in range(1, e)]
            + [-(k ** (e - 1))]
        )
        pairs = [
            (alpha * b1[0] + k**e * x**i * b2[0], alpha * b1[1] + k**e * x**i * b2[1])
            for i, alpha in enumerate(alphas)
        ]
        rows = [
            paired(checker, pair, data, r, f'constant input r={r},i={i}')
            for i, pair in enumerate(pairs)
        ]
        checker.check(
            'all constant inputs and shifts fit H2 by proved bound',
            h2 >= 8 * 3211 ** (e + 1)
            and max(rel.norm(v) for v in rows) <= h2 // (2 * 3211),
        )
        jets = [[rel.jet.jet(q, j, 2 * r) for q, _ in pairs] for j in range(e)]
        relations = ev.nullspace(jets, e + 1)
        expected_relation = [m**i for i in range(e + 1)]
        checker.check(
            'all constant jet relations have the claimed primitive ray',
            len(relations) == 1
            and relations[0] in (expected_relation, [-z for z in expected_relation]),
        )
        g = sum((m**i * x**i for i in range(e + 1)), fmpz_poly())
        combined = tuple(
            sum((m**i * pair[j] for i, pair in enumerate(pairs)), fmpz_poly())
            for j in (0, 1)
        )
        checker.check(
            'exact simultaneous telescoping identity',
            combined == (k**e * g * b2[0], k**e * g * b2[1]),
        )
        quotient = (g * b2[0], g * b2[1])
        v = paired(checker, quotient, data, r, 'primitive constant quotient')
        checker.check(
            'complete scalar normalization and exact norm',
            gcd(*v) == 1 and rel.norm(v) == m**e,
        )
        checker.check(
            'constant quotient nonvanishing',
            value(b1[0] * quotient[1] - b1[1] * quotient[0]) != 0,
        )
        budget = 729 ** (2 * r - degree(quotient)) * h2**2
        checker.check(
            'constant relation actual-degree failure',
            (rel.norm(v) > budget) == (e == 4),
        )
        checker.check(
            'floor lower bound for the unbounded comparison', m >= F(h2, 8 * 3211**e)
        )
        shifted = tuple(k * z for z in pairs[0])
        shifted_u = paired(checker, shifted, data, r, 'needed polynomial shift')
        checker.check(
            'needed shift really belongs to the H2 family', rel.norm(shifted_u) <= h2
        )
        repair = tuple(m * pairs[1][j] + pairs[0][j] - m * shifted[j] for j in (0, 1))
        small = 1 + m * (x - k)
        checker.check(
            'exact polynomial cancellation',
            repair == (k**e * small * b2[0], k**e * small * b2[1]),
        )
        repaired = (small * b2[0], small * b2[1])
        w = paired(checker, repaired, data, r, 'repaired primitive quotient')
        checker.check(
            'repaired exact norm and degree',
            rel.norm(w) == 1457 * m and degree(repaired) == s + 1,
        )
        checker.check(
            'repaired height and nonzero value',
            rel.norm(w) < h2**2 and value(small) == 1 + m * F(512, 729),
        )
        g1 = alphas[0] * x - alphas[1]
        g2 = alphas[0] * x**2 - alphas[2]
        checker.check(
            'determinant defect exactly e',
            g1 == small and g2 == (x + k) * g1 - x and g1.gcd(g2).degree() == 0,
        )
        physical = pairs[0][0] * pairs[1][1] - pairs[1][0] * pairs[0][1]
        checker.check(
            'physical denominators lose degree',
            physical == 2 * x ** (3 * r + 1) * k**e * small
            and (physical // c**e).degree() == 3 * r + 2 > 2 * r - e,
        )
        checker.check('removing the monomial would lose order', int(small[0]) != 0)
        checker.check(
            'displayed simultaneous bit lengths',
            (
                max(rel.norm(v) for v in rows).bit_length(),
                rel.norm(v).bit_length(),
                budget.bit_length(),
                rel.norm(w).bit_length(),
            )
            == sizes,
        )


def check_exceptional_prime(checker):
    word = '001101010010000111110111110000100101011000011010100100001111101'
    bits = tuple(map(int, word))
    r, s, d, order = 21, 32, 42, 64
    checker.check(
        'literal exceptional-prime domain', len(bits) == 3 * r and (2 * s + 1) // 3 == r
    )
    data = ev.centered_data(bits, r)
    scale = 3 ** data[0][2 * s - 1]
    hankel = fmpz_mat(
        [[int(scale * data[2][i + j + 1]) for j in range(s)] for i in range(s)]
    )
    checker.check('exceptional prefix is normal over Q', hankel.det() != 0)
    signs = [1] + [1 if pow(j, 20, 41) == 1 else -1 for j in range(1, 41)]
    checker.check(
        'literal bit origins and cumulative transitions',
        bits == tuple(int(signs[j % 41] != signs[(j + 1) % 41]) for j in range(63)),
    )
    coefficients = [int(z.numerator) * pow(z.denominator, -1, 5) % 5 for z in data[2]]
    checker.check(
        'full cumulative modular source',
        coefficients == [signs[j % 41] % 5 for j in range(order)],
    )
    q = nmod_poly([1, 4, 0, 2, 3, 3, 0, 0, 3, 4, 2, 3, 1, 2, 0, 0, 2, 2, 3, 0, 1, 4], 5)
    p = nmod_poly([1, 0, 0, 0, 2, 3, 2, 2, 2, 1, 2, 0, 2, 4, 2, 2, 0, 4, 3, 0, 1], 5)
    periodic = nmod_poly([1] + [0] * 40 + [-1], 5)
    checker.check(
        'literal complete finite-field identity',
        q * nmod_poly(signs, 5) == p * periodic,
    )
    checker.check(
        'modular order on the literal prefix',
        all((q * nmod_poly(coefficients, 5) - p)[j] == 0 for j in range(order)),
    )
    checker.check(
        'cross-product degree is strictly below order',
        q.degree() == 21 and p.degree() == 20 and q.degree() + d < order,
    )
    x = 512 * pow(729, -1, 5) % 5
    checker.check(
        'modular evaluation is exactly one', x == 3 and q(x) != 0 and p(x) == q(x)
    )
    bad = [1] + [pow(2 * pow(3, -1, 5) % 5, bit, 5) for bit in bits]
    checker.check(
        'noncumulative weights rejected',
        any((q * nmod_poly(bad, 5) - p)[j] != 0 for j in range(order)),
    )
    qrow = [data[1][k] * pow(x, k, 5) % 5 for k in range(d + 1)]
    prow = [
        data[1][k]
        * sum(coefficients[j - k] * pow(x, j, 5) for j in range(k, d + 1))
        % 5
        for k in range(d + 1)
    ]
    rows = [[z % 5 for z in row] for row in data[3]]
    rank = nmod_mat(rows, 5).rank()
    checker.check(
        'all-pair modular implication by the actual row space',
        nmod_mat(
            rows + [[(p - q) % 5 for p, q in zip(prow, qrow, strict=True)]], 5
        ).rank()
        == rank,
    )
    checker.check(
        'modular image has exactly one direction',
        nmod_mat(rows + [qrow, prow], 5).rank() == rank + 1,
    )
    z = ev.positive_anchor(bits)
    literal = int(
        '702414400575272643660824379644859317273189658649236379819887912904266277814174378671073299027163487758618183206812610669011285210107670587860201204248909077484712439293852194439164'
    )
    checker.check('displayed finite-cylinder anchor', z == literal)
    ev.literal_end(checker, bits, z)
    a = 217 - 128 * z
    checker.check(
        'seed discrepancy forces the extra prime', a % 5 == 0 and (a - 217) % 5 == 3
    )
    checker.check(
        'primitive seed direction does not supply five', (217 // gcd(217, a)) % 5 != 0
    )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_actual_degree(checker)
    check_inverse_and_rays(checker)
    check_simultaneous(checker)
    check_exceptional_prime(checker)
    print(
        'Actual-degree, simultaneous-operation and exceptional-prime controls checked; uniform selection remains open.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
