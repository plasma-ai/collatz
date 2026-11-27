"""Reuse the adjacent native arithmetic by its retained repository path."""
import importlib.util
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location(
    "signed_descent_native", BASE / "evidence/util/native.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
actual, setup, source, v2 = module.actual, module.setup, module.source, module.v2
