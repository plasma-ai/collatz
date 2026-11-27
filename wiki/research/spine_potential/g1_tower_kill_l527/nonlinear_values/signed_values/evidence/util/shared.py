"""Reuse the retained full integer kernels by a corpus-relative path."""

from __future__ import annotations

import importlib
import sys
import types
from pathlib import Path

BASE = Path(__file__).resolve().parents[3] / 'evaluation_fibers/evidence'
PACKAGE = 'nonlinear_evaluation_fiber_util'
if PACKAGE not in sys.modules:
    package = types.ModuleType(PACKAGE)
    package.__path__ = [str(BASE / 'util')]
    sys.modules[PACKAGE] = package
common = importlib.import_module(PACKAGE + '.common')
sections = importlib.import_module(PACKAGE + '.sections')
weighted = importlib.import_module(PACKAGE + '.weighted')
