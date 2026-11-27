"""Local obligation guards and the retained complete native-bank implementation."""
from importlib import import_module
from pathlib import Path
import sys
from types import ModuleType


def need(condition, message):
    if not condition:
        raise ValueError(message)


ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
HELPERS = ROOT / ('wiki/research/models_computation/exact_invariants_and_burst_ranks/'
                 'growing_burst_arithmetic/rectangular_images/signed_descent/'
                 'native_kernels/growing_prefixes/evidence/util')
package = ModuleType('retained_growing_native')
package.__path__ = [str(HELPERS)]
sys.modules[package.__name__] = package
_native = import_module(package.__name__ + '.native')
native, lift = _native.native, _native.lift
