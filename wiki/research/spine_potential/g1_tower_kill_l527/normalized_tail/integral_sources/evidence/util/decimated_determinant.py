"""Rochev (3.1)-(3.4) restricted to the exact h-ramp bank direction.

Compare the actual primitive polynomial with the h-by-h decimated grid;
all scalar denominator/content is divided, not estimated.
"""

from checks import require
import json
import sys
from math import gcd, lcm
from pathlib import Path
from flint import fmpq, fmpq_mat

sys.path.append(str(Path(__file__).resolve().parents[3] / 'pade_images/evidence/util'))
from residue import residue


def check(ok, msg):
    require(ok, msg)


def phi(j, h):
    b, s = divmod(j, h)
    return h * b * (b + 1) // 2 + s * (b + 1)


def primitive(am, bm):
    determinant = am.det()
    check(bool(determinant), 'nonsingular homogeneous matrix')
    polynomial = (-am.solve(bm)).charpoly() * determinant
    den = lcm(*(int(x.denominator) for x in polynomial))
    co = [int(x * den) for x in polynomial]
    g = gcd(*co)
    co = [x // g for x in co]
    if co[-1] < 0:
        co = [-x for x in co]
    return co


def run(h, n, d=1):
    q = fmpq(3, 2)
    Q = q**h
    w = 2 * q ** (-d)
    alpha = [w**h * q ** (-s) for s in range(h)]
    coeff = [(w / q) ** s for s in range(h)]
    aa, bb = ([], [])
    for k in range(2 * n - 1):
        aa.append(3**d * Q ** (k * (k + 1) // 2))
        bb.append(
            sum(
                (
                    sum(
                        (
                            coeff[s] * alpha[s] ** j * Q ** (-j * (j + 1) // 2)
                            for s in range(h)
                        )
                    )
                    for j in range(k + 1)
                )
            )
            * Q ** (k * (k + 1) // 2)
        )
        endpoint = h * (k + 1) - 1
        part = sum((2**j * q ** (-d * j - phi(j, h)) for j in range(endpoint + 1)))
        check(
            bb[-1] == part * Q ** (k * (k + 1) // 2),
            'target vector is the complete h-phase block',
        )
        scalar = -(q ** (-d * endpoint - (h - 1) * (k + 1)))
        check(
            scalar * (-(3**d) * q ** (d * endpoint + phi(endpoint, h))) == aa[-1],
            'exact decimated-grid scalar on slope',
        )
        check(
            scalar * (-(q ** (d * endpoint + phi(endpoint, h))) * part) == bb[-1],
            'exact decimated-grid scalar on intercept',
        )
    am = fmpq_mat([[aa[i + j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[i + j] for j in range(n)] for i in range(n)])
    co = primitive(am, bm)
    H = sum(map(abs, co)).bit_length()
    prec = max(512, 3 * H + 100)
    mod = 1 << prec
    rho = residue(3, d, 1, h, prec)
    value = 0
    for x in reversed(co):
        value = (value * rho + x) % mod
    check(value != 0, 'finite exact nonzero bank value')
    V = (value & -value).bit_length() - 1
    return dict(h=h, n=n, d=d, V=V, H=H, margin=V - H, primitive=co)
