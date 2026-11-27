"""Exact finite witnesses, 500 reset tapes, signed cycles and seed identities.

This does not establish an infinite H1 supplier. No private inputs or outputs.
"""

from tools import evidence_parser
from util.checks import CHECKER
from util.finite import run_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    run_checks()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
