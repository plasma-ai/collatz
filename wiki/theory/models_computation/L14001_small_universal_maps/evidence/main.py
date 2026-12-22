"""Check the twelve scalar tables in L14001.

Run uv run --no-sync python wiki/theory/models_computation/L14001_small_universal_maps/evidence/main.py.
Full and --quick use the same integer and rational checks, including
the power entries. Only the standard library and repository tools are used.
Across 241 rows, check the compact program and the arithmetic on
residue classes and test small scalar paths including halt cycles.
Large powers are evaluated modulo primes. The tape simulation and
infinite-run argument are proved in prose.
"""

from __future__ import annotations

from util.cycle import check_cycle
from util.eighteen import check_eighteen
from util.fifteen import check_fifteen
from util.reach_one import check_reach_one
from util.reset10 import check_reset10
from util.reset12 import check_reset12
from util.reset14 import check_reset14
from util.reset15 import check_reset15
from util.rows import check_rows
from util.shared_row import check_shared_row
from util.short_program import check_program
from util.short_scalar import check_scalar

from tools import Checker, evidence_parser


def main() -> int:
    """Run the program and scalar checks for all twelve tables."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_reset10(checker.check)
    check_reset12(checker.check)
    check_reset14(checker.check)
    check_fifteen(checker.check)
    check_reset15(checker.check)
    check_program(checker.check)
    check_scalar(checker.check)
    check_reach_one(checker.check)
    check_eighteen(checker.check)
    check_shared_row(checker.check)
    check_cycle(checker.check)
    check_rows(checker.check)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
