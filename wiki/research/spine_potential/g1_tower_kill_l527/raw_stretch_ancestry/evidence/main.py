"""Exact finite evidence for complete ancestry, companion cuts and source tests.

The default runs all domains stated in evidence/_index.md. All obligations
use integers or rational arithmetic and remain active with python -O.
No finite search establishes the open source-charge supplier or L527.
"""

from fractions import Fraction
import json
from math import prod
from pathlib import Path
import sys

from tools import Checker, evidence_parser
from util.checks import checks, require
from util.escape_rank import run_rank_tests
from util.escape_factors import run_factor_prefix_tests
from util.escape_controls import run_arithmetic_controls
from util.adaptive_minors import adaptive_tests
from util.companions import cut_tests, dual_tests, local_reset_tests, pole_tests
from util.gaussian import explicit_tests, perturbation_tests
from util.irregular import determinant_tests, parity_selected_tests, sparse_two_phase
from util.words import anchors_of, build_row, normalize, orbit, out6, v2
from util.source_kernels import (
    actual_source_tests,
    curvature_tests,
    fixture_tests,
    rational_tests,
)
from util.source_tests import block_test, relation_test, scalar_pade, depth


def paid_normalization_tests():
    """Check complete coefficient products and original-source absorption."""
    rows = merges = absorbed = 0
    for seed in (27, 703, 871, 77031, 837799, 9311213697869632485):
        xs = orbit(seed)
        require(1 in xs, 'the paid-normalization sample terminates')
        for s, h in ((2, 1), (3, 2), (4, 2), (6, 3)):
            selected = [c for c in anchors_of(xs) if v2(xs[c] + 1) >= s]
            if len(selected) < 2:
                continue
            depths, banks, edges, letters = build_row(xs, selected)
            nf = normalize(depths, banks, edges, h, letters)
            q, z, count = nf['q'], h - 1, len(edges)
            base = Fraction(3**s, 3**s - 2 ** (s + 1))
            require(3 ** (s - z) > 2**s, 'positive absorption margin')
            require(nf['C0'] <= out6(banks[0]), 'source coefficient is paid')
            require(
                3 ** ((s - z) * q) <= 2 ** (s * q) * out6(banks[0]) ** s,
                'exact exponential form of gamma q <= log out(M)',
            )
            require(
                prod(b['C'] for b in nf['blocks'])
                <= base**count * 3 ** (z * count) * prod(e['A'] for e in edges),
                'complete normalized product overhead',
            )
            for block in nf['blocks']:
                l, r = block['l'], block['r']
                require(
                    block['C']
                    <= base
                    * 3 ** (z * (r - l))
                    * prod(edges[i]['A'] for i in range(l, r + 1)),
                    'individual full-ancestry coefficient bound',
                )
            rows += 1
            merges += sum(e[0] == 'merge' for e in nf['events'])
            absorbed += nf['absorbed']
    require(merges > 0 and absorbed > 0, 'both forced merging and absorption exercised')
    return rows, merges, absorbed


