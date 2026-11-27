"""Replay full-conductor block transfers and balanced prefix certificates.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py

The default run checks every declared finite domain with integer arithmetic.
It retains native sign/multiplier controls, unbalanced counterexamples, the
1698 balanced certificates and exact exclusion bases. The infinite arguments,
external logarithmic bound and ordinary source floors remain written premises.
Only disposable output/ is written. Expected runtime is about a minute.
"""
from pathlib import Path
import json
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import complexity_tests
import euclidean_eliminants
import moments
import rotation_tests
import theta
import twoblock
import twisted_source
import verify_balanced_certificate
import x1_lists
from rotation_tests import need


def interval_checks():
    result = rotation_tests.run()
    need(result['three_interval']['tested'] == 5432, 'complete interval domain')
    need(result['three_interval']['resultant_tests'] == 2716, 'complete complementary domain')
    row = result['three_interval']['naive_pair_product_counterexample']
    need((row['m'], row['s'], row['p'], row['cut'], row['gcd']) == (3, 3, 7, 2, 5),
         'literal pair-product witness')
    return result


def twisted_checks():
    return [twisted_source.check(s, p) for s, p in ((1, 1), (2, 3), (3, 5), (35, 197))]


def failed_unbalanced_estimate():
    result = []
    for s, p, bits, quotient in ((3, 5, 215, 43059), (8, 13, 514, 843)):
        row = euclidean_eliminants.run(s, p)
        need(not row['bound_pass'] and row['numerator_bits'] == bits
             and row['numerator_over_H_floor'] == quotient, 'unbalanced counterexample')
        repaired = euclidean_eliminants.run(s, p, balanced=True)
        need(repaired['bound_pass'], 'balanced repair of the same source')
        result.append({'unbalanced': row, 'balanced': repaired})
    return result


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    checker = Checker()
    jobs = [
        ('arbitrary and Christoffel block transfer', twoblock.run),
        ('theta, mechanical words and literal controls', theta.run),
        ('height-moment admission identity', moments.run),
        ('paired lists and shuffled controls', x1_lists.run),
        ('sharp complexity and native controls', complexity_tests.main),
        ('interval elimination and literal counterexample', interval_checks),
        ('weighted paired-half source coupling', twisted_checks),
        ('failed unbalanced bound and its repair', failed_unbalanced_estimate),
        ('balanced clocks, nonvanishing and size certificates', verify_balanced_certificate.main),
    ]
    for name, job in jobs:
        started = time.monotonic()
        try:
            result = job()
        except Exception as error:
            checker.check(name, False, str(error))
            return checker.finish()
        checker.check(name, True)
        (out / (job.__module__ + '_' + job.__name__ + '.json')).write_text(
            json.dumps(result, indent=2) + '\n')
        print(f'{name}: {time.monotonic() - started:.1f}s', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
