"""Exact evidence for projected charts, paid spans and bounded-run prices.

Replays six original-chart and four separated-chart coefficient lattices,
their primitive completeness certificates, actual image indices, full
integer kernel equations and integer height comparisons. Reconstructs the
small degree and boundary counterexamples and all separated extrema at
n=2,3,4. Literal ternary and quinary block maps and complete affine forms
are checked on positive finite prefixes. Uses python-flint and the shared
polynomial algebra; normally completes in a few seconds. These finite
checks do not prove a cofinal degree, height or nonvanishing supplier.
"""

import json
import math
import sys
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[1] / 'polynomial_saturation/evidence/util'
sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(HERE / 'util'))
from algebra import require
from checks import (
    check,
    degree_counterexamples,
    extrema,
    gaussian_failure,
    image_index,
    quadratic_cutoff,
)
from common import det_data, numerator_matrix, word
from exchange import block_test
from macros import FAMILIES, block, finite
from original import verify_projected
from separated import data, verify

ctx.threads = 1
sys.set_int_max_str_digits(0)


def original_families(checker):
    cases = [
        (4, 'tm', 2, 8, 131),
        (8, 'tm', 9, 15, 457),
        (8, 'center', 9, 9, 384),
        (8, 'center', 10, 18, 440),
        (10, 'tm', 15, 18, 682),
        (10, 'center', 15, 15, 673),
    ]
    for n, family, degree, rank, paid in cases:
        path = HERE / 'assets' / f'origin_{n}_{family}_{degree}.json'
        stored = json.loads(path.read_text())
        require(
            (stored['n'], stored['name'], stored['D'], stored['paid_bits'])
            == (n, family, degree, paid),
            'Specified original-chart fixture',
        )
        require(stored['word'] == word(family, n), 'Exact local binary word')
        result = verify_projected(path)
        require(result['rank'] == rank, 'Full coefficient dimension')
        index = int(stored['index_ratio'])
        require(
            index > 2**503 if (n, family, degree) == (8, 'center', 9) else index == 1,
            'Exact image obstruction or unit repair',
        )
        checker.check(
            f'origin n={n} {family} D={degree}: full paid span >{paid} bits', True
        )


def separated_families(checker):
    cases = [
        (4, 'tm', 5, 17, 9, 9, 106, 9, 59),
        (8, 'tm', 24, 77, 17, 3107638644, 336, 138, 171),
        (8, 'center', 25, 85, 14, 3590061868, 299, 171, 138),
        (4, 'boundary', 16, 20, 60, 2, 49, 15, 49),
    ]
    for n, family, degree, gain, rank, height, paid, index_power, quadratic in cases:
        path = HERE / 'assets' / f'separated_{n}_{family}_{degree}.json'
        stored = json.loads(path.read_text())
        require(
            (stored['n'], stored['name'], stored['D'], stored['paid_bits'])
            == (n, family, degree, paid),
            'Specified separated-chart fixture',
        )
        expected_word = (
            list(map(int, '00000001110')) if family == 'boundary' else word(family, n)
        )
        require(stored['word'] == expected_word, 'Exact local binary word')
        require(len(stored['P']) == rank, 'Specified coefficient rank')
        require(
            max(abs(x) for row in stored['P'] for x in row) == height,
            'Specified free coefficient height',
        )
        require(data(n, stored['word'])[-1] == gain, 'Actual cofactor degree excess')
        verify(path)
        require(
            int(image_index(path)['index']) == 2**index_power,
            'Actual nonunit image index in the prime-to-six lattice',
        )
        require(
            quadratic_cutoff(path)['paid_bits'] == quadratic,
            'Common-top mod-three certificate at the quadratic cutoff',
        )
        checker.check(
            f'separated n={n} {family}: >{paid} bits; quadratic cutoff >{quadratic}',
            True,
        )


def obstructions(checker):
    t = det_data(3, list(map(int, '00001001')), 'ternary')
    require(
        (t['a3'], t['t3_slack'], t['c3']) == (32, -4, 4),
        'Ternary cancellation price cannot be omitted',
    )
    t = det_data(6, list(map(int, '00000000110000110')), 'leading')
    require(
        (t['lc'], t['c3'], t['deficit']) == (-3, 9, 4),
        'The first surviving leading coefficient need not be a ternary unit',
    )
    degree_counterexamples()
    gaussian_failure()
    for n, letters, degree in [(3, '00010001', 2), (4, '00000001110', 5)]:
        w = list(map(int, letters))
        at = check(n, w, degree)
        after = check(n, w, degree + 1)
        require(
            at['top_rank_Q'] == n + 1 and at['top_rank_mod']['3'] == n,
            'Actual integral boundary obstruction modulo three',
        )
        require(
            after['top_rank_mod']['3'] == n + 1, 'One-degree repair in this fixture'
        )
        if n == 4:
            require(
                at['top_rank_mod']['2'] == n and after['top_rank_mod']['2'] == n + 1,
                'The second boundary fixture fails and repairs at both primes',
            )
    require(
        fmpz_mat([[1, 1], [1, 1]]).det() == 0,
        'Invented matching weights do not certify rank',
    )
    checker.check(
        'exact cancellation, degree, scalar-denominator and boundary counterexamples',
        True,
    )


