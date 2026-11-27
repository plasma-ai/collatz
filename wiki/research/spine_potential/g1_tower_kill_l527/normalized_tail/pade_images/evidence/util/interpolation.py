"""Actual q-orbit interpolation determinant; an A=1 repair first test.

The 2r columns are w^b and w^b H(w), 0<=b<r, at points w_k,
0<=k<2r. The functional equation gives each H(w_k) as an affine
function of the ONE original bank. A Vandermonde Schur complement
reduces reconstruction to an r by r pencil; no integer orbit is assumed.
"""

from checks import require
from math import gcd, lcm
from flint import fmpq, fmpq_mat
from pade import residue


def run(h, r, c=3, eta=1):
    q = fmpq(c, 2)
    w0 = 2 / q
    points = [w0 * q ** (-k) for k in range(2 * r)]
    aa, bb = ([fmpq(-eta * c)], [fmpq(0)])
    for w in points[:-1]:
        s = (w / q) ** h
        aa.append(aa[-1] / s)
        bb.append((bb[-1] - sum(((w / q) ** b for b in range(h)))) / s)
    v1 = fmpq_mat([[points[k] ** b for b in range(r)] for k in range(r)])
    v2 = fmpq_mat([[points[k] ** b for b in range(r)] for k in range(r, 2 * r)])
    ah = fmpq_mat([[aa[k] * points[k] ** b for b in range(r)] for k in range(r)])
    al = fmpq_mat([[aa[k] * points[k] ** b for b in range(r)] for k in range(r, 2 * r)])
    bh = fmpq_mat([[bb[k] * points[k] ** b for b in range(r)] for k in range(r)])
    bl = fmpq_mat([[bb[k] * points[k] ** b for b in range(r)] for k in range(r, 2 * r)])
    am = al - v2 * v1.solve(ah)
    bm = bl - v2 * v1.solve(bh)
    det = am.det()
    if not det:
        return dict(h=h, r=r, c=c, eta=eta, leading_singular=True)
    poly = (-am.solve(bm)).charpoly() * det
    den = lcm(*(int(z.denominator) for z in poly))
    integers = [int(z * den) for z in poly]
    content = gcd(*integers)
    co = [z // content for z in integers]
    H = sum((abs(z) for z in co)).bit_length()
    precision = max(512, 2 * H + 512)
    bank = residue(c, 1, eta, h, precision)
    ev = 0
    for z in reversed(co):
        ev = (ev * bank + z) % (1 << precision)
    require(ev, 'interpolation:47: ev')
    V = (ev & -ev).bit_length() - 1
    return dict(
        h=h,
        r=r,
        c=c,
        eta=eta,
        degree=len(co) - 1,
        V=V,
        H=H,
        margin=V - H,
        value_nonzero=True,
        coefficients=co,
    )
