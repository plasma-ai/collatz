"""Exact boundary lifts, origin recovery, counterexamples, and macro controls.

Checks the finite clauses of L9966--L9973 and the accompanying research
examples. Arithmetic is integral polynomial, rational, or integer; rounded
logarithms are descriptive only. Dependencies: python-flint and tools.Checker.
Run from the repository root with uv run --no-sync python <this path>.
The default run is complete, normally under one minute, with one FLINT thread.
It does not certify a uniform height bound, a degree cutoff, or L528.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from common import (
    BASE,
    E_V,
    ONE,
    ZERO,
    center_bits,
    degree,
    evaluate,
    full_pair,
    load,
    mono,
    phi_bits,
    poly_kernel_ok,
    rank,
    require,
    tm_bits,
)
from boundary import boundary, determinant, germ_stats
from families import boundary_failure, concentrated
from joint import expensive_control, joint_lift
from lattices import WORDS, deep, shift
from module_images import coefficient_body_images, two_row_failure
from origin import run_checks
from sections import price, sections

ctx.threads = 1
P = fmpz_poly


def check_pair(n, rows, bits, floor, valuation=None):
    """Check full original rows, unaltered homogenization, and a strict price."""
    require(len(rows) == 2, 'Two supplied original rows')
    ph = phi_bits(n, bits)
    require(
        all(poly_kernel_ok(n, ph, row) for row in rows), 'Full polynomial equations'
    )
    vals = [evaluate(row) for row in rows]
    e, v = E_V(n)
    height = max(abs(x) for row in vals for x in row)
    require(2**floor * 5 * height * 3**e < 2**v, 'Strict original surplus')
    pairs = [full_pair(n, row, bits) for row in vals]
    require(rank(pairs) == 2, 'Original evaluation pair rank')
    require(
        max(abs(x) for pair in pairs for x in pair) <= 5 * height * 3**e,
        'Complete original pair height',
    )
    value = germ_stats(determinant(n, ph, *rows))['actual']
    require(value is not None and value < 24 * n + 7, 'Boundary certificate threshold')
    if valuation is not None:
        require(value == valuation, 'Exact boundary determinant valuation')


def finite_rows():
    """Replay held and new witnesses without rerunning their lattice search."""
    for filename, n, key, indices, floor, val, bits in (
        ('center_five.json', 5, 'selected', (0, 1), 254, 0, center_bits(5)),
        ('center_six.json', 6, 'selected', (0, 1), 353, 1, center_bits(6)),
        ('center_six.json', 6, 'reduced', (5, 4), 337, 2, center_bits(6)),
        ('thue_morse_six.json', 6, 'selected', (0, 3), 305, 5, tm_bits(6)),
    ):
        obj = load(filename)
        check_pair(n, [[P(p) for p in obj[key][i]] for i in indices], bits, floor, val)
    obj = json.loads((HERE / 'assets/thue_morse_eight.json').read_text())
    require(obj['n'] == 8 and obj['cutoff'] == 52, 'Thue-Morse witness domain')
    prefix = obj['prefix']
    require(
        prefix == tm_bits(8)[: len(prefix)] and len(prefix) >= 73, 'Full fixed prefix'
    )
    rows = [[P(p) for p in row] for row in obj['rows']]
    require(
        all(len(row) == 17 and degree(row) == 52 for row in rows), 'Witness dimensions'
    )
    check_pair(8, rows[:2], tm_bits(8), 636, 3)
    check_pair(8, rows[1:], tm_bits(8), 636, 0)
    require(
        determinant(8, phi_bits(8, tm_bits(8)), *rows[1:])[0] == -9,
        'Odd constant boundary determinant',
    )
    for obj in json.loads((HERE / 'assets/original_lifts.json').read_text()):
        n = obj['n']
        require(n in (8, 10), 'Retained original lift order')
        rows = [[P(p) for p in row] for row in obj['rows']]
        expected = 108 if n == 8 else 177
        require(
            [degree(row) for row in rows] == [expected, expected], 'Full lifted degrees'
        )
        check_pair(n, rows, tm_bits(n), 424 if n == 8 else 607, 1 if n == 8 else 2)


def zero_fibre():
    """Check shifts, exact integral zero pairs, and the coefficient contraction."""
    boundary_failure()
    for n in (2, 3, 4, 6):
        for name in ('zero', 'TM', 'center'):
            bits = WORDS[name](n)
            ph = phi_bits(n, bits)
            rows = deep(n, ph, 2)
            require(len(rows) == n - 1, 'Depth-two dimension')
            a, b = 2 ** (24 * n + 7), 3 ** (16 * n + 5)
            for u in rows[:2]:
                su = shift(u, 1)
                pu, ps = full_pair(n, u, bits), full_pair(n, su, bits)
                require(
                    all(b * x == a * y for x, y in zip(ps, pu)),
                    'Full-prefix shift identity',
                )
                x = [b * s - a * r for s, r in zip(su, u)]
                require(full_pair(n, x, bits) == (0, 0), 'Integral zero fibre')
                require(
                    (b - a) * max(map(abs, u)) <= max(map(abs, x)),
                    'Division contraction',
                )


def origin_and_modules():
    """Check quantitative recovery and its proper-module and point limitations."""
    records = run_checks()
    concentrated_records = [r for r in records if r['name'] == 'concentration_zero']
    require([r['h'] for r in concentrated_records] == [81, 140, 306], 'Origin orders')
    center = next(r for r in records if r['name'] == 'center_six.json')
    require(center['h'] == 6 and center['leading_minor'] == 4, 'Center origin minor')
    require(center['strict_surplus_floor'] >= 342, 'Recovered center price')
    nonzero = [
        row for row in center['six_quotient_images'] if any(x != '0' for x in row)
    ]
    require(
        nonzero
        == [
            ['-4', '0', '0', '0', '0', '0'],
            ['-162', '39', '-4', '16', '46', '-39'],
            ['4', '0', '0', '0', '0', '0'],
        ],
        'Three exact quotient violations',
    )
    tm8 = next(r for r in records if r['name'] == 'fixed_TM8_degree57')
    require(
        tm8['leading_minor'] == -51
        and tm8['point_rank'] == 9
        and tm8['pair_rank'] == 2,
        'Degree-57 fixed-word origin test',
    )
    require(tm8['strict_surplus_floor'] >= 609, 'Degree-57 complete price')
    require(max(tm8['output_heights']) < 2**14, 'Degree-57 coefficient height')
    tm6 = next(r for r in records if r['name'] == 'thue_morse_six.json')
    require(
        any(a > 2**700 * b for a, b in zip(tm6['output_heights'], tm6['input_heights'])),
        'Unnecessary constant cofactor height growth',
    )
    bodies = coefficient_body_images()
    require(
        [x['origin_rank'] for x in bodies] == [7, 5], 'Full and selected origin ranks'
    )
    require(
        [x['boundary_index'] for x in bodies] == [1, 1],
        'Both boundary images are Z squared',
    )


def joint_and_failures():
    """Check all six quotient equations, both lifts, and the expensive control."""
    result = joint_lift()
    require(
        result['indices'] == [3, 4, 5, 56, 57, 59, 60, 62], 'Retained joint columns'
    )
    require(
        result['odd_minor'] == -1 and result['height_bound'] == 241920,
        'Charged joint minor',
    )
    require(
        result['output_heights'] == [4, 7] and result['strict_surplus_floor'] >= 349,
        'Actual selected-module lifts',
    )
    obj = load('center_six.json')
    v = [[P(row[34 * k : 34 * (k + 1)]) for k in range(13)] for row in obj['V']]
    rows = [[P(p) for p in row] for row in result['rows']]
    require(
        rows == [v[5], [a + b - c for a, b, c in zip(v[3], v[4], v[5])]],
        'Explicit two-row formula',
    )
    expensive_control()
    for n in (3, 4, 6, 8):
        concentrated(n)
        out = two_row_failure(n)
        require(
            out['determinant']['actual'] == 3 * (8 * n + 3),
            'Ambient division obstruction',
        )


def degree_counterexample():
    """Use exact rational polynomial row reduction, not a modular screen."""
    from polynomial_basis import kernel

    degrees, rows, _ = kernel(list(map(int, '00010010010')), 4, rational=True)
    require(degrees == [5, 5, 10, 10, 18], 'Exact minimal kernel degrees')
    leading = [
        max(i for i, p in enumerate(row) if p.degree() == max(x.degree() for x in row))
        for row in rows
    ]
    require(
        len(set(leading)) == 5, 'Distinct leading positions certify reduced degrees'
    )


def block(bits, multiplier):
    """Return the literal shortcut affine numerator and power-of-two denominator."""
    p, c, q = 1, 0, 1
    for bit in bits:
        if bit == '1':
            p, c = multiplier * p, multiplier * c + q
        else:
            require(bit == '0', 'Binary shortcut word')
        q *= 2
    return p, c, q


def macros_and_cones():
    """Check literal deposits, full finite prefixes, and both exact Farkas witnesses."""
    families = {
        'GE3': ('110', '101'),
        'GE11': ('11110111000', '11110110100'),
        'GE_bin': ('1101110', '1110110'),
    }
    expected = {
        ('GE3', 3): (9, 8, [4, 6]),
        ('GE11', 3): (2187, 2048, [2224, 2352]),
        ('GE_bin', 3): (243, 128, [172, 136]),
        ('GE3', 5): (25, 8, [4, 10]),
        ('GE11', 5): (78125, 2048, [3792, 4176]),
        ('GE_bin', 5): (3125, 128, [564, 264]),
    }
    count = 0
    for name, words in families.items():
        for prime in (3, 5):
            p, _, q = block(words[0], prime)
            deposits = [(prime - 2) * block(w, prime)[1] + q - p for w in words]
            require(
                (p, q, deposits) == expected[name, prime],
                'Literal macro price and deposits',
            )
            require(
                all(block(w, prime)[::2] == (p, q) for w in words),
                'Common affine scale',
            )
            require(
                0 < min(deposits) and q < p < q * q, 'Restricted theorem hypotheses'
            )
            for size in (4, 8, 16):
                half = [i.bit_count() % 2 for i in range(size)]
                for complement in (False, True):
                    tape = half + [(1 - x if complement else x) for x in half]
                    pp, cc, qq = block(''.join(words[x] for x in tape), prime)
                    source = (-cc * pow(pp, -1, qq)) % qq + qq
                    literal_state = source
                    for bit in ''.join(words[x] for x in tape):
                        require(
                            literal_state % 2 == int(bit),
                            'Every requested original parity',
                        )
                        literal_state = (
                            (prime * literal_state + 1) // 2
                            if bit == '1'
                            else literal_state // 2
                        )
                    states = [(prime - 2) * source + 1]
                    for x in tape:
                        numerator = p * states[-1] + deposits[x]
                        require(numerator % q == 0, 'Every finite state integral')
                        states.append(numerator // q)
                    require(
                        states[-1] == (prime - 2) * literal_state + 1,
                        'Literal and macro endpoints agree',
                    )
                    sign = 1 if complement else -1
                    correction = sum(deposits) if complement else 0
                    w = [
                        (p - q) * (states[r] + sign * states[r + size]) + correction
                        for r in range(size + 1)
                    ]
                    require(
                        all(q * w[r + 1] == p * w[r] for r in range(size)),
                        'Repeated/complement recurrence',
                    )
                    require(
                        w[0] != 0 and w[0] % q**size == 0,
                        'Integer nonvanishing and divisibility',
                    )
                    require(
                        abs(w[0])
                        <= (2 * (p - q) * states[0] + 4 * max(deposits))
                        * Fraction(p, q) ** size,
                        'Full original-source height',
                    )
                    count += 1
    require(count == 36, 'Finite macro coverage')
    for m, word, functional, expected_dots in (
        (5, '111101100100011', [-6, -9, -10, -5, -2], [3, 5, 1, 2, 2, 6, 1, 1, 1, 1]),
        (
            8,
            '11111101101010110011000010000000',
            [-15, -32, -40, -48, -52, -41, -28, -15],
            [
                13,
                26,
                9,
                20,
                16,
                7,
                1,
                1,
                1,
                1,
                1,
                1,
                5,
                1,
                25,
                27,
                1,
                12,
                19,
                4,
                4,
                8,
                8,
                17,
            ],
        ),
    ):
        s = list(map(int, word))
        dots = [
            sum(functional[r] * (s[i + r + 1] - s[i + r]) for r in range(m))
            for i in range(len(s) - m)
        ]
        require(
            dots == expected_dots and min(dots) > 0,
            'Exact strict separation of the positive cone',
        )


def truncated_sections():
    """Check the best literal denominator price, keeping the small-order exception."""
    for n in (4, 6, 8, 10):
        for length in sorted(set((0, 4 * n, 8 * n + 2, n * n, 2 * n * n))):
            results = [
                price(n, tm_bits(n), row) for row in sections(n, tm_bits(n), length)
            ]
            # Use an integer comparison for the sign, not rounded logarithms.
            for result in results:
                require(
                    result['exact_error'], 'Measured error is below the omitted tail'
                )
                require(
                    result['pair_height_exceeds_precision'] or (n == 4 and length == 0),
                    'Only the stated small-order exception may be paid',
                )
            if n == 8 and length == 66:
                require(
                    [r['error_order'] for r in results] == [6992, 6994],
                    'Exact TM8 errors',
                )
                require(
                    [r['denominator_exponent'] for r in results] == [4496, 4494],
                    'Exact TM8 denominators',
                )


def controls():
    """Keep complete native-five prices and all named signed/quinary cycles."""
    for n in (2, 3, 4, 8, 12, 24):
        e, v = E_V(n)
        require(5**e > 2**v, 'Quinary denominator already exceeds precision')
    for prime, sign, seed in (
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
    ):
        x, seen = seed, set()
        while x not in seen and len(seen) < 100:
            seen.add(x)
            x = x // 2 if x % 2 == 0 else (prime * x + sign) // 2
        require(
            x == seed and min(seen) > 0 and len(seen) < 100,
            'Positive native cycle retained',
        )


def main():
    """Fail loudly on every rejected mathematical obligation."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('full-prefix finite rows and exact original prices', finite_rows),
        ('integral zero fibre and shift controls', zero_fibre),
        ('quantitative origin recovery and six quotient equations', origin_and_modules),
        ('joint unit-boundary lifts and paid counterexamples', joint_and_failures),
        ('rational degree counterexample', degree_counterexample),
        ('literal macro and sign-cone controls', macros_and_cones),
        ('exactly priced truncated sections', truncated_sections),
        ('native-five price and signed cycles', controls),
    ):
        try:
            check()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, repr(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
