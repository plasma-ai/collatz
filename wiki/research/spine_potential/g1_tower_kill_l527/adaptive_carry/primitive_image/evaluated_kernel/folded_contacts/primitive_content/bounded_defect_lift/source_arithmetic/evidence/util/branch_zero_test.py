"""Dyadic characteristic tracking and a finite affine function zero estimate.

The determinant proves nonzero FUNCTIONS, not a polynomial certificate in the
original integer. Values of the separate branches remain additional unknowns.
"""

from __future__ import annotations

from source_checks import require

import sys
from pathlib import Path
ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence/util'))
import csk
from flint import fmpq_mat


def sig(n):
    return -1 if n.bit_count()%2 else 1


def run(b,D=1,power=4):
    for ell in range(40):
        for j in range(b):
            n=b*ell+j
            require(sig(n) == sig(ell) * sig(j), 'sig(n) == sig(ell) * sig(j)')
            require(n * (n - 1) // 2 == b * b * ell * (ell - 1) // 2 + (b * j + b * (b - 1) // 2) * ell + j * (j - 1) // 2, 'n * (n - 1) // 2 == b * b * ell * (ell - 1) // 2 + (b * j + b * (b - 1) // 2) * ell + j * (j - 1) // 2')
    pairs=[(j,h) for h in range(D+1) for j in range(b)]
    slopes=[b*j+b*(b-1)//2-b*b*h for j,h in pairs]
    require(len(set(slopes)) == len(slopes), 'len(set(slopes)) == len(slopes)')
    B=len(pairs)
    low=min(slopes)
    base=csk.q**power
    mat=fmpq_mat(B,B,[sig(n-h)*base**(n*(s-low))
                     for n in range(D,D+B)
                     for (_,h),s in zip(pairs,slopes)])
    determinant=mat.det()
    require(determinant, 'determinant')
    expected=10*power*sum(n*(s-low) for n,s in zip(range(D,D+B),sorted(slopes,reverse=True)))
    actual=csk.v2i(abs(int(determinant.p)))-csk.v2i(abs(int(determinant.q)))
    require(actual == expected, 'actual == expected')
    return dict(branches=b,base_q_power=power,coefficient_degree=D,dimension=B,
                coefficient_block=[D,D+B-1],normalized_determinant_v2=actual,
                shifts=[b*j+b*(b-1)//2 for j in range(b)],
                status='function zero estimate only; not descended to one source polynomial')
