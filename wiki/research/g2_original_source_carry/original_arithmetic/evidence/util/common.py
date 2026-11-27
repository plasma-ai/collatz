"""Shared exact obligations; every failure survives Python optimization."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "wiki/research/g2_original_source_carry/original_atlas/evidence/util"))
from arithmetic import CHECKER, EvidenceFailure, require as need

FIXTURE = ROOT / "wiki/research/g2_original_source_carry/run_clearing/evidence/assets/original_bank.json"
