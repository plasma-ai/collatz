"""Shared exact source arithmetic and explicit evidence output paths."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file()
)
UTIL = Path(__file__).resolve().parent
EVIDENCE = UTIL.parent
ASSETS = EVIDENCE / "assets"
OUTPUT = EVIDENCE / "output"
OUTPUT.mkdir(exist_ok=True)
SHARED = (
    ROOT
    / "wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence/util/exact.py"
)
spec = spec_from_file_location("dyadic_selector_exact", SHARED)
exact = module_from_spec(spec)
spec.loader.exec_module(exact)
CHECKER, need = exact.CHECKER, exact.need
strip, flog, cycle, load = exact.strip, exact.flog, exact.cycle, exact.load
norm, CONTROLS, control_word = exact.norm, exact.CONTROLS, exact.control_word
floor_log2, annular, coefficients = exact.floor_log2, exact.annular, exact.coefficients
