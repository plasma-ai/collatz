"""Reconstruct L3975 and L3976 finite certificates and controls.

Default: alternating orders 2,4,6,8,10; clean-window triples (4,5,16),
(8,17,64),(16,17,64); two/four forcing components at shifts 0,5,17,
levels 1..4 through index forty; retained signed cycles and seed-seven zero.
--quick keeps alternating orders 2,4 and the first two clean-window cases.
Exact rational arithmetic and ordinary-word valuations at two precisions.
Runtime: under a few minutes. Finite checks do not prove the infinite theorem.
No external inputs. All output is disposable; all guards survive -O.
"""

# ruff: noqa: E402
from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import certificates as cert


def main() -> int:
    """Rebuild the declared finite cases and report every failed guard."""
    args = evidence_parser(__doc__).parse_args()
    operators = [cert.operator_check(s, c) for s in (2, 4) for c in (0, 5, 17)]
    alternating = [
        cert.alternating(N) for N in ((2, 4) if args.quick else (2, 4, 6, 8, 10))
    ]
    cases = (
        ((4, 5, 16), (8, 17, 64))
        if args.quick
        else ((4, 5, 16), (8, 17, 64), (16, 17, 64))
    )
    windows = [cert.clean_window(*case) for case in cases]
    for row in alternating + windows:
        cert.require(row['exact_positive_gain'], 'positive fully primitive finite gain')
    cert.controls()
    stability = cert.stability_counterexample()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.json').write_text(
        json.dumps(
            {
                'operators': operators,
                'alternating': alternating,
                'clean_windows': windows,
                'stability_counterexample': stability,
            },
            indent=2,
        )
        + '\n'
    )
    return cert.checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
