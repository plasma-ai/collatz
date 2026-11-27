"""Recompute balanced arithmetic, literal source folds and twelve finite cells.

All arithmetic is exact. The default runs all declared checks, including the
complete eight-phase canonical label cell. No uniform ordinary selector is
asserted. Inputs are exact words and witnesses, never cached success output.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import arithmetic, construct, lift_checks
from util.common import CHECK, need

from tools import evidence_parser

ASSETS = Path(__file__).parent / 'assets'


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--only', choices=('arithmetic', 'construct', 'lifts'))
    args = parser.parse_args()
    if args.only in (None, 'arithmetic'):
        expected = json.loads((ASSETS / 'arithmetic.json').read_text())
        actual = json.loads(json.dumps(arithmetic.run()))
        need(actual == expected, 'complete arithmetic witnesses and declared coverage')
        print(
            'Arithmetic: 102200 balanced cases; source quotients, folds and beta moves.'
        )
    if args.only in (None, 'construct'):
        records = json.loads((ASSETS / 'constructions.json').read_text())
        need(len(records) == 12, 'twelve declared source and mode cells')
        for record in records:
            expected = dict(record)
            all_results = expected.pop('all_results')
            actual = construct.run(
                record['name'],
                record['folded'],
                all_results,
                record['rank_labels'],
            )
            need(
                json.loads(json.dumps(actual)) == expected,
                f'exact construction cell {record["name"]}, '
                f'folded={record["folded"]}, rank_labels={record["rank_labels"]}',
            )
            print(record['name'], actual['statistics'])
    if args.only in (None, 'lifts'):
        lift_checks.run()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
