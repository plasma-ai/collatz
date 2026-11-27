"""Check all-label CRT floors and the certified rational log interval.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence/main.py

Exact integers and fractions; no external inputs. Checks all 64 finite labels,
the unbounded-label tail comparison, rigorous logarithm bounds and complete
Farey minimal denominator. A few seconds, under 0.1 GiB; --quick is full scope.
The proof supplies the product reduction. No ordinary cycle is exhibited.
"""
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from support import CHECKER  # noqa: E402
from floors import run  # noqa: E402


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    report = run()
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
