"""Exact evidence for charged completion and common moving exit squares.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/evidence/main.py

Domain: seven finite ordinary-source histories, including the signed cycle
and the quinary shifted lattice; the constants in each helper specify every
seed, length and coefficient budget. Checks cover 692 exits, 685 consecutive
pairs, 678 common triples, 671 formal zeros and late valuation thresholds,
14 sparse banks, 10 globally pd banks and 126 priced dyadic lifts. Separate
finite controls enumerate coefficient cancellation and binary block words.
All arithmetic obligations use integers or Fractions; Decimal approximations
of dimension roots are illustrative and have separate exact brackets.

Every obligation remains active under python -O. Expected runtime is below
one minute, one thread, under 4 GiB. No network or Lean is used. These are
finite formula and counterexample checks; the infinite statements require
the mathematical proofs, and no tested orbit supplies DIV+H2.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import block_controls  # noqa: E402
import cancellation  # noqa: E402
import common_squares  # noqa: E402
import completion  # noqa: E402

CHECK = Checker()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    results = {}
    for module in (completion, common_squares, cancellation, block_controls):
        try:
            results[module.__name__] = module.run()
        except Exception as exc:
            CHECK.check(module.__name__ + ' exact obligations', False, repr(exc))
            return CHECK.finish()
        CHECK.check(module.__name__ + ' exact obligations', True)
    CHECK.check(
        'completion coverage',
        results['completion']['counts']
        == {
            'exits': 692,
            'noncoprime_source_exits': 60,
            'products': 685,
            'transport': 685,
            'moving_kernel_rows': 692,
        },
    )
    witness = results['completion']['cost_witness']
    CHECK.check(
        'small CRT representative is not the height optimizer',
        witness['z'] == 704
        and witness['T'] == 24
        and witness['m_small'] == -61928567
        and witness['m_opt'] == -2590964320
        and abs(witness['m_opt']) > witness['q_squared']
        and Fraction(witness['Q_opt']) > Fraction(witness['Q_small']),
    )
    dictionary = results['completion']['prefix_module_witness']
    CHECK.check(
        'charged dictionary counterexample, including all scalars',
        dictionary['early_cost'] == 3139865196390759507
        and dictionary['all_scalar_early_cost'] == 1046621732130253169
        and dictionary['late_cost'] == 1
        and dictionary['least_early_scalar'] == 1,
    )
    CHECK.check(
        'common-square coverage',
        results['common_squares']['counts']
        == {
            'exits': 692,
            'pairs': 685,
            'triples': 678,
            'formal_quadruples': 671,
            'pure_coordinate_completions': 14,
            'nontrivial_transport': 678,
            'late_valuation_gates': 671,
            'priced_dyadic_lifts': 126,
            'sparse_residual_banks': 14,
            'genuine_pd_residual_banks': 10,
            'positive_cycle_controls': 24,
            'pd_local_inequalities': 471,
        },
    )
    bank = next(
        row
        for row in results['common_squares']['residual_examples']
        if row['z'] == 704 and row['times'] == [20, 24, 27]
    )
    CHECK.check(
        'retained threshold and common coefficients',
        bank['normalized_residual'] == 2
        and bank['determinant'] == 1461024
        and bank['valuation_gate']['gap'] == 5
        and bank['B'] == -3324325347,
    )
    lift = bank['dyadic_lifts'][0]
    CHECK.check(
        'retained nonzero priced lift',
        lift['parameter'] == 5
        and lift['weights'] == [-185991484608, 663376177, -45360425]
        and lift['original_prefix']['primitive'] == [17902963080361053, 64]
        and lift['original_prefix']['precision'] == 21
        and lift['original_prefix']['exhibited_cost'] == 141065506816295731624192,
    )
    # Full odd clearing can lower Q even when the pure row minimizes height.
    z = 77032
    history = completion.history(z, length=8)
    row = tuple(272 * history[3][j] + 363 * history[7][j] for j in (1, 2))
    raw = common_squares.q_info(row, z)
    value = row[0] * z + row[1]
    power = 2 ** completion.v2(value)
    leading = completion.best_progression(z, power, 0, 1)
    pure = common_squares.q_info((leading, power - z * leading), z)
    CHECK.check(
        'odd clearing is not ratio monotone',
        raw['primitive'] == [10073, 2904]
        and raw['Q'] == '4194304/12977'
        and pure['primitive'] == [27, 17288]
        and pure['Q'] == '2097152/17315'
        and Fraction(pure['Q']) < Fraction(raw['Q']),
    )
    # Check the general non-coprime completion modulus on small actual exits.
    congruences = 0
    for z in range(2, 65):
        history = completion.history(z, length=20)
        for t in range(1, 20):
            y, a, e = history[t]
            if not y % 2 or history[t - 1][0] % 2:
                continue
            b = e - 2**t
            q = (y - 1) // 2 ** completion.v2(y - 1)
            n = a * z + b
            leading_raw = a * a * z + 2 * a * b
            for modulus in (1, a, q, q * q, 6 ** completion.v2(z) * q):
                h = gcd(modulus, q * q)
                if leading_raw % h:
                    continue
                reduced_modulus = modulus // h
                solution = (
                    (leading_raw // h)
                    * pow(modulus // h, -1, q * q // h)
                    % (q * q // h)
                )
                leading_base = (leading_raw - modulus * solution) // (q * q)
                for shift in (-1, 0, 1):
                    m = solution + shift * (q * q // h)
                    A = (leading_raw - modulus * m) // (q * q)
                    B = (b * b + modulus * m * z) // (q * q)
                    completion.require(
                        (leading_raw - modulus * m) % (q * q) == 0
                        and (b * b + modulus * m * z) % (q * q) == 0
                        and A * z + B == (n // q) ** 2
                        and A == leading_base - shift * reduced_modulus,
                        'general completion progression',
                    )
                    congruences += 1
    results['nonmonotone_completion'] = {'raw': raw, 'pure': pure}
    results['general_modulus_cases'] = congruences
    CHECK.check('general non-coprime completion moduli', congruences > 0)
    CHECK.check(
        'finite cancellation census coverage',
        len(results['cancellation']) == 18
        and sum(row['positive_excess_pairs_checked'] for row in results['cancellation'])
        == 396518,
    )
    for name, data in results.items():
        (output / (name + '.json')).write_text(json.dumps(data, indent=2) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    sys.exit(main())
