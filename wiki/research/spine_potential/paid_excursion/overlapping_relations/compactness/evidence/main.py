"""Exact source-normalized and Hilbert-energy evidence.

From the repository root: uv run --no-sync python <this path>, also under -O.
Integer/Fraction and python-flint arithmetic; full and quick modes have the
same finite coverage. Reconstructs every retained source, endpoint, correction,
energy and overlap charge. Expected runtime: a few minutes, single-threaded.
The analytic proofs and the open asymptotic supplier are not decided by this run.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import boundary_tests
import carry_charge_tests
import carry_constant_controls
import carry_width_repair
import coherent_rational
import energy_tests
import first_tests
import width_ledger

sys.set_int_max_str_digits(0)


def exact_equal(actual, expected, path='input'):
    # Floating values are exploratory displays, never proof obligations.
    if isinstance(expected, float):
        return
    if isinstance(expected, dict):
        if set(actual) != set(expected):
            raise RuntimeError(f'{path}: different coverage keys')
        for key, value in expected.items():
            exact_equal(actual[key], value, f'{path}.{key}')
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            raise RuntimeError(f'{path}: different coverage length')
        for i, (a, b) in enumerate(zip(actual, expected)):
            exact_equal(a, b, f'{path}[{i}]')
    elif actual != expected:
        raise RuntimeError(f'{path}: exact witness mismatch')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    results = {}
    for name, run in (
        ('first_tests', first_tests.main),
        ('coherent_rational', coherent_rational.main),
        ('energy_tests', energy_tests.main),
        ('width_ledger', width_ledger.main),
        ('boundary_tests', boundary_tests.main),
        ('carry_constant_controls', carry_constant_controls.main),
        ('carry_width_repair', carry_width_repair.main),
        (
            'carry_charge_tests',
            lambda: carry_charge_tests.main(
                results['energy_tests'], results['width_ledger']
            ),
        ),
    ):
        try:
            actual = run()
            if name == 'carry_constant_controls':
                domain = [
                    (27, 6, 6),
                    (27, 7, 7),
                    (31, 6, 6),
                    (63728127, 40, 48),
                    (63728127, 46, 46),
                ]
                expected = {
                    'cases': [
                        json.loads(
                            (HERE / 'assets' / f'carry_{m}_{h}_{k}.json').read_text()
                        )
                        for m, h, k in domain
                    ]
                }
            else:
                expected = json.loads((HERE / 'assets' / f'{name}.json').read_text())
            exact_equal(actual, expected, name)
            results[name] = actual
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    try:
        cases = results['carry_constant_controls']['cases']
        unit = next(c for c in cases if c['m'] == 31)
        same = next(c for c in cases if (c['m'], c['H'], c['K']) == (63728127, 46, 46))
        repair = results['carry_width_repair']
        checker.check(
            'live unit-bound counterexample',
            unit['all_paid_states_live']
            and unit['largest_ratio']['old_h'] == 5
            and 43 < F(unit['largest_ratio']['ratio']) < 44,
        )
        checker.check(
            'live zero-current-carry counterexample',
            same['all_paid_states_live']
            and any(r['old_h'] == 41 and r['zero_same_block'] for r in same['records']),
        )
        checker.check(
            'complete widening repairs the unit failure',
            repair['all_paid_states_live']
            and repair['paid_terminal_step'] == 52
            and F(repair['positive_net']) == 0
            and F(repair['gross_ratio']) < F(1, 50)
            and F(repair['width_release']) > 111 * F(repair['new_row_charge']),
        )
        bessel = next(c for c in results['energy_tests']['cases'] if c['m'] == 27)
        checker.check(
            'Bessel does not bound the paid energy by its numerator budget',
            F(bessel['final_squared_cost']) > 38 * F(bessel['initial_squared_cost']),
        )
        checker.check(
            'coherent rational cost is not monotone',
            [
                r['old_h'] + 1
                for r in results['coherent_rational']['records']
                if r['cost_increased']
            ]
            == [16, 18, 22, 25],
        )
        checker.check(
            'coherent Hilbert energy is not monotone',
            [
                r['old_h'] + 1
                for r in results['width_ledger']['records']
                if r['energy_increased']
            ]
            == [17, 19, 20, 21, 22, 23, 24, 25],
        )
    except Exception as exc:
        checker.check('counterexample coverage', False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
