"""Exact evidence for L12439; full run, no cached success input.

Run from the repository root with uv run --no-sync python -O on this file.
The evidence index states scope, inputs and expected runtime.
"""
import sys
from pathlib import Path

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[6]
HOME = ROOT / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/numerical_completion'
sys.path.insert(0, str(HOME))
from util import checks

evidence_parser(__doc__, quick=False).parse_args()
checker = Checker()
try:
    checks.separation(checker)
except Exception as error:
    checker.check('exact evidence completed', False, str(error))
sys.exit(checker.finish())
