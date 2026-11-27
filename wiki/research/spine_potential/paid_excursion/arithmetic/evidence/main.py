"""Exact evidence for L9013-L9016 and the least-start supplier analysis.

From the repository root run:
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/evidence/main.py

Uses Python integers/Fractions, the standard library and tools.Checker.
Full and --quick perform identical checks, sequentially in less than 1 GiB;
expected runtime is seconds to a minute. No numerical optimizer is needed.
All failures remain active under -O. The complete cofactor trajectories are
finite certificates; the analytic bank and digit rigidity proofs, universal
price hypotheses, and conditional cycle implication are not proved by sampling.
"""

import importlib.util
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(
        f'paid_arithmetic_{name}', HERE / 'util' / f'{name}.py')
    if spec is None or spec.loader is None:
        raise RuntimeError(f'Cannot load {name}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    banks, binary, system, prices, cycles, least = [
        load(name) for name in ('banks', 'binary', 'binary_system',
                               'prices', 'cycles', 'least_starts')]
    report = {}
    report['least_start_chains'] = least.run()
    check.check('complete least-start identity on the four-letter alphabet through seven edges',
                report['least_start_chains'] == 21844)
    report['normal_form'] = banks.normal_form()
    report['banks'] = banks.infinite_banks()
    report['height'] = banks.height_and_atom_limits()
    report['future_controls'] = banks.future_and_base_controls()
    report['original_controls'] = banks.controls()
    check.check('literal two-branch admission on every t below 2^15',
                report['normal_form']['sources'] == 32767)
    check.check('exact infinite tails and renormalized sums on 2048 inputs',
                report['banks']['independent_infinite_sum_tests'] == 2048)
    check.check('original finite optima, selected-mass cuts and repeated-core controls',
                len(report['original_controls']['finite_optima']) == 11
                and len(report['original_controls']['geometric_bank_original_failures']) == 11)

    report['binary_graphs'] = binary.check_graphs()
    report['binary_certificates'] = binary.exact_lp_certificates(HERE / 'assets', system.system)
    report['digit_witnesses'] = binary.witnesses()
    check.check('complete carry graphs and exact rational ranks at widths one through six',
                len(report['binary_graphs']) == 6)
    check.check('rational primal and matching literal-prefix cycle certificates',
                [r['exact_optimum_a'] for r in report['binary_certificates']] == ['8', '7', '19/3'])
    check.check('complete marked binary, ternary and joint numeral collisions',
                report['digit_witnesses']['binary_collisions'] == 3
                and report['digit_witnesses']['ternary_collisions'] == 2
                and report['digit_witnesses']['joint_collisions'] == 2)

    expected = json.loads((HERE / 'assets' / 'cofactor_witnesses.json').read_text())
    report['cofactor_witnesses'] = prices.cofactor_witnesses()
    check.check('four unchanged original witnesses, complete words, endpoints and rational brackets',
                report['cofactor_witnesses'] == expected['witnesses'])
    report['old_price_controls'] = prices.old_original_controls()
    check.check('unchanged smooth-source endpoint with its full initial admission',
                report['old_price_controls']['retained_smooth_original'] == expected['smooth_original'])
    check.check('all eleven old optima and eight previous excursion controls retained',
                len(report['old_price_controls']['eleven_optima']) == 11
                and len(report['old_price_controls']['eight_prior_excursion_sources']) == 8)

    report['laps'] = cycles.cycle_family()
    report['unit_products'] = cycles.unit_product_checks()
    report['native_controls'] = cycles.controls()
    check.check('complete positive 3x+d finite lap family through word length ten',
                report['laps']['general_positive_3x_plus_d_laps'] == 1625)
    check.check('native unit-count bound and exact product comparisons',
                report['unit_products']['unit_interval_products'] == 15488)
    check.check('native minus and five controls retain their own coefficients',
                report['native_controls']['minus_coefficient'] == '9/8'
                and report['native_controls']['five_coefficient'] == '25/32')
    (out / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
