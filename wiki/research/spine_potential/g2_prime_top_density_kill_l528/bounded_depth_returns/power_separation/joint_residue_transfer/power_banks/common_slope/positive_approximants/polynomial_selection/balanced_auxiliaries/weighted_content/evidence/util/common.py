"""Finite weighted Hankel-minor transport and source prices.

A. Division-free Desnanot-Jacobi identities for Hankel minors, the homogenized
   r-row bordered determinants and the integer state-bordered determinants,
   counting zero pivots.
B. Prime-certified rows through degree 128: full primitive content g,
   p_h = det[digits; a^j b^(h-j)] = +-g a^h B(b/a), sharpened price and caps.
C. Contact-lattice (Siegel) span criterion on actual T1 and formal GE codes.
D. Stammering (Liouville) exclusion bits for Thue-Morse codes.
"""

from util.checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, nmod_mat

EVID = Path(__file__).resolve().parents[4] / "evidence"
TMP = Path(__import__("os").environ["WEIGHTED_CONTENT_OUTPUT"])
REPLAY = json.loads((TMP / "filtered/prime_rows.json").read_text())


def code_lcg(seed, n):
    result = []
    for _ in range(n):
        seed = (1664525 * seed + 1013904223) % 2**32
        result.append(seed >> 31)
    return tuple(result)


OUT = {}


def held(name):
    data = json.loads((EVID / "assets/positive_pairs.json").read_text())[
        "fixed_sources"
    ]
    src = next(
        (s for s in data if s["name"] == name and s["alphabet"] == [[2, 3], [3, 2]])
    )
    return (tuple(map(int, src["code"])), src["fixed_N"])


def orbit(y0, a, b, M, n):
    ys, es, y = ([y0], [], y0)
    for _ in range(n):
        e = next((e for e in (0, 1) if (a * y + M * e) % b == 0), None)
        if e is None:
            break
        es.append(e)
        y = (a * y + M * e) // b
        ys.append(y)
    return (ys, es)


def det(rows):
    if not rows:
        return 1
    return int(fmpz_mat(rows).det())


def H(e, n, s):
    return det([[e[s + i + j] for j in range(n)] for i in range(n)])


def bordered(e, n, s, last):
    """det[(e_{s+i+j})_{i<n, j<=n}; last_j]."""
    return det(
        [[e[s + i + j] for j in range(n + 1)] for i in range(n)] + [list(last[: n + 1])]
    )


def bits(v):
    v = abs(v)
    if v == 0:
        return float("-inf")
    if isinstance(v, int):
        return math.log2(v) if v.bit_length() < 1000 else v.bit_length()
    return (
        math.log2(v.numerator) - math.log2(v.denominator)
        if v.numerator.bit_length() < 1000
        else v.numerator.bit_length() - v.denominator.bit_length()
    )


