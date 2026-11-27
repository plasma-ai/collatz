"""Author evidence for L5859; exact domains on the linked evidence page."""
from pathlib import Path
import runpy
import sys

root = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
entry = root / "wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/evidence/main.py"
sys.argv = [str(entry), "--section", "companion", *sys.argv[1:]]
runpy.run_path(str(entry), run_name="__main__")
