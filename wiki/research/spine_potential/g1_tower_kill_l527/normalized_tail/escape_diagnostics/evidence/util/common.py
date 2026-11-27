"""Shared exact seed construction and optimization-safe checks."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tools import Checker

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
SPEC = spec_from_file_location('three_phase_exact_seed', ROOT/'wiki/theory/g1_tower/L3000_aligned_hankel_lattice/evidence/util/core.py')
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('cannot load the exact three-phase constructor')
C = module_from_spec(SPEC)
SPEC.loader.exec_module(C)
CHECKER = Checker(quiet=True)

def verify(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)

SPEC_W = spec_from_file_location('nonperiodic_affine_core', ROOT/'wiki/theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence/main.py')
if SPEC_W is None or SPEC_W.loader is None:
    raise RuntimeError('cannot load the complete affine constructor')
W = module_from_spec(SPEC_W)
SPEC_W.loader.exec_module(W)

def ck(name, ok):
    return verify(ok, name)
