"""Author checks for L5853; exact scope and runtime on the evidence page."""
from pathlib import Path
import runpy
import sys

root = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
entry = root / "wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/main.py"
sys.argv = [str(entry), "--section", "compiler", *sys.argv[1:]]
runpy.run_path(str(entry), run_name="__main__")
