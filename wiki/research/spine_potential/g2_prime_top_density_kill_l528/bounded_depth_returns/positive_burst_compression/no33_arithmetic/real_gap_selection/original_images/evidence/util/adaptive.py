"""Adaptive actual-order head cones, including the unchanged first-test words."""

from __future__ import annotations
from fractions import Fraction

from model import Pricer, l1, phi_bits, poly_kernel_ok, window_ok
from core import require
from model import credit


def check(n, t, bits, R):
    require(
        poly_kernel_ok(n, phi_bits(n, bits), R) and window_ok(n, t, R),
        "literal profile row",
    )
    h = next(k for k, p in enumerate(R) if p)
    support = [e for e in range(R[h].degree() + 1) if R[h][e]]
    require(len(support) == 1, "actual monomial head")
    a = support[0]
    c = abs(int(R[h][a]))
    H = l1(R)
    require(H <= c * 2**n, "adaptive head coefficient ratio")
    for k, p in enumerate(R):
        if k > h and p:
            order = next(e for e in range(p.degree() + 1) if p[e])
            require(order >= a - n * (k - h), "actual-order slope condition")
    q, z = Fraction(8, 9), Fraction(128, 243)
    eta = z * q ** (7 * n)
    require(2**n * eta / (1 - eta) < Fraction(1, 2), "uniform real cone inequality")
    pr = Pricer(n, t, bits)
    rv = pr.rv(R, 3, max(p.degree() for p in R))
    tau = z * q ** (8 * n)
    cone = sum(abs(r) * tau ** (k - h) for k, r in enumerate(rv) if k > h) / abs(rv[h])
    A, B = pr.profile_pair(R)
    require(
        cone < Fraction(1, 2) and B and abs(A) < 6 * abs(B),
        "complete original source separation",
    )
    return dict(
        h=h,
        head_order=a,
        head_excess=a - (n * n - h * h // 4),
        H=H,
        c=c,
        cone=float(cone),
        strict3=pr.native(R, 3)[2],
        strict5=pr.native(R, 5)[2],
        surplus_bound=credit(n, t) - __import__("math").log2(H),
    )
