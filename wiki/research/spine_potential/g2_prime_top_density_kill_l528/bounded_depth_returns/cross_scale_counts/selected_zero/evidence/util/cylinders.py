"""Complete guarded P5 cylinders, loaded from their retained implementation."""

from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = (
    Path(__file__).resolve().parents[4]
    / "affine_translation_energy/evidence/util/arithmetic.py"
)
_spec = spec_from_file_location("p5_selected_cylinders", _path)
if _spec is None or _spec.loader is None:
    raise RuntimeError("complete cylinder implementation unavailable")
_module = module_from_spec(_spec)
_spec.loader.exec_module(_module)
require = _module.require
future_set = lru_cache(None)(_module.future_set)
past_set = lru_cache(None)(_module.past_set)
direct_future = _module.direct_future
direct_past = _module.direct_past
targets = _module.targets
valuation = _module.valuation
