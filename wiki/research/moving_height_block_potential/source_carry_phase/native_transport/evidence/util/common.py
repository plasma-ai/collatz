"""Shared exact capacities and clone-relative evidence paths."""
from pathlib import Path
from functools import lru_cache
import os, sys
HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent
OUT = Path(os.environ.get('NATIVE_TRANSPORT_OUTPUT', str(EVIDENCE / 'output'))).resolve()
OUT.mkdir(parents=True, exist_ok=True)
SOURCE_UTIL = HERE.parents[2] / 'evidence' / 'util'
sys.path.insert(0, str(SOURCE_UTIL))
from moment_norm import a, delta, lam, mul, weight, iroot
from source_norm import raw_block, EPS, need
SCALE = 1 << 32

@lru_cache(None)
def capacities(P, Q, K):
    lo, hi = mul(mul(a, delta), weight(P, Q, K))
    lower = lo.numerator * SCALE // lo.denominator
    upper = (hi.numerator * SCALE + hi.denominator - 1) // hi.denominator
    need(0 <= lower <= upper < 1 << 60, 'integer capacity scope')
    return (lower, upper)
