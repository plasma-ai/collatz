"""First tests of the fixed-window fresh-pair bound on Mersenne source families."""

import importlib.util
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("free_pair", HERE / "pairs.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def need(x, msg):
    if not x:
        raise ArithmeticError(msg)


def v2(x):
    need(x != 0, "nonzero valuation")
    return (abs(x) & -abs(x)).bit_length() - 1


def word(m, H):
    x = 2 * 3 ** (m - 1) - 1
    q = 0
    b = -1
    out = []
    for t in range(H + 1):
        need(2**t * x == 2 * 3 ** (m - 1 + q) + b, "postburst source identity")
        out.append(
            dict(
                t=t,
                q=q,
                b=b,
                X=x,
                N=m - 1 + t,
                s=m - 1 + q,
                C=3 ** (m - 1 + q) + 2 ** (m - 1) * b,
            )
        )
        if x % 2:
            b = 3 * b + 2**t
            q += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return out


def setup(H, m0):
    need(m0 % 16 == 6 and m0 >= 3 * H + 6, "nonvanishing base parameter")
    rr = word(m0, H)
    V = max(z["t"] + v2(z["X"]) for z in rr)
    Cmax = 1
    for u, v in combinations(rr, 2):
        o = v["q"] - u["q"]
        if not o:
            continue
        d = v["t"] - u["t"] + v2(v["X"]) - v2(u["X"])
        alpha = 2 ** max(d, 0) * 3 ** u["q"] - 2 ** max(-d, 0) * 3 ** v["q"]
        beta = 2 ** max(d, 0) * u["b"] - 2 ** max(-d, 0) * v["b"]
        z = 2 * 3 ** (m0 - 1) * alpha + beta
        need(z != 0, "no dyadic state repeats in base window")
        V = max(V, v2(z))
        c = (v["C"] - 3**o * u["C"]) // 2 ** u["N"]
        need(c > 0, "segment deposit")
        Cmax = max(Cmax, c)
    R = max(H + 1, V + 1, 6)
    K = max(4, R - 2)
    B = max(abs(z["b"]) for z in rr)
    constant = 2**V * B * (3**H + 2) * Cmax
    return rr, V, K, constant


def threshold_bounds(u, v, q):
    ni, nj = u["N"], v["N"]
    vi, vj = v2(u["X"]), v2(v["X"])
    power = 3 ** (v["s"] - u["s"])
    c = (v["C"] - power * u["C"]) // 2**ni
    hi = power + F(2 ** (nj + vj) * c, q)
    pos = max(1, nj - ni + vj - vi + 1, (hi.numerator // hi.denominator).bit_length())
    lo = (1 + F(2 ** (ni + vi) * c, q)) / power
    neg = max(1, ni + vi - nj - vj + 1, (lo.numerator // lo.denominator).bit_length())
    need(2**pos - power > F(2 ** (nj + vj) * c, q), "upper threshold tail")
    need(2**neg * power - 1 > F(2 ** (ni + vi) * c, q), "lower threshold tail")
    return neg, pos


def check_lift(H, m0, m, V, K, constant, reference):
    rr = word(m, H)
    need(
        [(z["q"], z["b"]) for z in rr] == [(z["q"], z["b"]) for z in reference],
        "fixed postburst word",
    )
    n = 2**m - 1
    original_power = 3 ** (m - 1)
    need(all(z["X"] >= n for z in rr), "source floor")
    bound = F(constant * 2 ** (m - 1), 3 ** (m - 1))
    best = None
    checks = 0
    old = 0
    pairs = 0
    for u, v in combinations(rr, 2):
        if u["q"] == v["q"]:
            continue
        pairs += 1
        q = None
        for d in range(4):
            beta = 2 ** max(d, 0) * u["b"] - 2 ** max(-d, 0) * v["b"]
            if beta:
                q = base.data(u, v, d)[3]
                break
        if q is None:
            need(u["b"] == v["b"] == 0, "all-old exceptional pair")
            continue
        neg, pos = threshold_bounds(u, v, q)
        for d in range(1 - neg, pos):
            beta = 2 ** max(d, 0) * u["b"] - 2 ** max(-d, 0) * v["b"]
            a, b, nu, Q, g = base.data(u, v, d)
            alpha = 2 ** max(d, 0) * 3 ** u["q"] - 2 ** max(-d, 0) * 3 ** v["q"]
            need(
                v2(2 * original_power * alpha + beta) <= V,
                "uniform RAW precision offset",
            )
            need(nu <= m - 1 + V, "primitive precision offset")
            if beta:
                need(Q <= bound, "uniform fixed-window fresh quality bound")
                if best is None or Q > best["Q"]:
                    best = dict(t=[u["t"], v["t"]], d=d, A=a, B=b, nu=nu, Q=Q)
            else:
                need(
                    (a, b) in ((1, 1), (-1, -1)) and Q == 2 ** (m - 1),
                    "only old primitive row",
                )
                old += 1
            checks += 1
    return dict(
        m=m,
        H=H,
        period_exponent=K,
        precision_offset=V,
        constant=constant,
        bound=str(bound),
        pairs=pairs,
        weights=checks,
        old_weights=old,
        best_fresh=dict(best, Q=str(best["Q"])) if best else None,
    )
