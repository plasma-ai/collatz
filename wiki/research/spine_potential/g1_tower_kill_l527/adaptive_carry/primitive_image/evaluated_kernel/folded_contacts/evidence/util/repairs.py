"""Exact first tests of explicit forms; never a maximum over all directions.

All values are checked against the one compatible formal source. Fractions,
full coefficient gcds, and both local and original roots are retained.
"""

from checks import require
import argparse
import json
import sys
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
from flint import fmpq as Q, fmpq_mat, ctx

ctx.threads = 1
sys.set_int_max_str_digits(0)
OUT = Path(__file__).resolve().parents[1] / "output"


def val2(n):
    n = abs(int(n))
    require(n, "n")
    return (n & -n).bit_length() - 1


def residue(x, mod):
    return int(x.p) * pow(int(x.q), -1, mod) % mod


def primitive(U, V):
    den = int(U.q) * int(V.q) // gcd(int(U.q), int(V.q))
    u, v = (int(U * den), int(V * den))
    g = gcd(u, v)
    require(g, "g")
    return (u // g, v // g, den, g)


def source(ds, H):
    C = odds = t = 0
    for d in ds:
        for _ in range(d):
            C = 3 * C + (1 << t)
            odds += 1
            t += 1
            if t == H:
                return -C * pow(3**odds, -1, 1 << H) % (1 << H)
        t += 1
        if t == H:
            return -C * pow(3**odds, -1, 1 << H) % (1 << H)
    raise ArithmeticError("not enough source letters")


def make_tape(family, anchor):
    if family == "tm":
        ds = [4]
        for i in range(2000):
            ds.append(ds[-1] + 1 + (i.bit_count() & 1))
    else:
        ds = [4 + i + i // 2 for i in range(2001)]
    a, b, t = (1, 0, 0)
    for d in ds[:anchor]:
        for _ in range(d):
            a, b = (3 * a, 3 * b + (1 << t))
            t += 1
        t += 1
    return (ds, (a, b, t))


def record(U, V, Fval, mod, D, prefix, sourceval):
    u, v, den, g = primitive(U, V)
    value = (u * Fval + v) % mod
    require(value, "increase precision")
    local_precision = val2(value)
    a, b, t = prefix
    AA = -(3**D) * a * u
    BB = -(3**D) * (b + (1 << t)) * u + (1 << t + D) * v
    full_g = gcd(AA, BB)
    A, B = (AA // full_g, BB // full_g)
    original_value = (A * sourceval + B) % mod
    require(original_value, "original_value")
    prec = val2(original_value)
    require(
        prec == local_precision + t + D - val2(full_g),
        "prec == local_precision + t + D - val2(full_g)",
    )
    require(gcd(A, B) == 1, "gcd(A, B) == 1")
    h = log2(abs(A) + abs(B))
    root = Fraction(-B, A) if A else None
    localroot = Fraction(v, 3**D * u) if u else None
    return dict(
        prec=prec,
        height=h,
        surplus=prec - h,
        surplus_floor=prec - (abs(A) + abs(B)).bit_length(),
        local_prec=local_precision,
        local_surplus=local_precision - log2(abs(u) + abs(v)),
        A=str(A),
        B=str(B),
        U=str(u),
        V=str(v),
        evaluation_content=str(g),
        denominator=str(den),
        prefix_content=str(full_g),
        original_root=str(root),
        local_bank_root=str(localroot),
        original_integer_root=bool(root and root > 0 and (root.denominator == 1)),
        local_integer_root=bool(
            localroot and localroot > 0 and (localroot.denominator == 1)
        ),
    )


def rectangular():
    mod = 1 << 22000
    allrows = []
    for anchor in [12, 20, 40]:
        ds, pre = make_tape("tm", anchor)
        D = ds[anchor]
        e = [sum(ds[anchor + 1 : anchor + k + 1]) - D * k for k in range(200)]
        z = 2 * Q(2, 3) ** D
        f = [Q(2, 3) ** x for x in e]
        zp = [z**j for j in range(61)]
        Fv = (
            sum(
                (
                    residue(f[k] * z**k, mod)
                    for k in range(200)
                    if e[k] + k * (D + 1) < 22000
                )
            )
            % mod
        )
        require(e[-1] + 199 * (D + 1) >= 22000, "e[-1] + 199 * (D + 1) >= 22000")
        sv = source(ds, 22000)
        for N in [8, 16, 24, 32, 40]:
            ev = [
                zp[i] * sum((f[k] * zp[k] for k in range(N - i + 1)))
                for i in range(N + 1)
            ]
            rows = []
            for c in range(2, min(10, N - 1) + 1):
                for j in range(c, N + 1):
                    support = list(range(c)) + [j]
                    matrix = fmpq_mat(
                        [
                            [f[k - i] for i in support[1:]]
                            for k in range(N + 1, N + c + 1)
                        ]
                    )
                    rhs = fmpq_mat([[-f[k]] for k in range(N + 1, N + c + 1)])
                    sol = matrix.solve(rhs)
                    coeff = [Q(1)] + [sol[i, 0] for i in range(c)]
                    require(
                        all(
                            (
                                sum((x * f[k - i] for x, i in zip(coeff, support))) == 0
                                for k in range(N + 1, N + c + 1)
                            )
                        ),
                        "all((sum((x * f[k - i] for x, i in zip(coeff, support))) == 0 for k in range(N + 1, N + c + 1)))",
                    )
                    U = sum((x * zp[i] for x, i in zip(coeff, support)))
                    V = -sum((x * ev[i] for x, i in zip(coeff, support)))
                    row = record(U, V, Fv, mod, D, pre, sv)
                    prediction = (
                        (N + c + 1) * (D + 1)
                        + e[N + 1]
                        + sum(
                            (
                                e[N + r + 1 - i] - e[N + r - i]
                                for r, i in enumerate(support[1:], 1)
                            )
                        )
                    )
                    require(
                        row["local_prec"] == prediction,
                        "row['local_prec'] == prediction",
                    )
                    row.update(anchor=anchor, D=D, N=N, c=c, j=j)
                    rows.append(row)
            allrows += rows
            best = max(rows, key=lambda x: x["surplus"])
            low = max((x for x in rows if x["j"] == x["c"]), key=lambda x: x["surplus"])
            print(
                "rect",
                anchor,
                N,
                "count",
                len(rows),
                "best",
                best["c"],
                best["j"],
                round(best["surplus"], 3),
                "low_degree",
                low["c"],
                round(low["surplus"], 3),
                flush=True,
            )
    (OUT / "rectangular.json").write_text(json.dumps(allrows))


def two_point():
    mod = 1 << 24000
    t = Q(2, 3)
    D = 4
    z = 2 * t**D
    Q0 = t**3
    q = Q0**2
    u0 = Q0 * t * z * z
    u1 = Q0 * u0
    kap = t * z
    ds, pre = make_tape("p2", 0)
    sv = source(ds, 24000)
    e = lambda k: k * (k + 1) // 2 + k // 2 * ((k + 1) // 2)
    Fv = (
        sum(
            (
                residue(t ** e(k) * z**k, mod)
                for k in range(200)
                if e(k) + (D + 1) * k < 24000
            )
        )
        % mod
    )
    gs = [[q ** (k * (k - 1) // 2) * u**k for k in range(100)] for u in [u0, u1]]
    require(
        (
            sum((residue(x, mod) for x in gs[0]))
            + residue(kap, mod) * sum((residue(x, mod) for x in gs[1]))
            - Fv
        )
        % mod
        == 0,
        "(sum((residue(x, mod) for x in gs[0])) + residue(kap, mod) * sum((residue(x, mod) for x in gs[1])) - Fv) % mod == 0",
    )
    rows = []
    for L in [4, 8, 12, 16, 20, 24, 28]:
        now = []
        shifts = [0, L // 4, L // 2, L]
        for n0 in range(L + 1):
            for m0, m1 in (
                [(0, 0)]
                + [(s, s) for s in shifts[1:]]
                + [(s, 0) for s in shifts[1:]]
                + [(0, s) for s in shifts[1:]]
            ):
                ns = [n0, L - n0]
                hs = [L + m0, L + m1]
                cp = [Q(1)]
                for u, n, h in zip([u0, u1], ns, hs):
                    for s in range(h + 1, h + n + 1):
                        v = u * q**s
                        cp = [
                            (cp[k] if k < len(cp) else Q(0))
                            - (v * cp[k - 1] if k else Q(0))
                            for k in range(len(cp) + 1)
                        ]
                qc = [x * q ** (-k * (k + 1) // 2) for k, x in enumerate(cp)]
                require(len(qc) == L + 1, "len(qc) == L + 1")
                vals = []
                for gi, n, h in zip(gs, ns, hs):
                    require(
                        all(
                            (
                                sum((qc[k] * gi[j - k] for k in range(L + 1))) == 0
                                for j in range(h + 1, h + n + 1)
                            )
                        ),
                        "all((sum((qc[k] * gi[j - k] for k in range(L + 1))) == 0 for j in range(h + 1, h + n + 1)))",
                    )
                    vals.append(
                        sum((qc[k] * sum(gi[: h - k + 1]) for k in range(L + 1)))
                    )
                U = sum(qc)
                V = -(vals[0] + kap * vals[1])
                row = record(U, V, Fv, mod, D, pre, sv)
                row.update(L=L, n0=n0, n1=L - n0, m0=m0, m1=m1)
                now.append(row)
        rows += now
        best = max(now, key=lambda x: x["surplus"])
        base = next((x for x in now if x["n0"] == L // 2 and x["m0"] == x["m1"] == 0))
        print(
            "two",
            L,
            "count",
            len(now),
            "best",
            best["n0"],
            best["m0"],
            best["m1"],
            best["prec"],
            round(best["height"], 3),
            round(best["surplus"], 3),
            "base",
            round(base["surplus"], 3),
            flush=True,
        )
    (OUT / "two_point.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["rect", "two"])
    mode = p.parse_args().mode
    {"rect": rectangular, "two": two_point}[mode]()
