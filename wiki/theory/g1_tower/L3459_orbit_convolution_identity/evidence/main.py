"""Check orbit convolutions, gap degeneracy, scalar divisors and fixed rays."""

import importlib.util
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    'orbit_diagnostics', HERE / 'util/diagnostics.py'
)
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    d.CHECKER = d.ex.CHECKER = checker
    for name, x, a, c in [
        ('five7', 7, 5, 1),
        ('three_deep', 2**30 - 1, 3, 1),
        ('three_cycle', 1, 3, 1),
        ('minus_cycle', 5, 3, -1),
        ('five_cycle', 13, 5, 1),
    ]:
        d.gap_tests(name, x, a, c)
    d.normalization_test()
    d.c1_counterexamples()
    d.sign_control()
    d.zero_gap_control()
    odd = d.binary_odd_control()
    checker.check(
        'same-prefix odd scalar quotients',
        [r['quotient'] for r in odd['rows']] == [1, 1, 1, 5, 1],
    )
    ray = d.retained_ray()
    checker.check(
        'retained-ray primitive precision',
        ray['exact_precision'] - d.ex.v2(ray['content']) == 171,
    )
    d.hankel_test()
    d.check_renewal_same_bank()
    d.emulated_exact_audit()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
