"""Exact tail matrices, weak-comparison failure families, and rational counter witnesses."""

from tools import Checker, evidence_parser
from util import tail_families
from util import tail_rows
from util import counter_replay

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        tail_families.run(require)
        tail_rows.run(require)
        counter_replay.run(require)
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
