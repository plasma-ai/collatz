"""Exact finite-difference isolators for ternary detector kernel functions in dimensions 2,4,8 and 12."""

from tools import Checker, evidence_parser
from util import kernel_isolators

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        kernel_isolators.run(require)
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
        RuntimeError,
    ) as err:
        CHECKER.check('well-formed exact inputs', False, str(err))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
