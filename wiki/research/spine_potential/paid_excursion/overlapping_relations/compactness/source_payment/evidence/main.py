"""Exact full-source minors, tail controls and native root counterexample.

From the repository root: uv run --no-sync python -O <this path>.
Uses integers, Fraction and the retained python-flint energy helper. Full and
quick modes have identical finite coverage, listed in the evidence index.
Expected runtime: a few minutes on one core. No network or scratch inputs.
Checks are finite; neither analytic proofs nor the open native upper supplier
are certified by this entry point.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import biadic
import negative_root_control
import root_height
import root_sign_search
import source_mass
import source_profile
import tail_and_border
import widening_tests
import discrepancy_tests

sys.set_int_max_str_digits(0)


def exact_equal(actual, expected, path):
    # Decimals are display-only; every claimed inequality is checked rationally.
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
    for module in (
        biadic,
        tail_and_border,
        source_mass,
        source_profile,
        root_height,
        root_sign_search,
        negative_root_control,
    ):
        name = module.__name__
        try:
            actual = module.main()
            expected = json.loads((HERE / 'assets' / f'{name}.json').read_text())
            exact_equal(actual, expected, name)
            results[name] = actual
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    try:
        tail = results['tail_and_border']
        checker.check(
            'both carry budgets still fail unit payment at the paid native bank',
            18 < F(tail['schur'][0]['combined_ratio']) < 19
            and F(tail['schur'][1]['positive_charge']) == 0,
        )
        checker.check(
            'formal bounded shadow explicitly fails ordinary admission',
            tail['shadow']['first_admission_failure'] == 2
            and tail['shadow']['source_constant'] == '113/4',
        )
        native = results['root_sign_search']['negative_root']['counterexample']
        checker.check(
            'positive fitted root on a fully admitted live record',
            native['m'] == 41727
            and native['actual_source'] == -47144192
            and F(native['root']) == F(663325, 289251),
        )
        profiles = results['source_profile']
        old, wide = profiles[-2], profiles[-1]
        checker.check(
            'complete widening repairs the vertex sign',
            F(old['least_reserve_source']) > 0
            and F(wide['least_reserve_source']) < 0
            and old['complete_terminal_step'] == 16
            and wide['complete_terminal_step'] == 20,
        )
        checker.check(
            'widening retains the old positive subset and all three negative subsets',
            results['root_height'][-1]['positive'] == 1
            and results['root_height'][-1]['negative'] == 3,
        )
    except Exception as exc:
        checker.check('scope and counterexample coverage', False, str(exc))
    try:
        results['widening_tests'] = widening_tests.run()
        checker.check(
            'complete widening, rational tangent and native width controls', True
        )
    except Exception as exc:
        checker.check(
            'complete widening, rational tangent and native width controls',
            False,
            f'{type(exc).__name__}: {exc}',
        )
    for name, run in (
        (
            'complete discrepancy, Hankel and rational controls',
            discrepancy_tests.small_tests,
        ),
        (
            'optimal shift obstruction and complete native defect payment',
            discrepancy_tests.defect_tests,
        ),
        (
            'source-plane relations, root controls and integer lift cylinders',
            discrepancy_tests.source_plane_tests,
        ),
    ):
        try:
            results[name] = run()
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
