"""Run the retained cofactor checks; finite evidence does not prove coverage."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[5]
    script = root / "wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/evidence/main.py"
    raise SystemExit(subprocess.call([sys.executable, str(script), "--section", "cofactor", *sys.argv[1:]]))
