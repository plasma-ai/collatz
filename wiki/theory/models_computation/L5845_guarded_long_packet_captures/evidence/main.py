"""Run the exact repairs evidence; scope is stated on the owning claim."""
from pathlib import Path
import subprocess
import sys

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[5]
    script = root / 'wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/main.py'
    for section in ('compiler', 'repairs'):
        result = subprocess.call([sys.executable, str(script), '--section', section, *sys.argv[1:]])
        if result:
            raise SystemExit(result)
