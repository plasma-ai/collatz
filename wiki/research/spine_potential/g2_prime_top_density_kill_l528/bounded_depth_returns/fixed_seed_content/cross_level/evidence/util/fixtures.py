"""Load the retained fixed-seed fixture generators by repository path."""
import importlib.util
import importlib
from pathlib import Path
import sys

SOURCE = Path(__file__).resolve().parents[3] / 'evidence/util'
SPEC = importlib.util.spec_from_file_location(
    'fixed_seed_fixture_support', SOURCE / '__init__.py',
    submodule_search_locations=[str(SOURCE)],
)
PACKAGE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = PACKAGE
SPEC.loader.exec_module(PACKAGE)
growing = importlib.import_module(SPEC.name + '.growing_span_probe')
contact = importlib.import_module(SPEC.name + '.contact_avoiding_selector')
