"""Check finite native clocks, the height obstruction and adjacent roots.

Run from the repository root with uv run --no-sync python followed by this
file's repository-relative path. Default and --quick run the same full
finite suite. Expected runtime is under three minutes on one core and
memory below2 GiB. Dependencies are the repository Python environment,
python-flint, and the named public comparison and original-bank helpers.
All mathematical checks use exact integers or Fractions; logs are display
only. Failure remains nonzero under python -O. Finite samples do not prove
universal native exclusion; general claims rely on their written proofs.
"""
import sys

from tools import Checker, evidence_parser
from util import checks


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    for name, test in (
        ('same-source repeat delay, ceiling steps and failed balance', checks.repeat_paths),
        ('912 finite clocks, stopped banks and native cycle controls', checks.clocks_and_banks),
        ('exhaustive small-height exclusion and same-word repair', checks.height_obstruction),
        ('retained guarded rows and independent pairs', checks.retained_prices),
        ('447 adjacent rows and15 common-degree original-source checks', checks.adjacent_rows),
        ('fixed integer, fixed rational, root changes and structural controls', checks.root_controls),
    ):
        try:
            test()
        except Exception as error:
            checker.check(name, False, repr(error))
            return checker.finish()
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
