"""Load the named author-recorded Pell premise from its retained owner.

This is an implementation dependency, not independent verification of L7856.
The importing reconstruction states its completeness conditionally on that
claim's finite-index argument. The elementary witnesses need no such premise.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_source = (
    Path(__file__).resolve().parents[3] / 'L7856_integer_neighbor_count/evidence/util'
)
_name = '_integer_neighbor_pell_premise'
_package = importlib.util.spec_from_file_location(
    _name, _source / '__init__.py', submodule_search_locations=[str(_source)]
)
if _package is None or _package.loader is None:
    raise ImportError('Missing retained Pell premise package')
_module = importlib.util.module_from_spec(_package)
sys.modules[_name] = _module
_package.loader.exec_module(_module)
_spec = importlib.util.spec_from_file_location(
    _name + '.pell_count', _source / 'pell_count.py'
)
if _spec is None or _spec.loader is None:
    raise ImportError('Missing retained Pell premise module')
_pell = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pell)
local_data = _pell.local_data
pell_step = _pell.pell_step
smooth = _pell.smooth
