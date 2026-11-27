"""Exact finite evidence for source-kernel rank and factor removal.

The default covers all domains listed in the owning evidence page. It is
optimization-safe and makes no asymptotic escape or orbit claim.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools import Checker, evidence_parser
from util.checks import checks
from util.escape_rank import run_rank_tests
from util.escape_factors import run_factor_prefix_tests
from util.escape_controls import run_arithmetic_controls


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary = Checker()
    try:
        run_rank_tests()
        run_factor_prefix_tests()
        run_arithmetic_controls()
        summary.check('all exact rank, factor and prefix obligations', checks.passed)
    except (ArithmeticError, ValueError, StopIteration) as error:
        summary.check('exact evidence completed', False, str(error))
    print(checks.summary())
    return summary.finish()


if __name__ == '__main__':
    sys.exit(main())
