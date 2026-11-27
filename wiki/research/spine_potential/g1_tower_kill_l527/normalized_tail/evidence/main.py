"""Full exact checks for convex tails, cofactor content, and squarefree selection.

Run from the repository root. Both ordinary and optimized Python execute the
same finite domain. See the adjacent evidence index for ranges and limitations.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    cofactor,
    mixed,
    projection,
    restart,
    squarefree,
    tails,
    weighted_checks,
)
from util.harness import CHECKER

from tools import evidence_parser


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--output', type=Path, help='Optional disposable JSON table path'
    )
    args = parser.parse_args()
    results = {}
    for name, module in [
        ('tails', tails),
        ('restart', restart),
        ('projection', projection),
        ('weighted', weighted_checks),
        ('cofactor', cofactor),
        ('mixed', mixed),
        ('squarefree', squarefree),
    ]:
        results[name] = module.run()
        print(f'{name}: {len(results[name])} exact cases', flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(results, indent=2) + '\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
