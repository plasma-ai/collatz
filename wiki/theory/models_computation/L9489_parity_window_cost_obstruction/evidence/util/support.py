"""Load retained exact controls and linear arithmetic by corpus-relative path."""
from importlib import import_module
from pathlib import Path
import sys
from types import ModuleType


def require(condition, message):
    if not condition:
        raise ValueError(message)


def module(name):
    package_name = '_retained_l9487_costs'
    if package_name not in sys.modules:
        directory = Path(__file__).resolve().parents[3] / 'L9487_odd_normalized_cost_census/evidence/util'
        package = ModuleType(package_name)
        package.__path__ = [str(directory)]
        sys.modules[package_name] = package
    return import_module('.'+name, package_name)
