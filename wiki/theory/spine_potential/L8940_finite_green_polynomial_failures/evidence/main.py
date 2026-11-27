"""Run the complete exact witnesses leg for this claim.

From repository root: uv run --no-sync python <this file>.
Dependencies and arithmetic scope are documented in the shared evidence owner.
No reduced coverage is used by this entry point.
"""

from pathlib import Path
import runpy
import sys

from tools import evidence_parser

evidence_parser(__doc__, quick=False).parse_args()
root = Path(__file__).resolve().parents[5]
target = root / "wiki/research/spine_potential/late_source_green/evidence/main.py"
sys.argv = [str(target), "--section", "witnesses"]
runpy.run_path(str(target), run_name="__main__")
