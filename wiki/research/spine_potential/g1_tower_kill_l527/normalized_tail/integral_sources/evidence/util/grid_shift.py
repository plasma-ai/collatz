"""First test: shifted mixed grid Z_(n,a)=det(y_(a+i+h j)) at h=4, all
prefix costs paid (the affine forms y_m are the mixed-grid pullbacks to the
one original bank).  Exact primitive margin V-H; finite data only."""

from checks import require
import json, sys
from math import gcd, lcm
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / 'pade_images/evidence/util'))
from flint import fmpq, fmpq_mat
from hgrid import vp
from residue import residue


def pencil_shift(n, a0, d, eta, h, shift):
    q = fmpq(a0, 2)
    top = shift + (n - 1) + h * (n - 1)
    aa, bb = ([fmpq(-(a0**d))], [fmpq(-eta)])
    for j in range(1, top + 1):
        ratio = q ** (d + (j + h - 1) // h)
        aa.append(aa[-1] * ratio)
        bb.append(bb[-1] * ratio - eta * 2**j)
    am = fmpq_mat([[aa[shift + i + h * j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[shift + i + h * j] for j in range(n)] for i in range(n)])
    det = am.det()
    poly = (-am.solve(bm)).charpoly() * det
    den = lcm(*(int(c.denominator) for c in poly))
    co = [int(c * den) for c in poly]
    g = gcd(*co)
    return [c // g for c in co]
