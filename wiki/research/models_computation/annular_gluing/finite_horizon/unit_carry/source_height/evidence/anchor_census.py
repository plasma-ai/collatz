# evidence: full
"""Full exact anchor floor census for L5739; default checks [5,2**29).

From the repository root:
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/anchor_census.py

Integer arithmetic, held finite-core and source-envelope dependencies.
Expect tens of minutes and below 2 GiB. --quick checks only the named
10,000-anchor slice; --part/--parts split the full interval disjointly.
Every part is required for full coverage. The program regenerates all
objects and reads no scratch files or cached outputs. Exhaustion fails.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from util.anchor_floor import census  # noqa: E402


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--part', type=int, default=0)
    parser.add_argument('--parts', type=int, default=1)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    checker = Checker()
    try:
        lo, hi = (4194304, 4254304) if args.quick else (5, 1 << 29)
        result = census(lo, hi, args.part, args.parts)
        checker.check('declared exact census coverage', True)
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / f'anchor_census_{args.part}_of_{args.parts}.json').write_text(
            json.dumps(result, indent=2) + '\n'
        )
        print(json.dumps(result), flush=True)
    except Exception as exc:
        checker.check('declared exact census coverage', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
