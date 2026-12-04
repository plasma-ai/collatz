"""Reuse the adjacent retained exact word algebra, without workspace paths."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = Path(__file__).resolve().parents[3] / 'evidence/util/arithmetic.py'
_spec = spec_from_file_location('height_transport_arithmetic', _path)
if _spec is None or _spec.loader is None:
    raise ImportError(f'Cannot load retained arithmetic at {_path}')
arithmetic = module_from_spec(_spec)
_spec.loader.exec_module(arithmetic)

require = arithmetic.require
