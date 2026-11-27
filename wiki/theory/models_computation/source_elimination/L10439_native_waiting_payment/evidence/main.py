"""Run the complete waiting group and its fresh-input dependencies."""
from pathlib import Path
import subprocess
import sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
ENTRY=ROOT/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py'
if __name__=='__main__':
    flags=['-O'] if sys.flags.optimize else []
    raise SystemExit(subprocess.call([sys.executable,*flags,str(ENTRY),'--only','waiting']))
