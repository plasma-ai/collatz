"""Exact finite evidence for original-priced run exits and native payments.

Run from the repository root with uv run --no-sync python <this path>.
Uses exact integers and fractions, retained finite witnesses in assets/, and
the sibling coupling evidence's first_centers.json. Expected runtime: about
a minute. Reconstructs the frozen original, six complete short-clock banks,
50,000 odd run exits, seven finite block lifts, an actual payment at clock 121,
three complete compact-pair searches, literal small-clock cross-checks and
positive control cycles. No randomness, paper, Lean or scratch input is used.
The all-depth algebraic statements have separate prose proofs. No finite
check proves universal entry, unblocking, payment, or block exclusion.
"""
import json
from pathlib import Path

from tools import evidence_parser

from util import run_charge, unblocking
from util.common import CHECKER, need

ASSETS = Path(__file__).resolve().parent / 'assets'


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    expected = json.loads((ASSETS / 'unblocking.json').read_text())
    need('frozen positive original and exact first unblocking',
         unblocking.balanced_unblock() == expected['unblocking'])
    need('first-center resonance, literal cross-checks and positive controls',
         unblocking.retained_first_centers_and_controls() == expected['validation'])

    banks = json.loads((ASSETS / 'full_bank.json').read_text())
    need('complete six-original input domain',
         [r['j'] for r in banks] == [0, 37, 68, 199, 314, 187])
    for row in banks:
        actual = unblocking.all_offsets(row['j'], row['original_record'])
        need(f"all-offset first payment for j={row['j']}", actual == row)
    print('Six complete formal banks and short-clock cross-checks passed.', flush=True)

    expected = json.loads((ASSETS / 'native_exits.json').read_text())
    need('50,000 exact native run exits and valuation correction',
         run_charge.run_credit() == expected['rank_credit'])
    periodic = run_charge.periodic_tests()
    need('seven fixed finite lifts and their full-bank first payments',
         periodic == expected['periodic'])
    need('all tested lifts retain original-rank nonpayment',
         all(r['source_rank_above_original_through_prefix'] for r in periodic))
    actual = run_charge.actual_continuation()
    need('actual clock-121 continuation, without relifting the source',
         actual == expected['actual'])
    need('actual rank remains above the unchanged original',
         actual['source_rank_above_original_through_prefix'])
    need('complete compact-pair searches on three actual originals',
         run_charge.two_sided_probe() == expected['two_sided'])
    need('native compact departure rules and sign/multiplier controls',
         run_charge.compact_rules() == expected['compact_rules'])
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
