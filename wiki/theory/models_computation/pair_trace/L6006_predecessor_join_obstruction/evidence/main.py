"""Exact finite prefixes and complete cycle tails for L6006.

Run from the repository root with uv run --no-sync python <this file>.
Both modes check starts 1..27 through time 100, complete forward value
sets below 27,31,47,251, and the two control maps below start 5.
Standard library and tools harness only; runtime below a second normally.
Guard exhaustion fails. No divergent-orbit test or cached success is used.
"""
import sys
from tools import Checker, evidence_parser
from util.joins import run_checks


def main():
    evidence_parser('Verify L6006; both modes retain full coverage.').parse_args()
    check=Checker()
    result=run_checks()
    check.check('27 has no rigid join: finite prefix and period-two tails',
                result['rigid_27']['same_time_same_count_join'] == 'none at any horizon')
    check.check('first flexible join is exactly at descent, with controls',
                result['join_cases'][0]['first_asynchronous_join'] == (59,23,37,15,1,1)
                and all(row['first_asynchronous_join'] is None for row in result['join_cases'][4:]))
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
