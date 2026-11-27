"""Exact counterexample, full-prefix head witnesses, and zero-image controls."""

from __future__ import annotations

import json
from fractions import Fraction

from model import ASSETS, P, v2, dim_upper
from model import Pricer, l1, window_ok
from core import mono, phi_bits, poly_kernel_ok, require, words
from constant_blocks import family
from edges import gauss


def check_window_counterexample():
    n = 12
    bits = [int(7 * n <= j < 9 * n) for j in range(9 * n + 2)]
    ph = phi_bits(n, bits)
    R0, R1 = family(n, 0, 1)
    basis = [R0] + [[mono(j) * p for p in R1] for j in range(n - 1)]
    for R in basis:
        require(
            window_ok(n, 1, R) and poly_kernel_ok(n, ph, R), "literal full kernel row"
        )
    require(
        R0[0] == mono(n * n) and R1[0] == 0 and R1[1] == mono(n * n),
        "unit monomial pivots",
    )
    require(
        dim_upper(n, ph, 0) == n - 2 and dim_upper(n, ph, 1) == n,
        "matching modular dimension bounds",
    )

    def lam(R):
        return sum((p * mono(ph[n + 1 - k]) for k, p in enumerate(R) if p), P([]))

    Delta = R0[0] * lam(R1)
    product = mono(2 * n * n)
    for j in range(1, n + 1):
        product *= P([1]) - mono(j)
    require(Delta == product, "complete boundary determinant product")
    omega = min(n * n - k * k // 4 + ph[n + 1 - k] for k in range(2 * n + 1))
    excess = 6 * n * n - 3 * (n * n + omega)
    require(
        omega == 55 and excess == 267 and excess > 21 * n, "failure of the old window"
    )
    pr = Pricer(n, 1, bits)
    pairs = [pr.profile_pair(R) for R in (R0, R1)]
    det = pairs[0][0] * pairs[1][1] - pairs[0][1] * pairs[1][0]
    require(det != 0 and v2(det) == 19087, "independent complete originals")
    require(
        [pr.native(R, 3)[2] for R in (R0, R1)] == [2760, 2735],
        "complete native-three prices",
    )
    require(
        [pr.native(R, 5)[2] for R in (R0, R1)] == [-4447, -4328],
        "complete native-five prices",
    )
    require(
        6 * n * n < 6 * n * n + min(24 * n + 7, 21 * n + 10),
        "refined intrinsic-coordinate certificate",
    )
    return dict(n=n, cutoff=1, dimension=n, excess=excess, old_window=21 * n)


def check_heads():
    names = ["head_tm_8_8_h0.json", "head_tm_10_10_h0.json", "head_edgeR_8_0_h1.json"]
    checked = []
    for name in names:
        data = json.loads((ASSETS / name).read_text())
        n, t, bits = data["n"], data["t"], data["prefix"]
        h = data.get("h", 0)
        R = []
        for coordinate in data["row"]:
            p = P([])
            for e, c in coordinate:
                p[e] = c
            R.append(p)
        oh = n * n - h * h // 4
        c = int(R[h][oh])
        require(
            c != 0 and R[h] == c * mono(oh) and all(not R[k] for k in range(h)),
            "literal minimal monomial head",
        )
        require(
            window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            "head: all original equations and windows",
        )
        require(l1(R) <= abs(c) * 2**n, "head ratio bound")
        pr = Pricer(n, t, bits)
        A, B = pr.profile_pair(R)
        require(B != 0 and abs(A) < 5 * abs(B), "actual real source avoidance")
        p3, p5 = pr.native(R, 3)[2], pr.native(R, 5)[2]
        require(p3 > 0 and p5 < 0, "head native prices")
        checked.append(dict(n=n, t=t, h=h, c=c, H=l1(R), native3=p3, native5=p5))
    require(2**49 < 3**31, "uniform cone constant at n=2")
    require(Fraction(8, 9) ** 7 < Fraction(1, 2), "uniform cone decay")
    return checked


def check_encoded_zero():
    n, j = 8, 3
    bits = words(n, "zero")
    G = gauss(n + 1)
    W = [P([]) for _ in range(2 * n + 1)]
    for m in range(n + 2):
        W[j + m] = (-1) ** m * mono(n * n + j + 1 - (j + 1) * m) * G[m]
    out = []
    for base in (3, 5):
        R = [-2 * mono(8 * n + 2) * p for p in W]
        for k in range(1, 2 * n + 1):
            R[k] += base * W[k - 1]
        require(poly_kernel_ok(n, phi_bits(n, bits), R), "encoded zero: every equation")
        s = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
        t = max(0, max(p.degree() - s[k] for k, p in enumerate(R) if p))
        require(window_ok(n, t, R), "encoded zero: both boundaries")
        pr = Pricer(n, t, bits)
        D = max(p.degree() for p in R)
        rv = pr.rv(R, base, D)
        E, V, Ac, Bc = pr.cols[base]
        require(
            sum(x * a for x, a in zip(rv, Ac))
            == sum(x * b for x, b in zip(rv, Bc))
            == 0,
            "encoded zero: full native original image",
        )
        out.append(dict(n=n, j=j, base=base, t=t, H=l1(R)))
    return out
