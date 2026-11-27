"""Exact detector identities, parity-closure failures and 51 infinite-infimum witnesses with certified tails."""

from tools import Checker, evidence_parser
from util import detector_closures, dyadic_witnesses

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        detector_closures.run(require)
        dyadic_witnesses.run(require)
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
