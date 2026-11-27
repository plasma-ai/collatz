"""Author checks for L5847.

Uses the shared recursive-capture evidence owner; exact integers and
fractions, seconds to about one minute. No universal coverage test.
"""
from pathlib import Path
import runpy
import sys

root = next(p for p in Path(__file__).resolve().parents if (p/"pyproject.toml").exists())
entry = root/"wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/evidence/main.py"
sys.argv = [str(entry), "--section", "packets", *sys.argv[1:]]
runpy.run_path(str(entry), run_name="__main__")
