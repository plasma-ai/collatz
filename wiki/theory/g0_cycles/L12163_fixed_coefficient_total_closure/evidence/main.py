"""Recompute fixed-coefficient total closure and corrected shadow controls.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence/main.py

Exact integers and fractions; C++17 for the retained constant-four graph.
Inputs: local util/ and L11060's template. Replays the resonant-controls
owner because its complete anchor graph is a premise. Normally about a minute,
under 0.5 GiB. --quick has the same complete scope. Only ignored output/ or
--outdir receives products. No ordinary-source census or external review.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from support import CHECKER, need  # noqa: E402
import classification  # noqa: E402
import physical  # noqa: E402
import shadow_controls  # noqa: E402


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    precedent = HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls/main.py'
    result = subprocess.run([sys.executable, '-O', str(precedent), '--outdir',
                             str((args.outdir/'anchor_graph').resolve())],
                            text=True, capture_output=True, timeout=240)
    if result.returncode:
        print(result.stdout)
        print(result.stderr, file=sys.stderr)
    need(result.returncode == 0, 'Retained complete constant-four graph and controls')
    report = dict(classification=classification.run(), physical=physical.run(),
                  inverse_tree=shadow_controls.bounded_tree(),
                  negative_valuation=shadow_controls.negative_valuation(),
                  overflow=shadow_controls.high_valuation())
    (args.outdir/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
