"""Replay the shared exact SAT checks, including L923's binary-window identities."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

target = Path(__file__).resolve().parents[5] / (
    'wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/'
    'global_carry_interface/residue_rank_sat/evidence/main.py'
)
sys.path.insert(0, str(target.parent))
runpy.run_path(str(target), run_name='__main__')
