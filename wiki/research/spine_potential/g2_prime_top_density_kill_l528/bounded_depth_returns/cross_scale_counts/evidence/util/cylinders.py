"""Reuse the retained full-window cylinder implementation by its relative path."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = (
    Path(__file__).resolve().parents[3]
    / "affine_translation_energy"
    / "evidence"
    / "util"
    / "arithmetic.py"
)
_spec = spec_from_file_location("p5_full_window_arithmetic", _path)
if _spec is None or _spec.loader is None:
    raise RuntimeError("full-window arithmetic could not be loaded")
_module = module_from_spec(_spec)
_spec.loader.exec_module(_module)
require = _module.require
future_set = _module.future_set
past_set = _module.past_set
direct_future = _module.direct_future
direct_past = _module.direct_past
targets = _module.targets
valuation = _module.valuation
