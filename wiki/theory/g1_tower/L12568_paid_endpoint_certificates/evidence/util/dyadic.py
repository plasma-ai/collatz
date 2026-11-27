"""Explicit source-induced dyadic endpoint branch; exact finite replay.

The tail is independent of the word and of C; its integral carries and
ambient norm are not. A changing finite realizer is never an actual source.
All checks remain active with python -O.
"""

import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import arithmetic as ft
from . import arithmetic as rs
from . import arithmetic as scan
from .arithmetic import CHECK

HERE = Path(__file__).resolve().parents[1] / "assets"
checks = 0


def require(value, message):
    global checks
    checks += 1
    if not CHECK.check(message, bool(value)):
        raise RuntimeError(message)


def vp2(n):
    return (abs(n) & -abs(n)).bit_length() - 1 if n else math.inf


def branch(c, C, m, b=3):
    d = m - 1
    N = 2 * d
    D = 2**N
    rho = Q(2, b)
    # k*2^(d-N)=-1 modulo b, so the dual is the TOP head / b.
    k = -pow(2, N - d, b) % b
    if k > b // 2:
        k -= b
    require((k * pow(2, d, b) + pow(2, N, b)) % b == 0, "head phase")
    require(
        (
            C * b ** (N - 1)
            + sum(cc * 2**ell * b ** (N - 1 - ell) for ell, cc in enumerate(c[:N]))
        )
        % D
        == 0,
        "fixed source congruence",
    )
    tau = []
    for ell in range(N):
        if ell < d:
            t = k * 2**ell * b ** (d - ell - 1)
        elif ell == d:
            t = (D + k * 2**d) // b
            require(b * t == D + k * 2**d, "head integral dyadic numerator")
        else:
            t = (k * 2**ell * pow(pow(b, ell + 1 - d, D), -1, D)) % D
            if t > D // 2:
                t -= D
        tau.append(t)
        require(
            t % D == (k * 2**ell * pow(b, d - ell - 1, D)) % D, "universal dyadic phase"
        )
    require(
        all((b * tau[ell + 1] - 2 * tau[ell]) % D == 0 for ell in range(N - 1)),
        "dyadic clock recurrence",
    )
    require((-2 * tau[-1]) % D == 0, "terminal clock recurrence")
    if b == 3:
        require(tau[-1] == D // 2, "native terminal tail is exactly one half")
        require(Q(tau[d], D) - Q(1, 3) == Q(k, 3 * 2**d), "forced head error")
    fs = [[1] + [0] * (N - 1), c[:N], ft.conv(c, c, N)]
    columns = [(j, a) for j in range(3) for a in range(m if j == 0 else m - 1)]
    h = [-int(j == 0 and a == d) for j, a in columns]
    integer_extension = []
    raw = []
    for (j, a), hh in zip(columns, h):
        rhs = Q(k * b ** (d - a) * 2**a * (-C) ** j, b * D)
        jt = Q(sum(fs[j][ell - a] * tau[ell] for ell in range(a, N)), D)
        u = rhs - Q(hh, b) - jt
        require(u.denominator == 1, "entire column integral lift")
        integer_extension.append(int(u))
        raw.append(rhs / rho**a)
    scalar = Q(k * b ** (d - 1), D)
    require(
        all(x == scalar * (-C) ** j for x, (j, a) in zip(raw, columns)),
        "ambient source dual",
    )
    norm2 = sum(x * x for x in raw)
    require(
        norm2 == scalar**2 * ((d + 1) + d * C * C + d * C**4), "complete raw dual norm"
    )
    # Complete first and second endpoint identities, with no deleted block.
    ss = []
    z = 1
    for cc in c[:N]:
        z += cc
        ss.append(z)
    literal = all(z > 0 and z & (z - 1) == 0 for z in ss)
    s2 = ft.conv(ss, ss, N)
    tt = tau + [0, 0]
    pruned = [0, 0]
    active = [0, 0]
    for a in range(m - 1):
        t1 = sum(c[ell] * tt[a + ell] for ell in range(N - a))
        t2 = sum(fs[2][ell] * tt[a + ell] for ell in range(N - a))
        ep = sum(ss[ell] * (tt[a + ell] - tt[a + ell + 1]) for ell in range(N - a))
        ep2 = sum(
            s2[ell] * (tt[a + ell] - 2 * tt[a + ell + 1] + tt[a + ell + 2])
            for ell in range(N - a)
        )
        require(ep == t1 + tt[a], "first difference endpoint identity")
        require(ep2 == t2 + 2 * t1 + tt[a], "second difference endpoint identity")
        cuts = (
            [0] + [ell for ell in range(1, N - a) if ss[ell] != ss[ell - 1]] + [N - a]
        )
        require(
            sum(
                ss[left] * (tt[a + left] - tt[a + right])
                for left, right in itertools.pairwise(cuts)
            )
            == ep,
            "all complete constant blocks",
        )
        for j in (1, 2):
            for ell in range(N - a):
                cc = fs[j][ell]
                if not cc:
                    continue
                active[j - 1] += 1
                if a + ell + vp2(cc) + vp2(k) >= N:
                    require(cc * tt[a + ell] % D == 0, "dyadic cutoff term is integral")
                    pruned[j - 1] += 1
    if literal:
        E = 0
        for ell, cc in enumerate(c[:N]):
            if cc:
                require(
                    vp2(cc) == E, "whole deposit valuation retains prior even clock"
                )
                E = ss[ell].bit_length() - 1
    return {
        "m": m,
        "b": b,
        "C": str(C),
        "N": N,
        "k": k,
        "tau": [str(x) for x in tau],
        "denominator": str(D),
        "columns": columns,
        "integer_extension": [str(x) for x in integer_extension],
        "raw_norm_squared": str(norm2),
        "raw_log2_norm": ft.lg(norm2) / 2,
        "terminal_tail": str(Q(tau[-1], D)),
        "head": str(Q(tau[d], D)),
        "literal_power_staircase": literal,
        "integral_terms": pruned,
        "total_terms": active,
        "c": c[:N],
    }


def finite_realizer(c, N, b=3):
    total = 1 + sum(c[:N])
    require(total > 0 and total & (total - 1) == 0, "literal realizer prefix")
    T = N + total.bit_length() - 1
    mod = 2**T
    C = (
        -sum(
            cc * pow(2, ell, mod) * pow(pow(b, ell, mod), -1, mod)
            for ell, cc in enumerate(c[:N])
        )
        % mod
    )
    if not C:
        C = mod
    return C, T


def main():
    out = {}
    unit = json.loads((HERE / "unit_scalar.json").read_text())
    cu, Cu = unit["c"], int(unit["C"])
    actual, Ccheck = scan.integer_source(Cu - 1, len(cu))
    require(
        Ccheck == Cu and actual == cu,
        "unchanged unit source by direct ordinary iteration",
    )
    cx, Cx = scan.integer_source(27, 140)
    cn, Cn = ft.nonliteral(140)
    for name, c, C in (("unit327", cu, Cu), ("x27", cx, Cx), ("nonliteral3", cn, Cn)):
        for m in (33, 43, 56):
            row = branch(c, C, m)
            row["source"] = name
            row["same_fixed_C"] = True
            out[f"{name}:{m}"] = row
            print(
                json.dumps(
                    {
                        k: row[k]
                        for k in (
                            "source",
                            "m",
                            "raw_log2_norm",
                            "terminal_tail",
                            "literal_power_staircase",
                            "integral_terms",
                            "total_terms",
                        )
                    }
                ),
                flush=True,
            )
    for name, c in (
        ("half_clock", ft.half_clock(140)),
        ("four_block", rs.four_block(140)),
    ):
        for m in (33, 43, 56):
            C, T = finite_realizer(c, 2 * m - 2)
            row = branch(c, C, m)
            row.update(
                source=name,
                same_fixed_C=False,
                finite_realizer_bits=C.bit_length(),
                prefix_letters=T,
            )
            out[f"{name}:{m}"] = row
            print(
                json.dumps(
                    {
                        k: row[k]
                        for k in (
                            "source",
                            "m",
                            "raw_log2_norm",
                            "finite_realizer_bits",
                            "terminal_tail",
                        )
                    }
                ),
                flush=True,
            )
    controls = (
        ("native_cycle", [2**ell for ell in range(140)], 3, 3),
        (
            "signed_cycle",
            [2 ** (ell // 2) if ell % 2 == 0 else 0 for ell in range(140)],
            -9,
            3,
        ),
        (
            "quinary_cycle",
            [
                7 * 8 ** ((ell - 2) // 2) if ell >= 2 and ell % 2 == 0 else 0
                for ell in range(140)
            ],
            4,
            5,
        ),
    )
    for name, c, C, b in controls:
        row = branch(c, C, 33, b)
        row["source"] = name
        out[f"{name}:33"] = row
        print(
            json.dumps(
                {
                    k: row[k]
                    for k in (
                        "source",
                        "m",
                        "b",
                        "raw_log2_norm",
                        "terminal_tail",
                        "literal_power_staircase",
                    )
                }
            ),
            flush=True,
        )
    # The same universal tail really is used across all native input sources.
    for m in (33, 43, 56):
        tails = [r["tau"][m:] for r in out.values() if r["m"] == m and r["b"] == 3]
        require(all(t == tails[0] for t in tails), "word-independent native tail")
    retained = json.loads((HERE / "dyadic_branch.json").read_text())["records"]
    require(
        json.loads(json.dumps(out)) == retained,
        "every retained exact dyadic column and endpoint",
    )
    print(f"{checks} EXPLICIT DYADIC BRANCH CHECKS PASS", flush=True)


if __name__ == "__main__":
    main()
