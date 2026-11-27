"""Exact suffix-lifting, complete zero-reset, constant-minimum and bounded-defect interface checks."""

from tools import Checker, evidence_parser
from util import suffix_expansion, constant_reset

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        suffix_expansion.run(require)
        constant_reset.run(require)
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