def edge(checker):
    y = fmpz_poly([0, 1])
    for n in (2, 3, 4, 8):
        _, _, _, delta, numerators = numerator_matrix(n, word('edge', n))
        common = delta
        for row in numerators:
            for f in row:
                common = common.gcd(f)
        reduced = delta // common
        expected = fmpz_poly([1])
        for j in range(2, n):
            expected *= 1 - y**j
        require(
            reduced == expected or reduced == -expected,
            'Exact edge projected denominator',
        )
    require(
        math.prod(9**j - 8**j for j in range(2, 8)) == 172852393970984845119065,
        'Edge last-direction integer at order eight',
    )
    checker.check('edge quotient denominator and exact last-direction model', True)


def exchange(checker):
    for family in ('tm', 'center', 'edge'):
        result = block_test(8, family)
        require(
            result['paid_bits'] >= 350,
            'Paid first test of the determinant-exchange chart',
        )
        if family == 'tm':
            require(
                int(result['chart_gcd']) == 17,
                'Few-shift charts retain a common odd index',
            )
        if family == 'edge':
            require(
                int(result['chart_gcd']) == math.prod(9**j - 8**j for j in range(2, 8)),
                'Few-shift edge charts retain the full long-direction factor',
            )
    checker.check(
        'determinant-exchange first tests and few-shift residual indices at n=8', True
    )


def macros(checker):
    expected = {
        ('GE3', 3): (9, 8, [5, 7], [4, 6], 13),
        ('GE11', 3): (2187, 2048, [2363, 2491], [2224, 2352], 4843),
        ('GE3', 5): (25, 8, [7, 9], [4, 10], 37),
        ('GE11', 5): (78125, 2048, [26623, 26751], [3792, 4176], 84429),
    }
    for (name, multiplier), (p, q, cs, es, c) in expected.items():
        values = [block(bits, multiplier) for bits in FAMILIES[name]]
        require(
            values == [(p, cc, q) for cc in cs], 'Literal complete affine macro maps'
        )
        deposits = [(multiplier - 2) * cc + q - p for cc in cs]
        require(
            deposits == es and p - q + 2 * max(es) == c,
            'Full deposit and height constants',
        )
        if multiplier == 3:
            m = 4 if name == 'GE3' else 3
            require(
                2 * (2 * m + 1) * p * q * (p * q + 1) ** (2 * m)
                < (p - q) ** 2 * q ** (5 * m),
                'Exact initial source-factor descent threshold',
            )
            require(
                7 * q**5 > 9 * (p * q + 1) ** 2,
                'Threshold persists at every larger order',
            )
        require(
            (q**5 > (p * q + 1) ** 2) == ((name, multiplier) != ('GE3', 5)),
            'Quinary GE11 has positive support budget; GE3 does not',
        )
        for m in (3, 5):
            finite(name, multiplier, m)
    for bits in FAMILIES.values():
        p, _, q = block(bits[0], 3)
        quotient, remainder = divmod(fmpz_poly([-p, q]), fmpz_poly([-p, q]))
        require(
            not remainder and quotient == fmpz_poly([1]),
            'Integral source-factor transport',
        )
    checker.check(
        'two literal macro grammars, all original affine deposits and quinary controls',
        True,
    )


def controls(checker):
    for n in (4, 8, 10):
        e, v = 68 * n * n + 46 * n, 120 * n * n + 75 * n + 7
        require(
            5**e > 2**v, 'Full quinary denominator already exceeds original precision'
        )
    for multiplier, sign, seed in [
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
    ]:
        state, seen = seed, []
        while state not in seen and len(seen) < 100:
            seen.append(state)
            state = state // 2 if state % 2 == 0 else (multiplier * state + sign) // 2
        require(
            state == seed and min(seen) > 0 and len(seen) < 100,
            'Native signed and quinary cycles remain intact',
        )
    checker.check('binary-ramp quinary denominator price retained', True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        extrema()
        checker.check(
            'all separated extrema and exchanges for every word at n=2,3,4', True
        )
        obstructions(checker)
        edge(checker)
        exchange(checker)
        original_families(checker)
        separated_families(checker)
        macros(checker)
        controls(checker)
    except Exception as error:
        checker.check('complete exact replay', False, repr(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
