"""Run the exact original terminal-branch checks and map controls.

Shared repository-local evidence; exact integers, full stated finite panel.
The written proof supplies the infinite conclusion. No quick mode is used.
"""
from pathlib import Path
import subprocess
import sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
ENTRY=ROOT/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport/main.py'
if __name__ == '__main__':
    flags=['-O'] if sys.flags.optimize else []
    raise SystemExit(subprocess.call([sys.executable,*flags,str(ENTRY),'--only','terminal_branches']))
