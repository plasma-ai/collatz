"""Exact formal-rank interface checks; the cofinal conclusion rests on the proof."""

from tools import Checker, evidence_parser
from util import kernel, ranks


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    kernel.CHECKER = ranks.CHECKER = checker
    ranks.run_checks()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
