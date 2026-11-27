"""Resolve retained integer kernels relative to this mathematical owner."""

from __future__ import annotations
import importlib
import sys
import types
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
PACKAGE = 'coefficient_bodies_signed_util'
if PACKAGE not in sys.modules:
    package = types.ModuleType(PACKAGE)
    package.__path__ = [str(BASE / 'signed_values/evidence/util')]
    sys.modules[PACKAGE] = package
lin = importlib.import_module(PACKAGE + '.linear_map')
env = importlib.import_module(PACKAGE + '.envelope')
c, b = lin.c, lin.b
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
