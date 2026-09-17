#!/usr/bin/env python3
"""Loader for the shared census engine.

The engine has one home, the extreme_deep_finite_alphabet route's
`evidence/util/deep_census.py`; this module executes that file and re-exports
its namespace so the q2 probes can `import membership_engine`.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

_HOME = (
    Path(__file__).resolve().parents[4]
    / "extreme_deep_finite_alphabet/evidence/util/deep_census.py"
)
_spec = importlib.util.spec_from_file_location("deep_census", _HOME)
assert _spec is not None and _spec.loader is not None, _HOME
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
globals().update({k: v for k, v in vars(_module).items() if not k.startswith("__")})
