"""Shared exact arithmetic and repository-relative inputs for cyclic transport."""
from fractions import Fraction as F
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
BASE = ROOT / "wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure"
MATCHED = BASE / "matched_paths/evidence"
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

def root(f):
    m=len(f)
    for dd in range(1,m+1):
        if m%dd==0 and f[:dd]*(m//dd)==f: return f[:dd]

def solve3(A,bv):
    # Cramer on Fractions
    def det(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    d=det(A)
    if d==0: return None
    out=[]
    for c in range(3):
        m=[row[:] for row in A]
        for r_ in range(3): m[r_][c]=bv[r_]
        out.append(det(m)/d)
    return out

def lam_seq(h,c):
    out=[1]
    for b in h[:-1]: out.append(out[-1]*3*pow(2,-b,c)%c)
    return out