def native_controls():
    """Reconstruct the seed-seven affine root and retain native cycles."""
    word = list(map(int, '111010010001010'))
    multipliers, carries = [1], [0]
    x = 7
    for i, bit in enumerate(word):
        require(x % 2 == bit, 'seed-seven complete native word')
        x = (3 * x + 1) // 2 if bit else x // 2
        multipliers.append(multipliers[-1] * (3 if bit else 1))
        carries.append(3**bit * carries[-1] + bit * 2**i)
    positions, depths = (0, 4, 7, 11), (3, 1, 1, 1)
    banks = [
        (
            Fraction(multipliers[t], 2 ** (t + d)),
            Fraction(carries[t] + 2**t, 2 ** (t + d)),
        )
        for t, d in zip(positions, depths)
    ]
    vector, scales, tolls = (629, -963, 295, 195), (9, 1, 1, 1), (1, 3, 7, 1)
    require(sum(c * a for c, a in zip(vector, tolls)) == 0, 'native carry annihilator')
    slope, intercept = [
        sum(c * scale * bank[col] for c, scale, bank in zip(vector, scales, banks))
        for col in (0, 1)
    ]
    require(
        (slope, intercept) == (Fraction(9, 4096), Fraction(-63, 4096)),
        'Delta(s)=9(s-7)/4096, with its complete coefficients',
    )
    require(slope * 7 + intercept == 0, 'admissible root seven retained')
    require(3**5 < 2**8 and 5**3 > 2**5, 'native and multiplier-five closing margins')
    for q, offset, seed, period in ((3, -1, 5, 3), (5, 1, 1, 5)):
        x = seed
        for _ in range(period):
            x = (q * x + offset) // 2 if x & 1 else x // 2
        require(x == seed, 'native signed or multiplier-five cyclic control')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary = Checker()
    try:
        native_controls()
        summary.check('native seed-seven root and map controls', True)
        paid = paid_normalization_tests()
        summary.check('paid merge and absorption inequalities', paid[0] > 0)
        dual = dual_tests()
        summary.check('integer-start face through length 18', dual['exhaustive'] == 310)
        cut = cut_tests()
        summary.check(
            'all boundary-zero words through length 15 in both controls',
            all(cut['words'][q]['words'] == 16384 for q in (3, 5)),
        )
        summary.check(
            'complete actual-word normalized sample',
            (cut['actual']['rows'], cut['actual']['blocks']) == (536, 22648),
        )
        summary.check(
            'seed-seven normalized block debts',
            [(b['G'], b['o'], b['e'], b['C']) for b in cut['seed_seven']]
            == [(4, 1, 1, 5), (3, 0, 0, 7), (1, 0, 0, 1)],
        )
        poles, resets = pole_tests(), local_reset_tests()
        summary.check(
            'exact local and switching counterexamples',
            len(poles['constant']) == 6
            and len(poles['ramps']) == 9
            and len(resets) == 3,
        )
        gaussian = explicit_tests()
        summary.check(
            'Gaussian identities and finite actual-source bounds',
            len(gaussian['pade']) == 28 and len(gaussian['finite_actual']) == 4,
        )
        irregular = perturbation_tests()
        summary.check(
            'adapted linear pairs on five schedules', len(irregular['adapted']) == 15
        )
        summary.check(
            'one depth defect defeats the old cancellation',
            [r['v2'] for r in irregular['old_annihilator_failure']] == [93, 107, 121],
        )
        sparse = sparse_two_phase()
        summary.check('explicit sparse phase repair', len(sparse) == 6)
        determinants = determinant_tests()
        witness = json.loads(
            (Path(__file__).parent / 'assets' / 'finite_source.json').read_text()
        )
        summary.check(
            'complete fixed-source witness, including primitive polynomial',
            determinants['fixed_source_witness'] == witness,
        )
        summary.check(
            'full primitive determinant menu', len(determinants['rows']) == 36
        )
        parity = parity_selected_tests()
        summary.check(
            'all tested parity-selected grids have negative margin',
            len(parity) == 18 and all(r['margin'] < 0 for r in parity),
        )
        blocks = block_test()
        summary.check(
            'signed-block nondegeneracy and local ties',
            blocks['words'] == 32768
            and blocks['equal_valuation_cancellation_events'] == 2650,
        )
        relations = relation_test()
        summary.check(
            'exact finite relation certificates',
            [r['no_nonzero_relation_with_all_abs_coeff_le_2pow'] for r in relations]
            == [30, 62, 125, 254, 510],
        )
        for k in range(60):
            require(
                sum(depth(j) for j in range(1, 2 * k + 1))
                == 2 * k * k + 10 * k + (k.bit_count() & 1),
                'automatic even support formula',
            )
            require(
                sum(depth(j) for j in range(1, 2 * k + 2)) == 2 * k * k + 12 * k + 6,
                'automatic odd support formula',
            )
        scalar = [scalar_pade(n) for n in (48, 64, 96, 128)]
        summary.check(
            'fully determined formal-variable comparison',
            [r['best']['margin'] for r in scalar] == [-2, -9, -49, -93],
        )
        summary.check(
            'full weighted and unweighted kernel fixtures', len(fixture_tests()) == 9
        )
        summary.check(
            'same-support rational countercontrols', rational_tests() == [64, 128, 192]
        )
        summary.check(
            'unchanged actual-source kernel witnesses', actual_source_tests() == 7
        )
        summary.check(
            'dyadic curvature and complete finite source', curvature_tests() == 4
        )
        summary.check('complete adaptive minor menus', len(adaptive_tests()) == 7)
        run_rank_tests()
        run_factor_prefix_tests()
        run_arithmetic_controls()
        summary.check('all detailed exact obligations passed', checks.passed)
    except (ArithmeticError, ValueError, StopIteration) as error:
        summary.check('exact evidence completed', False, str(error))
    print(checks.summary())
    return summary.finish()


if __name__ == '__main__':
    sys.exit(main())
