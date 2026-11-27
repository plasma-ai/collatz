"""Exact finite identities and controls; no numerical asymptotic inference.

The full domain is documented in the adjacent evidence index. There is no
reduced mode: both this entry point and python -O run the complete checks.
"""

from tools import evidence_parser
from util.harness import CHECKER
from util.checks import run, moving_first_group_flexibility


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    run()
    moving_first_group_flexibility()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
