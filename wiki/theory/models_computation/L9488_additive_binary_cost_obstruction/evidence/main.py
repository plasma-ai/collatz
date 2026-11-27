"""Calibrate the literal families and counting bounds in L9488.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L9488_additive_binary_cost_obstruction/evidence/main.py

Requires the project tools package and standard Python arithmetic.
All checks use exact integers or Fractions. Runtime is a few seconds;
--quick has the same coverage. These finite tests do not establish the
asymptotic argument or confer independent verification. No output is written.
"""

from tools import Checker, evidence_parser

from util.probe import run_checks


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    result = run_checks()
    checker.check('384 literal blocks in 96 prefix families, all outside W',
                  result['literal_cases'] == 96 and result['literal_pairs'] == 384)
    checker.check('405 exact arithmetic-progression window bounds',
                  result['one_window_cases'] == 405)
    checker.check('balanced periods for all denominators 3^d, 1<=d<=9',
                  len(result['periodic_rates']) == 9)
    checker.check('permutation-reader rate is 5/6 at every tested denominator and state',
                  all(row['minimum'] == row['maximum'] == row['mean'] == '5/6'
                      for row in result['periodic_rates']))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
