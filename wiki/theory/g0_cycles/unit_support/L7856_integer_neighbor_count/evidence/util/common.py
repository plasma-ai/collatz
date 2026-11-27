"""Reuse the retained literal controls, checking their equations in each run."""

from __future__ import annotations

import importlib.util
from pathlib import Path

_path = (
    Path(__file__).resolve().parents[3]
    / 'L7850_integral_completion/evidence/util/fixtures.py'
)
_spec = importlib.util.spec_from_file_location('unit_support_literal_controls', _path)
if _spec is None or _spec.loader is None:
    raise RuntimeError('The retained literal control module is unavailable')
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
FIX = _module.FIX
odd_part = _module.odd_part
support = _module.support
