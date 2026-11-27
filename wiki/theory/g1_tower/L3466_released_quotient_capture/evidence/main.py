"""Verify released coefficient bounds and the associated finite source repairs.

All retained norms and inequalities are rational. The LP discovery search is
not required: its five retained primal/dual families are checked directly.
"""

import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import audit
import critical
import l1_certificates
import mechanisms
import shadows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    for module in [audit, critical, mechanisms, shadows]:
        module.CHECKER = checker
    audit.qm.CHECKER = checker
    audit.ex.CHECKER = checker
    mechanisms.released()
    mechanisms.content_control()
    mechanisms.controls()
    mechanisms.moved_threshold()
    audit.threshold()
    # Check the raw/reset identity directly without a census of quotient cuts.
    for start in [1, 7, 27, 703, 2**20 - 1]:
        raw, _, _ = audit.odd_source(start, 160)
        reset, depths, _ = audit.reset_source(start, 120)
        d = depths[0]
        for j in range(120):
            left = raw[j] - (raw[j - 1] if j else 0)
            right = int(j == 0) + (reset[j - d] if j >= d else 0)
            audit.ck(left == right, 'raw/reset coefficient conversion')
    l1_certificates.main()
    shadows.main()
    critical.main()
    moved = audit.retained()[:4]
    original = audit.original()
    audit.ck(
        [row['e'] for row in moved] == [102, 122, 134, 169],
        'moved full-image common precisions',
    )
    audit.ck(
        [row['e'] for row in original] == [154, 183, 195, 246],
        'original full-image common precisions, distinct from selected row precision',
    )
    audit.ck(
        all(row['idx'] == 1 and not row['captured'] for row in moved + original),
        'retained full-image index and first-row guard',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
