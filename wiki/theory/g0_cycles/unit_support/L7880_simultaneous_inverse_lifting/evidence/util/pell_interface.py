"""Reuse the retained exact Pell implementation at its conditional scope.

Importing this implementation does not verify L7856's finite-index theorem.
The full-support census states its all-height coverage conditionally.
"""

import importlib
import importlib.util
import sys
from pathlib import Path

_source = (
    Path(__file__).resolve().parents[3]
    / 'L7876_signature_neighbor_budget/evidence/util'
)
_name = '_supported_graph_pell_interface'
_spec = importlib.util.spec_from_file_location(
    _name, _source / '__init__.py', submodule_search_locations=[str(_source)]
)
if _spec is None or _spec.loader is None:
    raise ImportError('Missing retained Pell implementation package')
_package = importlib.util.module_from_spec(_spec)
sys.modules[_name] = _package
_spec.loader.exec_module(_package)
_module = importlib.import_module(_name + '.inverse_labels')
fundamental = _module.fundamental
local_data = _module.local_data
pell_step = _module.pell_step
valuation = _module.valuation
