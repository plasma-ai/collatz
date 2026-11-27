"""Exact arithmetic for the proper infinite family with zero infimum slope."""

from tools import Checker, evidence_parser
from util import rate_boundary

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        rate_boundary.run(require)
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
