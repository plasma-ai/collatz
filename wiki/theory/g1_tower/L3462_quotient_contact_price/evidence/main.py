"""Check all fifteen exact quotient contact updates and their full-direction price."""

import importlib.util
from pathlib import Path

from tools import Checker, evidence_parser

AREA = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    'quotient_price',
    AREA / 'L3461_projective_source_quotient/evidence/util/quotient.py',
)
q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    q.CHECKER = q.ex.CHECKER = checker
    rows = q.contact_updates()
    checker.check(
        'all declared transitions checked',
        [(r['L'], r['next_L']) for r in rows] == [(i, i + 1) for i in range(145, 160)],
    )
    for row in rows:
        checker.check(
            'one source dimension removed at each transition',
            row['source_rank_after'] == row['source_rank_before'] - 1,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