def part_a():
    tm, _ = held("Thue_Morse")
    lcg, _ = held("lcg_1")
    t1y, t1e = orbit(1, 3, 2, 1, 200)
    ge_src = 2608289966896035103518189240573311
    gey, gee = orbit(ge_src, 243, 128, 115, 40)
    lit = json.loads((TMP / "filtered/literal_blocks.json").read_text())
    cases = [
        ("Thue_Morse_held", tm, 243, 128, 115, None),
        ("lcg_1_held", lcg, 243, 128, 115, None),
        ("T1_1_actual", tuple(t1e), 3, 2, 1, t1y),
        ("GE_bin_root18_actual", tuple(gee), 243, 128, 115, gey),
    ]
    for bank in lit:
        w = next(
            (w for w in bank["witnesses"] if w["code"] == [0, 1, 1, 0, 1, 0, 0, 1])
        )
        ys, es = orbit(w["normalized_y"], bank["a"], bank["b"], 1, 8)
        cases.append(
            (
                "literal_%d_%d" % (bank["a"], bank["b"]),
                tuple(es),
                bank["a"],
                bank["b"],
                1,
                ys,
            )
        )
    res = []
    for name, e, a, b, M, ys in cases:
        L = len(e)
        nmax = min(31, (L + 1) // 2)
        cache = {}

        def h(n, s):
            if (n, s) not in cache:
                cache[n, s] = H(e, n, s)
            return cache[n, s]

        dj = zero = bord = state = transport = 0
        for n in range(2, nmax + 1):
            for s in range(0, L - 2 * n + 2):
                if s + 2 * (n - 1) >= L or s + 2 + 2 * (n - 2) >= L:
                    continue
                lhs = h(n, s) * h(n - 2, s + 2)
                rhs = h(n - 1, s) * h(n - 1, s + 2) - h(n - 1, s + 1) ** 2
                require("common:110: lhs == rhs", lhs == rhs, (name, n, s))
                dj += 1
                zero += h(n - 2, s + 2) == 0
        for n in range(1, min(12, nmax) + 1):
            for s in range(0, L - 2 * n - 1):
                if s + 2 * n + 1 > L:
                    continue
                row = lambda m: [a**j * b ** (m - j) for j in range(m + 1)]
                lhs = bordered(e, n, s, row(n)) * h(n - 1, s + 2)
                rhs = a * bordered(e, n - 1, s + 2, row(n - 1)) * h(
                    n, s
                ) - b * bordered(e, n - 1, s + 1, row(n - 1)) * h(n, s + 1)
                require("common:122: lhs == rhs", lhs == rhs, ("bordered", name, n, s))
                bord += 1
                if ys is not None:
                    for t in (0, 1, 2):
                        if t + n + 2 > len(ys):
                            continue
                        lhs = bordered(e, n, s, ys[t:]) * h(n - 1, s + 2)
                        rhs = bordered(e, n - 1, s + 2, ys[t + 1 :]) * h(
                            n, s
                        ) - bordered(e, n - 1, s + 1, ys[t:]) * h(n, s + 1)
                        require(
                            "common:131: lhs == rhs",
                            lhs == rhs,
                            ("state", name, n, s, t),
                        )
                        state += 1
                        if t + n + 1 < len(ys) and t + n < L:
                            lhs = b * bordered(e, n, s, ys[t + 1 :])
                            rhs = a * bordered(e, n, s, ys[t:]) + M * bordered(
                                e, n, s, e[t:]
                            )
                            require(
                                "common:136: lhs == rhs",
                                lhs == rhs,
                                ("transport", name, n, s, t),
                            )
                            transport += 1
        res.append(
            dict(
                name=name,
                digits=L,
                dj=dj,
                zero_pivots=zero,
                bordered=bord,
                state=state,
                transport=transport,
            )
        )
        print("A", res[-1], flush=True)
    OUT["A"] = res


def part_b():
    tm = tuple((i.bit_count() % 2 for i in range(520)))
    lcg = code_lcg(1, 520)
    _, t1e = orbit(1, 3, 2, 1, 520)
    t1y, _ = orbit(1, 3, 2, 1, 520)
    ge_src = 2608289966896035103518189240573311
    gey, gee = orbit(ge_src, 243, 128, 115, 30)
    codes = {
        "Thue_Morse": (tm, None),
        "lcg_1": (lcg, None),
        "T1_1": (tuple(t1e), t1y),
        "GE_bin_root18": (tuple(gee), gey),
    }
    res = []
    for rec in REPLAY:
        if rec["name"] not in codes:
            continue
        e, ys = codes[rec["name"]]
        a, b, M = (rec["a"], rec["b"], rec["M"])
        x, r, c = (F(b, a), F(a, b), F(M, a - b))
        out = []
        for row in rec["rows"]:
            hh, ell, B, A, q = (row["h"], row["m"], row["B"], row["A"], row["q"])
            require(
                "common:164: q == sum((bi * b ** i * a ** (hh - i) for i, bi in enumerate(B)))",
                q == sum((bi * b**i * a ** (hh - i) for i, bi in enumerate(B))),
            )
            if hh <= 128:
                D = H(e, hh + 1, 0)
                require("common:168: D % A[-1] == 0", D % A[-1] == 0)
                g = abs(D // A[-1])
                ph = bordered(e, hh, 1, [a**j * b ** (hh - j) for j in range(hh + 1)])
                require(
                    "common:171: abs(ph) == g * abs(q)",
                    abs(ph) == g * abs(q),
                    ("content identity", rec["name"], hh),
                )
                require("common:172: D % 3", D % 3, "prime normal index")
            else:
                g = None
            bplus = sum((v for v in B if v > 0))
            bminus = -sum((v for v in B if v < 0))
            K = ell - hh - 1
            Bx = F(q, a**hh)
            val = r ** (hh + 1) * abs(Bx)
            old_cap = (F(b) ** K - c * (bplus + bminus)) / val if Bx else None
            new_cap = (F(b) ** K - c * x**K * max(bplus, bminus)) / val if Bx else None
            d = dict(
                original_prefix_covered=row["original_prefix_covered"],
                h=hh,
                ell=ell,
                extra=ell - 2 * hh - 1,
                norm_bits=bits(bplus + bminus),
                content_bits=bits(g) if g else None,
                value_bits=bits(val),
                modulus_bits=K * math.log2(b),
                old_cap_bits=bits(old_cap) if old_cap and old_cap > 0 else None,
                new_cap_bits=bits(new_cap) if new_cap and new_cap > 0 else None,
            )
            if ys is not None and hh + 1 < len(ys):
                S = sum((bi * ys[hh + 1 - i] for i, bi in enumerate(B)))
                require(
                    "common:189: S % 3 and S % b ** K == 0 and (S != 0)",
                    S % 3 and S % b**K == 0 and (S != 0),
                )
                Lp = len(ys) - 1
                xi_lo = ys[0] + F(M, a) * sum((e[n] * x**n for n in range(Lp)))
                width = c * x**Lp
                lhs = abs(S - xi_lo * r ** (hh + 1) * Bx)
                rhs = c * x**K * max(bplus, bminus) + r ** (hh + 1) * abs(Bx) * width
                require(
                    "common:195: lhs <= rhs",
                    lhs <= rhs,
                    ("sharpened pairing", rec["name"], hh),
                )
                d["S_bits"] = bits(S)
                d["slack_bits"] = bits(S) - K * math.log2(b)
            out.append(d)
        res.append(dict(name=rec["name"], rows=out))
        sample = [
            (
                o["h"],
                round(o["value_bits"], 1),
                o["content_bits"] and round(o["content_bits"], 1),
                o["old_cap_bits"] and round(o["old_cap_bits"]),
                o["new_cap_bits"] and round(o["new_cap_bits"]),
            )
            for o in out
            if o["h"] in (8, 16, 32, 48, 64, 96, 120, 128) or o is out[-1]
        ]
        print("B", rec["name"], len(out), sample, flush=True)
    OUT["B"] = res


def kernel_lattice(Cm, N):
    K = len(Cm)
    rows = [
        [Cm[k][i] for k in range(K)] + [1 if j == i else 0 for j in range(N)]
        for i in range(N)
    ]
    Hm = fmpz_mat(rows).hnf()
    out = []
    for rr in range(N):
        row = [int(Hm[rr, j]) for j in range(K + N)]
        if all((v == 0 for v in row[:K])):
            out.append(row[K:])
    return out


def siegel(e, a, b, M, h, K, ys=None):
    N = h + 1
    Cm = [[e[k - i] for i in range(N)] for k in range(h + 1, h + 1 + K)]
    window = fmpz_mat([[e[i + 1 + j] for j in range(K + 1)] for i in range(h)]).rank()
    L = kernel_lattice(Cm, N)
    Bm = fmpz_mat(L).lll()
    x, r, c = (F(b, a), F(a, b), F(M, a - b))
    vecs = [[int(Bm[i, j]) for j in range(N)] for i in range(Bm.nrows())]
    norms = [sum((abs(v) for v in beta)) for beta in vecs]
    d = dict(
        h=h,
        K=K,
        rank=len(vecs),
        window_full=window == K + 1,
        max_norm_bits=bits(max(norms)),
        median_norm_bits=bits(sorted(norms)[len(norms) // 2]),
    )
    lam = max(norms)
    cap = (F(b) ** K - c * x**K * lam) / (r ** (h + 1) * lam)
    d["cap_bits"] = bits(cap) if cap > 0 else None
    d["cap_exact"] = cap.as_integer_ratio()
    if ys is not None:
        w = [ys[h + 1 - i] for i in range(N)]
        S = [sum((bi * wi for bi, wi in zip(beta, w))) for beta in vecs]
        require(
            "common:238: all((s % b ** K == 0 for s in S))",
            all((s % b**K == 0 for s in S)),
        )
        d["source_zero"] = sum((s == 0 for s in S))
        d["nonzero_norm_bits"] = [bits(n) for n, s in zip(norms, S) if s]
        xi = (
            ys[0]
            + F(M, a) * sum((e[n] * x**n for n in range(len(ys) - 1)))
            + c * x ** (len(ys) - 1)
        )
        d["threshold_bits"] = bits(F(b) ** K / (xi * r ** (h + 1) + c * x**K))
        charges = []
        for beta, state in zip(vecs, S):
            q = sum(z * a ** (h - i) * b**i for i, z in enumerate(beta))
            Q = max(sum(z for z in beta if z > 0), -sum(z for z in beta if z < 0))
            price = xi * a * abs(q) / b ** (h + K + 1) + c * Q / a**K
            require(
                "exact ordinary full price bounds charge", price >= F(abs(state), b**K)
            )
            require("every actual paid row is source zero", price >= 1 or state == 0)
            charges.append(
                dict(price=price.as_integer_ratio(), normalized_source=state // b**K)
            )
        d["exact_prices"] = charges
        if window == K + 1:
            require("full digit window has nonzero source functional", any(S))

    return d


def part_c():
    res = []
    t1y, t1e = orbit(1, 3, 2, 1, 420)
    for h, K in [(40, 32), (60, 48), (100, 80), (150, 120), (200, 160)]:
        d = siegel(t1e, 3, 2, 1, h, K, t1y)
        d["name"] = "T1_1_actual"
        res.append(d)
        print("C", d, flush=True)
    t1y, t1e = orbit(81, 3, 2, 1, 320)
    for h, K in [(100, 80), (150, 120)]:
        d = siegel(t1e, 3, 2, 1, h, K, t1y)
        d["name"] = "T1_81_actual"
        res.append(d)
        print("C", d, flush=True)
    tm = tuple((i.bit_count() % 2 for i in range(520)))
    lcg = code_lcg(1, 520)
    for name, e in [("Thue_Morse", tm), ("lcg_1", lcg)]:
        for h, K, formal in [
            (64, 56, False),
            (100, 27, False),
            (150, 120, True),
            (200, 160, True),
            (250, 200, True),
        ]:
            d = siegel(e, 243, 128, 115, h, K)
            d["name"] = name
            d["formal_beyond_128"] = formal
            res.append(d)
            print("C", d, flush=True)
    OUT["C"] = res


def part_d():
    tm = tuple((i.bit_count() % 2 for i in range(4096)))
    res = []
    for a, b, M in [(243, 128, 115), (9, 8, 1), (2187, 2048, 1), (3, 2, 1)]:
        x = F(b, a)
        rows = []
        for k in range(2, 11):
            V = 2**k
            U = tm[:V]
            Vw = tm[V : 2 * V]
            ok = tm[2 * V : 3 * V] == Vw
            require("Thue-Morse repeated literal block", ok)
            n = 2 * V
            while n < len(tm) and tm[n] == tm[n - V]:
                n += 1
            w = F(n - V, V)
            gain = (
                n * math.log2(b)
                - 2 * V * math.log2(a)
                - math.log2(M / (1 - float(x)) + a)
            )
            rows.append(dict(V=V, square=ok, w=float(w), y0_bits_excluded=gain))
        res.append(dict(a=a, b=b, M=M, rows=rows))
        print(
            "D",
            a,
            b,
            [(r["V"], round(r["w"], 3), round(r["y0_bits_excluded"], 1)) for r in rows],
            flush=True,
        )
    OUT["D"] = res


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABCD"
    for p in which:
        globals()["part_" + p.lower()]()
    (TMP / ("first_test_%s.json" % which)).write_text(
        json.dumps(OUT, indent=1, default=str)
    )
    print("DONE", which)
