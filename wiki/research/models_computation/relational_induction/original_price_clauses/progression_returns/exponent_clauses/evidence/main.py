"""Exact checks for finite-phase bounds and guarded exponent junctions.

From the repository root:
uv run --no-sync python wiki/research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/evidence/main.py

Checks two rational moment certificates at phase 6 and precision 9; all
equal-slope words through phase 10; native suffix witnesses; finite charges
through exponent 3000; the complete larger-head charge reduction; a bounded
inverse diagnostic; the literal 527/526 seed; and both parameterized lift
junctions with exact modular guards and altered-map controls; the depth-16
centered-return census, four source-realized return clauses, and the prescribed
512-clock asymmetric trace. Uses standard-library integer/Fraction arithmetic
and tools.Checker. Expected runtime below
two minutes on one CPU, below 4 GiB. --quick retains the full domain.
No files are written. Failure remains nonzero under python -O. The universal
arguments are in the owning pages; these checks prove no complete coverage,
unrestricted inverse-tree absence, global trace or convergence conjecture.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import evidence_parser
from util import calibration, charges, closing_macro, equality, future_heads
from util import center_async, center_checks, center_tree
from util import incoming_search, lift_macro, measure
from util.common import CHECK, require


def native(x, word):
    for letter in word:
        require((letter == 'O') == bool(x & 1), 'entire retained word is native')
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return x


def main():
    evidence_parser(__doc__).parse_args()
    expected = {
        40: Fraction(10739666506339574626201, 18139852800000000000000),
        278: Fraction(161486014570092334376189, 272097792000000000000000),
    }
    for b0, value in expected.items():
        actual = measure.certificate(b0)
        require(actual == value, f'exact phase-six rational upper certificate: b0={b0}')
        require(actual < Fraction(594, 1000), 'strict upper bound below one')
    require(
        measure.bound(2, 1, -1, 1, Fraction(1, 10000)) == 1
        and Fraction(2048, 2187) < 1,
        'conditional linear-bound counterexample',
    )
    result = calibration.run()
    require(
        result['conditional_checks'] == 605 and result['five_formal_defect'] == -17462,
        'finite lower-bound calibration and native control defect',
    )
    for row in equality.run():
        if row['a'] not in (159, 239):
            continue
        phase = row['I']
        expected_words = (
            []
            if phase == 0
            else [
                {
                    'word': (
                        {159: 'OOOOOEOO', 239: 'OOOOEOOO'}[row['a']]
                        + 'EE'
                        + 'O' * (phase - 1)
                    ),
                    'n_minus_p': 0,
                }
            ]
        )
        require(
            row['integral'] == expected_words,
            'equal-slope words reduce to the unpaid original',
        )
    witnesses = json.loads(
        (Path(__file__).parent / 'assets/suffix_words.json').read_text()
    )
    require(len(witnesses) == 11, 'declared finite native witness collection')
    for row in witnesses:
        n, d, source, head = row['N'], row['d'], row['F'], row['G']
        a, c, den = calibration.data(source)
        b, e, den2 = calibration.data(head)
        require(
            den == den2 and 3**d * a == b and c - a == e - b,
            'retained literal witness has zero affine defect',
        )
        require(
            native(3**n - 1, source) == native(3 ** (n - d) - 1, head),
            'retained suffix paths meet on the complete native guard',
        )
        require(
            row['N_residue'] == n % (1 << row['period_bits'])
            and row['period_bits'] == max(1, len(source) - 2),
            'exponent guard follows from the exact power-of-two order',
        )
    rows = charges.run()
    require(
        len(rows) == 13 and sum(bool(r['smaller_with_charge']) for r in rows) == 12,
        'finite charge diagnostic through exponent 3000',
    )
    seed = next(r for r in rows if r['N'] == 527)
    require(
        (seed['time'], seed['odd'], seed['charge'], seed['smaller_with_charge'])
        == (3880, 1921, 1016, []),
        'complete smaller-Mersenne fixed-suffix obstruction',
    )
    require(
        all(charges.stats(k)[0] != 3880 for k in range(1, 527)),
        'no equal first-arrival time below exponent 527',
    )
    future = future_heads.run()
    require(
        future['first_excluded_exponent'] == 2448,
        'exact finite ceiling for a larger matching exponent',
    )
    require(
        [r['N'] for r in future['matching_exponents']]
        == [527, 528, 541, 542, 543, 544, 551, 552, 559, 560],
        'complete matching charge list below its proved ceiling',
    )
    searches = incoming_search.run()
    require(
        [r['visited'] for r in searches] == [9451, 12562, 7713, 30184, 14131]
        and all(not r['found'] for r in searches),
        'bounded inverse diagnostic only; no unrestricted absence conclusion',
    )
    lifted = lift_macro.run()
    require(
        lifted['literal_meeting']['value'] == 8, 'literal unequal-clock seed is eight'
    )
    closed = closing_macro.run()
    require(
        closed['alpha'] == '492697098003466215', 'stabilized odd lifting coefficient'
    )
    require(
        len(closed['lift_guards']) == len(closed['epsilon_one']['lift_guards']) == 5,
        'both parity families have complete modular calibrations',
    )
    centered = json.loads(
        (Path(__file__).parent / 'assets/center_witnesses.json').read_text()
    )
    checked = center_checks.run()
    for key in (
        'clauses',
        'short_return',
        'phase_witness',
        'j_growth_witness',
        'census',
    ):
        require(checked[key] == centered[key], f'exact centered-return witness: {key}')
    require(
        center_async.run() == centered['asymmetric_trace'],
        'eight guarded source decreases and finite head normalization',
    )
    for epsilon in (0, 1):
        require(
            center_tree.classify(8, 16, epsilon) == centered['cylinder_trees'][epsilon],
            'complete native cylinder census agrees with retained arithmetic',
        )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
