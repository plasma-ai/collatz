"""Exact finite boundary, recurrence and normal-index certificate checks.

Run from the repository root:
uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/main.py
Uses Python integers, Fraction and python-flint. Normally under two minutes,
within 4 GiB. Retained pairs, four binary tapes and the primitive-height
counterexample are read relative to this file. Shared width helpers are
read from the adjacent width-repair evidence. All checks run by default.
The finite diagnostics do not establish a uniform supplier or convergence;
LLL vectors certify only the stated membership, rank and upper bounds.
"""
import contextlib
import io
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import relation_checks
import normal_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    jobs = {
        'boundary': relation_checks.boundary,
        'gcd_propagation': relation_checks.extended_tt,
        'first_discrepancy': relation_checks.first_defect,
        'native_controls': relation_checks.native_controls,
        'polynomial_restriction': relation_checks.polynomial_test,
        'finite_height_intervals': relation_checks.floor_test,
        'same_tape_selectors': lambda: relation_checks.dichotomy(True),
        'normal_indices': normal_checks.run,
    }
    results = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for name, job in jobs.items():
            results[name] = job()
            (output / (name + '.json')).write_text(json.dumps(results[name], indent=2) + '\n')
    checker.check('eight exact boundaries, including unequal degrees', len(results['boundary']) == 8)
    checker.check('fifteen retained gcd pairs at their actual degrees', len(results['gcd_propagation']) == 15)
    checker.check('fifteen first-discrepancy determinant identities', len(results['first_discrepancy']) == 15)
    checker.check('four native cycles with literal guards', len(results['native_controls']) == 4)
    checker.check('sharp rational evaluations and constant-reduction examples',
                  len(results['polynomial_restriction']['sharp_evaluation']) == 6
                  and results['polynomial_restriction']['constant_binary_survivors'] == 8)
    checker.check('four exact finite-height interval endpoint pairs', len(results['finite_height_intervals']) == 4)
    checker.check('36 same-tape selector tests with exact kernel membership', len(results['same_tape_selectors']) == 36)
    rows = results['normal_indices']
    checker.check('1040 literal GE_bin blocks on the four retained finite originals',
                  sum(row['finite_horizon'] for row in rows if row['name'].startswith('binary_')) == 1040)
    checker.check('336 normal-index tests on seven fixed source families',
                  len(rows) == 7 and sum(len(row['records']) for row in rows) == 336)
    checker.check('296 exact nonsingular certificates',
                  sum(sum(record['normal'] for record in row['records']) for row in rows) == 296)
    witness = next(row for row in rows if row['name'] == 'binary_random')['four_power_bound_refutation']
    checker.check('retained primitive binary height exceeds 4^128',
                  witness['r'] == 128 and witness['minor_gcd'] == 1 and witness['norm'] > 4**128)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
