"""Exact four-state length recurrence and the odd-slack offset for actual comparison rows."""

from tools import Checker, evidence_parser
from util import length_states, sparse_replay

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        length_states.run(require)
        sparse_replay.run(require)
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
