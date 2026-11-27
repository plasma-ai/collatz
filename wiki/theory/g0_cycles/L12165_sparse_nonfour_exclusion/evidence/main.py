"""Check the signed sparse-order cut and the repeated-macro conductor repair.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L12165_sparse_nonfour_exclusion/evidence/main.py

This also checks L12166's commutator and dense-family constants. Exact integer
and rational arithmetic, no external data, a few seconds, under 0.1 GiB.
--quick has the same scope. Matveev (2000), Corollary 2.3, p.1219, is an
explicit published proof premise; this driver checks the specialization's
constants, not the published theorem. Finite examples test the algebra;
the proofs give the unbounded-length reductions.
"""
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from support import CHECKER  # noqa: E402
from source_orders import constants, dense_repair, small_controls  # noqa: E402


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    report = dict(constants=constants(), controls=small_controls(), dense=dense_repair())
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
