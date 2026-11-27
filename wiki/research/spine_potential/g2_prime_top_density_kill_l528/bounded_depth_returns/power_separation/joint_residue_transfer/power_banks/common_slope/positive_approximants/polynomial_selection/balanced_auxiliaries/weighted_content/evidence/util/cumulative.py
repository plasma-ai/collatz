"""Cumulative two-coordinate cofactor majorant, with paid singular restarts.

This tests an upper estimate, not a theorem that the estimate tends to zero.
The only restart bound is the zero-one cofactor Hadamard bound. Primitive
content is computed from the complete cofactor vector at every full-rank node.
"""

from util.checks import require
import json
import math
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt
from flint import fmpz_mat
from util.common import H, TMP, held, orbit


def run_case(name, e, a, b, M, y0, limit):
    x = F(b, a)
    c = F(M, a - b)
    count = {"singular_restarts": 0, "zero_cofactor_nodes": 0, "exchange_nodes": 0}

    @cache
    def hh(n, s):
        return H(e, n, s)

    @cache
    def C(n, s):
        if n == 0:
            return (1,)
        mat = [[e[s + i + j] for j in range(n + 1)] for i in range(n)]
        null, dim = fmpz_mat(mat).nullspace()
        if dim > 1:
            return (0,) * (n + 1)
        v = [int(null[i, 0]) for i in range(n + 1)]
        g = gcd(*v)
        v = [z // g for z in v]
        j = next((i for i, z in enumerate(v) if z))
        minor = int(fmpz_mat([r[:j] + r[j + 1 :] for r in mat]).det())
        cofac = (-1) ** (n + j) * minor
        require("cumulative:37: cofac % v[j] == 0", cofac % v[j] == 0)
        mult = cofac // v[j]
        return tuple((mult * z for z in v[::-1]))

    @cache
    def majorant(n, s):
        coef = C(n, s)
        g = gcd(*coef)
        if not g:
            count["zero_cofactor_nodes"] += 1
            return (F(0), F(0))
        if n == 0:
            return (F(1), F(1))
        pivot = hh(n - 1, s + 2)
        if pivot:
            u0, q0 = majorant(n - 1, s + 2)
            u1, q1 = majorant(n - 1, s + 1)
            g0, g1 = (gcd(*C(n - 1, s + 2)), gcd(*C(n - 1, s + 1)))
            A, D = (abs(hh(n, s)) * g0, abs(hh(n, s + 1)) * g1)
            u = (A * u0 + x * D * u1) / abs(pivot * g)
            q = (A * q0 + D * q1) / abs(pivot * g)
            count["exchange_nodes"] += 1
        else:
            square = (n + 1) ** (n + 1)
            root = isqrt(square)
            ceilroot = root + (root * root < square)
            bound = (ceilroot + 2**n - 1) // 2**n
            u = F(bound, g) * sum((x**i for i in range(n + 1)))
            q = F((n + 1) * bound, g)
            count["singular_restarts"] += 1
        B = [F(z, g) for z in coef]
        require(
            "cumulative:68: abs(sum((z * x ** i for i, z in enumerate(B)))) <= u",
            abs(sum((z * x**i for i, z in enumerate(B)))) <= u,
        )
        require(
            "cumulative:69: max(sum((z for z in B if z > 0)), -sum((z for z in B if z < 0))) <= q",
            max(sum((z for z in B if z > 0)), -sum((z for z in B if z < 0))) <= q,
        )
        return (u, q)

    ans = []
    for h in range(1, limit + 1):
        if hh(h + 1, 0) % 3 == 0:
            continue
        coef = C(h, 1)
        g = gcd(*coef)
        B = [z // g for z in coef]
        ell = next(
            (
                k
                for k in range(2 * h + 1, len(e))
                if sum((v * e[k - i] for i, v in enumerate(B)))
            ),
            len(e),
        )
        K = ell - h - 1
        u, q = majorant(h, 1)
        require("cumulative:81: u > 0", u > 0)
        cap = (F(b**K) - c * x**K * q) / (F(a, b) ** (h + 1) * u) - c
        actualu = abs(sum((z * x**i for i, z in enumerate(B))))
        actualq = max(sum((z for z in B if z > 0)), -sum((z for z in B if z < 0)))
        directcap = (
            (F(b**K) - c * x**K * actualq) / (F(a, b) ** (h + 1) * actualu) - c
            if actualu
            else None
        )
        if y0 is not None:
            require("cumulative:87: cap < y0", cap < y0)

        def signedbits(v):
            return (
                math.log2(v.numerator) - math.log2(v.denominator)
                if v and v > 0
                else None
            )

        ans.append(
            dict(
                h=h,
                ell=ell,
                content=g,
                cumulative_cap_bits=signedbits(cap),
                direct_cap_bits=signedbits(directcap),
                accumulated_eval_loss_bits=signedbits(u / actualu) if actualu else None,
            )
        )
    return dict(name=name, counts=count, rows=ans)


tm, _ = held("Thue_Morse")
lcg, _ = held("lcg_1")
_, t1 = orbit(1, 3, 2, 1, 128)
y0 = 2608289966896035103518189240573311
_, ge = orbit(y0, 243, 128, 115, 30)
out = []
for args in [
    ("TM_held", tm, 243, 128, 115, None, 32),
    ("LCG_held", lcg, 243, 128, 115, None, 32),
    ("T1_actual", t1, 3, 2, 1, 1, 32),
    ("GE_root18_actual", ge, 243, 128, 115, y0, 7),
]:
    rec = run_case(*args)
    out.append(rec)
    print(rec["name"], rec["counts"], rec["rows"][-3:], flush=True)
(TMP / "cumulative_price.json").write_text(json.dumps(out, indent=2))
