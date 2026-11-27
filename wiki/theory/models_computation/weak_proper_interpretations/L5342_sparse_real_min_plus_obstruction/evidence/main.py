"""Finite support monoids, terminal alignment, actual integer pairs, and exact swap identities."""

from tools import Checker, evidence_parser
from util import support
from util import alignment
from util import integer_pairs

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        support.run(require)
        alignment.run(require)
        integer_pairs.run(require)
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
