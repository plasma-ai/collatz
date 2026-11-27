"""Exact sparse selector values, integral inverse segments, and terminal eligibility tests."""

from tools import Checker, evidence_parser
from util import prefix_selector
from util import terminal_selector

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        prefix_selector.run(require)
        terminal_selector.run(require)
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
        RuntimeError,
    ) as err:
        CHECKER.check("well-formed exact inputs", False, str(err))
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
