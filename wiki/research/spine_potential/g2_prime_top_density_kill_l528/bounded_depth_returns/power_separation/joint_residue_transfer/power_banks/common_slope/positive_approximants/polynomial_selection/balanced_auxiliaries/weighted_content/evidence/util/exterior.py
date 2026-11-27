"""Exact cumulative primitive exterior norms, including weighted cancellation.

Gram determinants record sums of squares of all exterior coordinates. Column
Hermite form computes their complete gcd. This is a quantitative exact state;
no asymptotic upper estimate is inferred from the finite test.
"""

from util.checks import require
import json
import math
from fractions import Fraction as F
from math import gcd, isqrt
from flint import fmpz_mat
from util.common import TMP, orbit, code_lcg, H


def logq(z):
    return math.log2(z.numerator) - math.log2(z.denominator) if z > 0 else None


def gramdet(rows):
    if not rows:
        return 1
    A = fmpz_mat(rows)
    return int((A * A.transpose()).det())


def content(rows):
    if not rows:
        return 1
    k = len(rows)
    R = fmpz_mat(rows).transpose().hnf()
    return abs(math.prod((int(R[i, i]) for i in range(k))))


def ceil_sqrt(q):
    n = isqrt(q.numerator // q.denominator)
    return n + (n * n * q.denominator < q.numerator)


def case(name, e, a, b, M, h, source=None):
    require("exterior:42: H(e, h + 1, 0) % 3", H(e, h + 1, 0) % 3)
    D = [[e[h + 1 + j - i] for i in range(h + 1)] for j in range(h)]
    null, dim = fmpz_mat(D).nullspace()
    require("exterior:46: dim == 1", dim == 1)
    beta = [int(null[i, 0]) for i in range(h + 1)]
    g0 = gcd(*beta)
    beta = [z // g0 for z in beta]
    q = sum((z * a ** (h - i) * b**i for i, z in enumerate(beta)))
    v = [a ** (h - i) * b**i for i in range(h + 1)]
    g, G, Z = (1, 1, sum((z * z for z in v)))
    Z0 = Z
    costs = []
    for k in range(1, h + 1):
        prevg, prevG, prevZ = (g, G, Z)
        rows = D[:k]
        g, G, Z = (content(rows), gramdet(rows), gramdet(rows + [v]))
        require(
            "exterior:59: g > 0 and g % prevg == 0 and (G > 0)",
            g > 0 and g % prevg == 0 and (G > 0),
        )
        require(
            "exterior:60: G % g ** 2 == 0 and Z % g ** 2 == 0",
            G % g**2 == 0 and Z % g**2 == 0,
        )
        require("exterior:61: Z * prevG <= prevZ * G", Z * prevG <= prevZ * G)
        if prevZ == 0:
            require("exterior:63: Z == 0", Z == 0)
        costs.append(
            dict(
                k=k,
                content_increment=g // prevg,
                content=g,
                primitive_exterior_squared=G // g**2,
                primitive_weighted_exterior_squared=Z // g**2,
                unweighted_increment_squared=F(
                    G * prevg**2, prevG * g**2
                ).as_integer_ratio(),
                weighted_increment_squared=F(
                    Z * prevg**2, prevZ * g**2
                ).as_integer_ratio()
                if prevZ
                else None,
                projected_digit_length_squared=F(G, prevG).as_integer_ratio(),
                projected_weighted_digit_length_squared=F(Z, prevZ).as_integer_ratio()
                if prevZ
                else None,
            )
        )
    require(
        "exterior:73: G // g ** 2 == sum((z * z for z in beta))",
        G // g**2 == sum((z * z for z in beta)),
    )
    require("exterior:74: Z // g ** 2 == q * q", Z // g**2 == q * q)
    u = F(1)
    w = F(Z0)
    for cc in costs:
        u *= F(*cc["unweighted_increment_squared"])
        if cc["weighted_increment_squared"] is not None:
            w *= F(*cc["weighted_increment_squared"])
        else:
            require("exterior:83: w == 0", w == 0)
    require(
        "exterior:84: u == sum((z * z for z in beta)) and w == q * q",
        u == sum((z * z for z in beta)) and w == q * q,
    )
    ell = next(
        (
            k
            for k in range(2 * h + 1, len(e))
            if sum((z * e[k - i] for i, z in enumerate(beta)))
        ),
        len(e),
    )
    K = ell - h - 1
    x = F(b, a)
    c = F(M, a - b)
    U = F(ceil_sqrt(F(G, g * g) * sum((x ** (2 * i) for i in range(h + 1)))))
    Q = F(ceil_sqrt(F((h + 1) * G, g * g)) + abs(sum(beta)), 2)
    actual_u = abs(F(q, a**h))
    actual_Q = max(sum((z for z in beta if z > 0)), -sum((z for z in beta if z < 0)))
    require(
        "exterior:93: actual_u <= U and actual_Q <= Q", actual_u <= U and actual_Q <= Q
    )
    cap = (F(b**K) - c * x**K * Q) / (F(a, b) ** (h + 1) * U) - c if U else None
    direct_cap = (
        (F(b**K) - c * x**K * actual_Q) / (F(a, b) ** (h + 1) * actual_u) - c
        if actual_u
        else None
    )
    if source is not None:
        require("exterior:97: cap is None or cap < source", cap is None or cap < source)
    return dict(
        name=name,
        h=h,
        ell=ell,
        full_content=g,
        content_bits=math.log2(g),
        euclidean_primitive_norm_bits=logq(F(G, g * g)) / 2,
        weighted_angle_loss_bits=-logq(F(Z, G * Z0)) / 2 if Z else None,
        nontrivial_content_increments=sum(
            (cc["content_increment"] > 1 for cc in costs)
        ),
        zero_principal_pivots=sum((H(e, k, 1) == 0 for k in range(1, h + 1))),
        exact_weighted_final_squared=q * q,
        norm_cap_bits=logq(cap) if cap and cap > 0 else None,
        direct_cap_bits=logq(direct_cap) if direct_cap and direct_cap > 0 else None,
        costs=costs,
    )


def main():
    tm = [i.bit_count() % 2 for i in range(270)]
    lcg = list(code_lcg(1, 270))
    ys, t1 = orbit(1, 3, 2, 1, 270)
    yg, ge = orbit(2608289966896035103518189240573311, 243, 128, 115, 30)
    traces = json.loads((TMP / "trace_content.json").read_text())
    cases = []
    for name, e, a, b, M, source in [
        ("TM", tm, 243, 128, 115, None),
        ("LCG", lcg, 243, 128, 115, None),
        ("T1_actual", t1, 3, 2, 1, 1),
        ("GE_actual", ge, 243, 128, 115, yg[0]),
    ]:
        limits = (32, 64, 128) if name != "GE_actual" else (7,)
        for lim in limits:
            h = max((j for j in range(1, lim + 1) if H(e, j + 1, 0) % 3))
            cases.append((name, e, a, b, M, h, source))
    for rec in traces:
        if rec["m"] in (5, 7):
            word = rec["word"]
            e = (word * 3)[: 2 * rec["h"] + 2]
            cases.append(("trace_m" + str(rec["m"]), e, 243, 128, 115, rec["h"], None))
    out = []
    for args in cases:
        r = case(*args)
        out.append(r)
        (TMP / "press_exterior.json").write_text(json.dumps(out, indent=2))
        print(
            {
                k: v
                for k, v in r.items()
                if k not in ("costs", "full_content", "exact_weighted_final_squared")
            },
            flush=True,
        )


if __name__ == "__main__":
    main()
