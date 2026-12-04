"""Run L9315's exact checks; scope is in the evidence index."""

from pathlib import Path
import runpy

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
DRIVER = ROOT / "wiki/research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/main.py"

if __name__ == "__main__":
    raise SystemExit(runpy.run_path(str(DRIVER))["run"]("L9315"))
