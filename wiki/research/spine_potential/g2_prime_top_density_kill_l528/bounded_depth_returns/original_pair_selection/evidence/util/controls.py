"""Exact checks for expanded dyadic collision budgets and native controls."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from .pairs import check, core, data, prefixes, v2


def collision_checks():
    tests = collisions = 0
    rows = []
    for n in list(core.SOURCES) + [4591, 6811]:
        rr = [
            r
            for r in prefixes(n)
            if r["X"] % 2 and r["D"] == 3 * r["depth"] and r["depth"] <= 3
        ]
        if len(rr) < 2:
            rows.append(dict(n=n, eligible=len(rr), budgets=[]))
            continue
        cstar = 1 + max(F(r["C"], 3 ** r["s"]) for r in rr)
        pmax = max(F(3 ** r["s"], 2 ** r["N"]) for r in rr)
        finite_lambda = n + cstar - 1
        check(2 * len(rr) - 1 <= finite_lambda * pmax, "distinct odd-state height")
        budgets = []
        for b in range(7):
            rank = 0
            for r in range(1, min(z["s"] for z in rr) + 1):
                if len(rr) * (b + 1) > 2 * 3 ** (r - 1):
                    rank = r
            if not rank or 2 * 3 ** (rank - 1) <= b:
                continue
            modulus = 3**rank
            forced = F(modulus, 1) / (cstar * pmax * (1 + 2**b))
            source_bound = (finite_lambda + 1 / pmax) / (2 * cstar)
            check(forced < source_bound, "source scale ceiling for generic guarantee")
            unconditional_bound = F(n * len(rr), 2 * len(rr) - 1)
            check(
                forced < unconditional_bound <= F(2 * n, 3),
                "finite source ceiling without a completion premise",
            )
            check(F(b + 1, 1 + 2**b) <= F(2, 3), "clock enlargement efficiency")
            lifted = [
                (i, k, pow(2, k, modulus) * z["X"] % modulus)
                for i, z in enumerate(rr)
                for k in range(b + 1)
            ]
            local = 0
            for u, v in combinations(lifted, 2):
                if u[2] != v[2]:
                    continue
                i, ki = u[:2]
                j, kj = v[:2]
                check(i != j, "self-collision excluded by multiplicative order")
                if i > j:
                    i, j, ki, kj = j, i, kj, ki
                d = rr[j]["N"] - rr[i]["N"] + ki - kj
                quality = data(rr[i], rr[j], d)[3]
                check(quality >= forced, "full-price collision quality")
                local += 1
            check(local > 0, "pigeonhole collision exists")
            tests += 1
            collisions += local
            budgets.append(
                dict(
                    B=b,
                    R=rank,
                    forced=str(forced),
                    source_bound=str(source_bound),
                    unconditional_bound=str(unconditional_bound),
                    collisions=local,
                )
            )
        rows.append(dict(n=n, eligible=len(rr), budgets=budgets))
    return dict(budgets=tests, collisions=collisions, rows=rows)


def control_checks():
    tests = zero = 0
    witnesses = []
    for p, sign, n in ((3, 1, 27), (3, -1, 5), (5, 1, 5), (5, 1, 13)):
        x, s, c = n, 0, 0
        rr = []
        for nn in range(1, 25):
            odd = x % 2
            if odd:
                c = p * c + sign * 2 ** (nn - 1)
                s += 1
            x = (p * x + sign) // 2 if odd else x // 2
            rr.append(dict(N=nn, X=x, s=s, C=c))
            check(2**nn * x == p**s * n + c, "native actual prefix")
        for u, v in combinations(rr, 2):
            o = v["s"] - u["s"]
            if o <= 0:
                continue
            cseg = (v["C"] - p**o * u["C"]) // 2 ** u["N"]
            check(cseg != 0, "nonempty signed deposit")
            for d in (-10, -1, 0, 1, 10, v["N"] - u["N"]):
                dp, dm = max(d, 0), max(-d, 0)
                delta = 2**dp - 2**dm * p**o
                a = p ** u["s"] * delta
                b = delta * u["C"] - 2 ** (u["N"] + dm) * cseg
                e = a * n + b
                check(
                    e == 2 ** (u["N"] + dp) * u["X"] - 2 ** (v["N"] + dm) * v["X"],
                    "native pair identity",
                )
                g = gcd(a, b)
                if not e:
                    zero += 1
                    if len(witnesses) < 6:
                        witnesses.append(
                            dict(
                                p=p,
                                sign=sign,
                                n=n,
                                N=[u["N"], v["N"]],
                                d=d,
                                A=a // g,
                                B=b // g,
                            )
                        )
                    continue
                oddg = g // 2 ** v2(g)
                check(oddg <= p ** u["s"] * abs(cseg), "native content ceiling")
                q = F(2 ** v2(e // g), (abs(a) + abs(b)) // g)
                check(
                    q <= F(2 ** v2(e) * abs(cseg), abs(delta)),
                    "native raw leading-height bound",
                )
                check(q <= n, "integer consumer in control map")
                tests += 1
    return dict(nonzero_checks=tests, cycle_zero_rows=zero, zero_witnesses=witnesses)
