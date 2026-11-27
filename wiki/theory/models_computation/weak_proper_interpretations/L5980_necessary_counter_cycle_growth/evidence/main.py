"""Exact finite one-digit games, positive cycle potentials, all-ones integer segments and bounded-cycle controls."""

from tools import Checker, evidence_parser
from util import one_digit_games

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        one_digit_games.run(require)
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
