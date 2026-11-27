"""First test: h=4 mixed grid with periodic column offsets,
entries y_(i+4j+eps(j mod len(eps))), full prefix and content paid."""

from checks import require
import json, sys
from math import gcd, lcm
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / 'pade_images/evidence/util'))
from flint import fmpq, fmpq_mat
from hgrid import vp
from residue import residue


def run(n, eps, h=4, d=1, eta=1):
    q = fmpq(3, 2)
    idx = lambda i, j: i + h * j + eps[j % len(eps)]
    top = max((idx(i, j) for i in range(n) for j in range(n)))
    aa, bb = ([fmpq(-(3**d))], [fmpq(-eta)])
    for j in range(1, top + 1):
        r = q ** (d + (j + h - 1) // h)
        aa.append(aa[-1] * r)
        bb.append(bb[-1] * r - eta * 2**j)
    am = fmpq_mat([[aa[idx(i, j)] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[idx(i, j)] for j in range(n)] for i in range(n)])
    det = am.det()
    if not det:
        return None
    poly = (-am.solve(bm)).charpoly() * det
    den = lcm(*(int(c.denominator) for c in poly))
    co = [int(c * den) for c in poly]
    g = gcd(*co)
    prim = [c // g for c in co]
    H = sum(map(abs, prim)).bit_length()
    prec = max(1024, 2 * H + 512)
    m = 1 << prec
    rho = residue(3, d, eta, h, prec)
    v = 0
    for c in reversed(prim):
        v = (v * rho + c) % m
    return dict(n=n, eps=eps, V=vp(v, 2), H=H, margin=vp(v, 2) - H)
