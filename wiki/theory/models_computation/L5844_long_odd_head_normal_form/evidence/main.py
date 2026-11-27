"""Run the exact normal_form evidence; scope is stated on the owning claim."""
from pathlib import Path
import subprocess
import sys

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[5]
    script = root / 'wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/main.py'
    raise SystemExit(subprocess.call([sys.executable, str(script), '--section', 'normal_form', *sys.argv[1:]]))
