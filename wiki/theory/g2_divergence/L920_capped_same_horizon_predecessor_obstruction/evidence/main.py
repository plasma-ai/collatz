"""Run the shared SAT evidence; stdlib plus tools, a few seconds.

From the repository root run uv run --no-sync python and this file's path.
Default and --quick have identical coverage, documented in the shared
evidence index. The exact dual identity is a certificate; the finite
orbit grids are controls, not all-depth termination evidence.
"""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

if __name__ == '__main__':
    evidence = (
        Path(__file__).resolve().parents[5]
        / 'wiki/research/g2_divergence/carry_four_gap_reduction_l566'
        / 'routes/global_carry_interface/residue_rank_sat/evidence'
    )
    sys.path.insert(0, str(evidence))
    runpy.run_path(str(evidence / 'main.py'), run_name='__main__')
