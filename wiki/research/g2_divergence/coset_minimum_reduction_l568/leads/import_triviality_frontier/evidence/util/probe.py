#!/usr/bin/env python3
"""Loader for the shared (27,17) engine.

The engine has one home, the nonlift_congruence_cover route's
`evidence/util/engine.py`; this module executes that file and re-exports its
namespace so `deepen.py` can load it under this name.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

_HOME = (
    Path(__file__).resolve().parents[4]
    / "routes/nonlift_congruence_cover/evidence/util/engine.py"
)
_spec = importlib.util.spec_from_file_location("engine", _HOME)
assert _spec is not None and _spec.loader is not None, _HOME
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
globals().update({k: v for k, v in vars(_module).items() if not k.startswith("__")})
