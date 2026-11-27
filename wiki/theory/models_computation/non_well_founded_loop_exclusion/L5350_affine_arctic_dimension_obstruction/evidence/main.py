"""Check L5350's exact finite distinct-state certificate.

From the repository root run this file with uv run --no-sync python.
Uses the repository Checker and Python integer arithmetic. Runtime is below
one second. Verifies every retained path and graph edge, exhausts the
three-coloring problem, and checks a four-coloring. No external solver,
sampling, or prior success output is used. The general max-plus reduction
is proved in the owning claim, not established by this finite program.
"""

from __future__ import annotations

import json
from pathlib import Path

from util.distinct_states import verify

from tools import Checker, evidence_parser


def main() -> int:
    """Run the complete retained certificate and report its verdict."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    data = json.loads(
        (Path(__file__).parent / 'assets' / 'distinct_states.json').read_text()
    )
    checker.check(
        'retained graph size', len(data['cells']) == 35 and len(data['edges']) == 78
    )
    try:
        result = verify(data)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        checker.check('exact graph certificate', False, str(error))
    else:
        checker.check('all literal path and factorization obligations', True)
        checker.check('no three-coloring; explicit four-coloring checked', True)
        print(f'Exhaustive three-color search: {result["three_color_nodes"]} nodes.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
