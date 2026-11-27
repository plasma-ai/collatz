"""Exact local attacks and successor first tests; no infinite supplier assumed."""

from util.checks import require
import itertools
import json
import math
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path
from flint import fmpz_mat, nmod_mat
from util.common import H, TMP, bordered, code_lcg, held, kernel_lattice, orbit, siegel


def rows(mat):
    return [[int(mat[i, j]) for j in range(mat.ncols())] for i in range(mat.nrows())]


def norm(v):
    return sum(map(abs, v))


def cofactor(e, n, s):
    mat = [[e[s + i + j] for j in range(n + 1)] for i in range(n)]
    if n == 0:
        return [1]
    return [
        (-1) ** (n + j) * int(fmpz_mat([r[:j] + r[j + 1 :] for r in mat]).det())
        for j in range(n, -1, -1)
    ]


def evalpoly(v, x):
    return sum((t * x**i for i, t in enumerate(v)))


def norm_price_correction():
    found = None
    cases = 0
    for y0 in range(1, 81):
        ys, e = orbit(y0, 3, 2, 1, 150)
        xi = F(y0) + F(1, 3) * sum((t * F(2, 3) ** i for i, t in enumerate(e)))
        xi_hi = xi + F(2, 3) ** len(e)
        for h in range(1, 24):
            if H(e, h + 1, 0) % 3 == 0:
                continue
            mat = fmpz_mat([[e[h + 1 + r - i] for i in range(h + 1)] for r in range(h)])
            vec, dim = mat.nullspace()
            require("transport:47: dim == 1", dim == 1)
            B = [int(vec[i, 0]) for i in range(h + 1)]
            gg = gcd(*B)
            B = [v // gg for v in B]
            ell = next(
                (
                    k
                    for k in range(2 * h + 1, len(e))
                    if sum((v * e[k - i] for i, v in enumerate(B)))
                )
            )
            q = sum((v * 2**i * 3 ** (h - i) for i, v in enumerate(B)))
            S = sum((v * ys[h + 1 - i] for i, v in enumerate(B)))
            K = ell - h - 1
            require(
                "transport:56: S and S % 3 and (S % 2 ** K == 0)",
                S and S % 3 and (S % 2**K == 0),
            )
            cases += 1
            if xi_hi * 3 * abs(q) < 2**ell:
                Q = max(sum((v for v in B if v > 0)), -sum((v for v in B if v < 0)))
                found = dict(
                    y0=y0,
                    h=h,
                    ell=ell,
                    B=B,
                    q=q,
                    S=S,
                    xi_interval=[str(xi), str(xi_hi)],
                    omitted_remainder_ratio=str(F(Q, 3**K)),
                    bare_ratio_hi=str(xi_hi * F(3 * abs(q), 2**ell)),
                    full_ratio_lo=str(xi * F(3 * abs(q), 2**ell) + F(Q, 3**K)),
                )
                break
        if found:
            break
    return dict(cases=cases, counterexample=found)


def exchanges():
    cases = []
    tm, _ = held("Thue_Morse")
    lcg, _ = held("lcg_1")
    _, t1 = orbit(1, 3, 2, 1, 100)
    for name, e, a, b in [
        ("TM", tm, 243, 128),
        ("LCG", lcg, 243, 128),
        ("T1", t1, 3, 2),
    ]:
        cache = {}

        def cv(n, s):
            if (n, s) not in cache:
                cache[n, s] = cofactor(e, n, s)
            return cache[n, s]

        count = zero = nontrivial_content = 0
        for n in range(1, 12):
            for s in range(0, min(15, len(e) - 2 * n - 2)):
                C, U, V = (cv(n, s), cv(n - 1, s + 2), cv(n - 1, s + 1))
                pivot = H(e, n - 1, s + 2)
                d0, d1 = (H(e, n, s), H(e, n, s + 1))
                rhs = [d0 * v for v in U] + [0]
                for i, v in enumerate(V):
                    rhs[i + 1] -= d1 * v
                require(
                    "transport:91: [pivot * v for v in C] == rhs",
                    [pivot * v for v in C] == rhs,
                )
                g, gu, gv = (gcd(*C), gcd(*U), gcd(*V))
                if g:
                    require(
                        "transport:94: gcd(*(v // g for v in C)) == 1",
                        gcd(*(v // g for v in C)) == 1,
                    )
                    nontrivial_content += g > 1
                if pivot and g:
                    p = abs(evalpoly(C, F(b, a))) / g
                    bound = (
                        abs(d0) * abs(evalpoly(U, F(b, a)))
                        + F(b, a) * abs(d1) * abs(evalpoly(V, F(b, a)))
                    ) / abs(pivot * g)
                    require("transport:100: p <= bound", p <= bound)
                count += 1
                zero += pivot == 0
        cases.append(
            dict(
                name=name,
                polynomial_identities=count,
                zero_pivots=zero,
                nontrivial_contents=nontrivial_content,
            )
        )
    exterior = []
    for name, e in [("TM", tm), ("LCG", lcg), ("T1", t1)]:
        for h in (3, 5, 8):
            m = h + 1
            minors = {(): 1}
            contents = [1]
            for k in range(1, h + 1):
                nxt = {}
                for J in itertools.combinations(range(m), k):
                    value = sum(
                        (
                            (-1) ** (k - 1 + j)
                            * e[k + J[j]]
                            * minors[J[:j] + J[j + 1 :]]
                            for j in range(k)
                        )
                    )
                    direct = int(
                        fmpz_mat([[e[1 + i + c] for c in J] for i in range(k)]).det()
                    )
                    require("transport:118: value == direct", value == direct)
                    nxt[J] = value
                g = gcd(*nxt.values())
                if contents[-1]:
                    require(
                        "transport:122: g % contents[-1] == 0", g % contents[-1] == 0
                    )
                contents.append(g)
                minors = nxt
            C = cv(h, 1) if name == "T1" else cofactor(e, h, 1)
            require("transport:126: gcd(*C) == contents[-1]", gcd(*C) == contents[-1])
            exterior.append(dict(name=name, h=h, contents=contents))
    return dict(polynomial=cases, exterior=exterior)


def nesting():
    ys, e = orbit(1, 3, 2, 1, 140)
    B = [-1, 1, 1, -1, 1, 0]
    h, K = (5, 3)

    def E(B, k):
        return sum((v * e[k - i] for i, v in enumerate(B)))

    require(
        "transport:137: sum((v * ys[h + 1 - i] for i, v in enumerate(B))) == 0",
        sum((v * ys[h + 1 - i] for i, v in enumerate(B))) == 0,
    )
    require(
        "transport:138: all((E(B, k) == 0 for k in range(h + 1, h + K + 1)))",
        all((E(B, k) == 0 for k in range(h + 1, h + K + 1))),
    )
    require("transport:139: E(B, h + K + 1) == 2", E(B, h + K + 1) == 2)
    X = [0] + B
    require(
        "transport:141: all((E(X, k) == 0 for k in range(h + 2, h + K + 2)))",
        all((E(X, k) == 0 for k in range(h + 2, h + K + 2))),
    )
    require("transport:142: E(X, h + K + 2) == 2", E(X, h + K + 2) == 2)
    checks = 0
    measurements = []
    for h, K in [(20, 12), (40, 32), (60, 48)]:
        Cm = [[e[k - i] for i in range(h + 1)] for k in range(h + 1, h + K + 1)]
        L = rows(fmpz_mat(kernel_lattice(Cm, h + 1)).lll())
        w = [ys[h + 1 - i] for i in range(h + 1)]
        image = []
        zeros = []
        for v in L:
            s = sum((t * z for t, z in zip(v, w)))
            require("transport:153: s % 2 ** K == 0", s % 2**K == 0)
            shifted = [0] + v
            require(
                "transport:155: all((E(shifted, k) == 0 for k in range(h + 2, h + K + 2)))",
                all((E(shifted, k) == 0 for k in range(h + 2, h + K + 2))),
            )
            require(
                "transport:156: sum((t * ys[h + 2 - i] for i, t in enumerate(shifted))) == s",
                sum((t * ys[h + 2 - i] for i, t in enumerate(shifted))) == s,
            )
            require(
                "transport:157: E(shifted, h + K + 2) == E(v, h + K + 1)",
                E(shifted, h + K + 2) == E(v, h + K + 1),
            )
            image.append(s // 2**K)
            if s == 0:
                require(
                    "transport:160: E(v, h + K + 1) % 2 == 0", E(v, h + K + 1) % 2 == 0
                )
                zeros.append(v)
            checks += 1
        measurements.append(
            dict(
                h=h,
                K=K,
                rank=len(L),
                normalized_image_gcd=gcd(*image),
                basis_source_zero=len(zeros),
            )
        )
    return dict(
        counterexample=dict(y0=1, h=5, K=3, B=B, next_defect=2),
        basis_vector_checks=checks,
        measurements=measurements,
    )


def fibonacci_repetitions():
    w0, w1 = ("0", "01")
    words = [w0, w1]
    for _ in range(17):
        w0, w1 = (w1, w1 + w0)
        words.append(w1)
    code = words[-1]
    found = []
    for k in range(2, 15):
        v = len(words[k])
        L = v
        while L < len(code) and code[L] == code[L % v]:
            L += 1
        require("transport:182: code[:v] == words[k]", code[:v] == words[k])
        require("transport:184: L == len(words[k + 2]) - 2", L == len(words[k + 2]) - 2)
        gains = {
            f"{a}/{b}": L * math.log2(b) - v * math.log2(a)
            for a, b in [(243, 128), (9, 8), (2187, 2048), (3, 2)]
        }
        found.append(dict(k=k, period=v, contact=L, gains_bits=gains))
    return found


def formal_k_sweep():
    ans = []
    for name, code in [
        ("TM", tuple((i.bit_count() % 2 for i in range(300)))),
        ("LCG", code_lcg(1, 300)),
    ]:
        for K in (70, 80, 90, 100, 110, 115, 118):
            d = siegel(code, 243, 128, 115, 120, K)
            d["name"] = name
            d["formal_after_128"] = True
            ans.append(d)
    return ans


def run():
    out = {}
    for fn in [
        norm_price_correction,
        exchanges,
        nesting,
        fibonacci_repetitions,
        formal_k_sweep,
    ]:
        value = fn()
        out[fn.__name__] = value
        (TMP / "attack_tests.json").write_text(json.dumps(out, indent=2))
        print(fn.__name__, json.dumps(value)[:6000], flush=True)


if __name__ == "__main__":
    run()
