"""Exact adversarial checks of the joint source-index and extension ledger."""

from checks import require
import json
from math import gcd
from fractions import Fraction as F
from lattice import orbit, Case, kernel_lattice, dot, rows
from flint import fmpz_mat


def bezout(vals):
    co = [0] * len(vals)
    g = 0
    for i, v in enumerate(vals):
        aa, bb = (g, v)
        x0, x1, y0, y1 = (1, 0, 0, 1)
        while bb:
            t = aa // bb
            aa, bb = (bb, aa - t * bb)
            x0, x1 = (x1, x0 - t * x1)
            y0, y1 = (y1, y0 - t * y1)
        if aa < 0:
            aa, x0, y0 = (-aa, -x0, -y0)
        co = [z * x0 for z in co]
        co[i] += y0
        g = aa
    require("dot(co, vals) == g", dot(co, vals) == g)
    return (g, co)


def combine(co, L):
    return [sum((c * z[i] for c, z in zip(co, L))) for i in range(len(L[0]))]


def kernel_on(L, v):
    c = kernel_lattice([[dot(z, v) for z in L]], len(L))
    return [combine(z, L) for z in c]


def step(C, h, k, verbose=False):
    D = C.contact(h, k)
    n = h + 1
    s = C.src(h)
    L = kernel_lattice(D, n)
    R = kernel_on(L, s)
    source = [dot(z, s) for z in L]
    gamma, co = bezout(source)
    f = [C.e[h + k + 1 - i] for i in range(n)]
    Lp = kernel_on(L, f)
    Rp = kernel_on(R, f) if R else []
    gamma_new = gcd(*(dot(z, s) for z in Lp)) if Lp else 0
    d = gcd(*(dot(z, f) for z in L))
    j = gcd(*(dot(z, f) for z in R)) if R else 0
    rankdrop = len(L) - len(Lp)
    rec = dict(
        h=h,
        K=k,
        d=d,
        j=j,
        gamma=gamma,
        gamma_new=gamma_new,
        rankdrop=rankdrop,
        source_rankdrop=int(gamma != 0) - int(gamma_new != 0),
    )
    if not gamma:
        require("j == d and len(L) == len(R)", j == d and len(L) == len(R))
        rec["branch"] = "source_zero"
    elif d == 0:
        require(
            "Lp and gamma_new == gamma and (j == 0)",
            Lp and gamma_new == gamma and (j == 0),
        )
        rec["branch"] = "redundant_contact"
    elif j == 0:
        require("gamma_new == 0", gamma_new == 0)
        rec["branch"] = "source_killed"
    else:
        require(
            "j % d == 0 and gamma_new * d == gamma * j",
            j % d == 0 and gamma_new * d == gamma * j,
        )
        require("j % C.b == 0", j % C.b == 0)
        t = combine(co, L)
        tau = dot(t, f)
        require("gcd(j, tau) == d", gcd(j, tau) == d)
        multiplier = j // d
        rg, rco = bezout([dot(z, f) for z in R])
        w = combine(rco, R)
        require("rg == j and dot(w, f) == j", rg == j and dot(w, f) == j)
        lift = [multiplier * x - tau // d * y for x, y in zip(t, w)]
        require(
            "dot(lift, f) == 0 and dot(lift, s) == gamma_new",
            dot(lift, f) == 0 and dot(lift, s) == gamma_new,
        )
        raw = C.price(lift, h, k + 1)[0]
        if Rp:
            a, b, M = (C.a, C.b, C.M)
            ratio = C.xi * (a - b) * F(a) ** (k + 2) / (M * F(b) ** (h + k + 2))
            den, num = (ratio.denominator, ratio.numerator)

            def emb(z):
                return [den * x for x in z] + [num * C.q(z, h)]

            embs = [emb(z) for z in Rp]
            red = rows(fmpz_mat(embs).lll())
            redcoef = [[x // den for x in z[:-1]] for z in red]
            for rep in range(3):
                for z, ez in zip(redcoef, red):
                    el = emb(lift)
                    c = round(F(dot(el, ez), dot(ez, ez)))
                    lift = [x - c * y for x, y in zip(lift, z)]
            require(
                "dot(lift, f) == 0 and dot(lift, s) == gamma_new",
                dot(lift, f) == 0 and dot(lift, s) == gamma_new,
            )
        value = C.price(lift, h, k + 1)
        require(
            "value[0] >= F(abs(gamma_new), C.b ** (k + 1))",
            value[0] >= F(abs(gamma_new), C.b ** (k + 1)),
        )
        rec.update(
            branch="regular",
            multiplier=multiplier,
            normalized_charge=F(gamma_new, C.b ** (k + 1)),
            raw_price=raw,
            price=value[0],
            value=value[1],
            tail=value[2],
            q=C.q(lift, h),
        )
    return rec


def main():
    reports = []
    counts = {}
    examples = {}
    num = 0
    for a, b, M in ((3, 2, 1), (3, 2, 3), (9, 8, 1), (243, 128, 115)):
        for y0 in (1, 2, 3, 5, 8, 13, 31, 63, 127):
            ys, e = orbit(y0, a, b, M, 20)
            C = Case("actual", e, ys, a, b, M, F(y0) + F(M, a - b))
            for h in range(1, min(7, len(e) // 2)):
                for k in range(h + 1):
                    if h + k + 1 >= len(e):
                        continue
                    z = step(C, h, k)
                    num += 1
                    key = z["branch"]
                    counts[key] = counts.get(key, 0) + 1
                    examples.setdefault(key, dict(a=a, b=b, M=M, y0=y0, **z))
    require(
        "all branch coverage",
        counts
        == {
            "regular": 355,
            "redundant_contact": 54,
            "source_killed": 71,
            "source_zero": 6,
        },
    )
    reports.append(
        dict(test="all_branches", checks=num, counts=counts, examples=examples)
    )
    ys, e = orbit(8, 3, 2, 1, 5)
    C = Case("singular", e, ys, 3, 2, 1, F(9))
    reports.append(dict(test="redundant", **step(C, 1, 0)))
    ys, e = orbit(1, 3, 2, 1, 250)
    C = Case(
        "T1_actual",
        e,
        ys,
        3,
        2,
        1,
        F(ys[0])
        + F(1, 3) * sum((e[j] * F(2, 3) ** j for j in range(len(e))))
        + F(2, 3) ** len(e),
    )
    for K in (70, 80, 90, 100, 110, 115, 118):
        reports.append(dict(test="T1_extension", **step(C, 120, K)))
    y0 = 2608289966896035103518189240573311
    ys, e = orbit(y0, 243, 128, 115, 30)
    require("len(e) == 18", len(e) == 18)
    C = Case("GE_actual", e, ys, 243, 128, 115, F(y0 + 1))
    for h, K in ((8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)):
        if h + K + 1 < len(e):
            reports.append(dict(test="GE_extension", **step(C, h, K)))
        else:
            reports.append(
                dict(test="GE_extension", h=h, K=K, branch="unguarded_next_digit")
            )
    ys, e = orbit(1, 3, 2, 1, 20)
    C = Case("T1", e, ys, 3, 2, 1, F(2))
    h = 1
    B1 = kernel_lattice(C.contact(h, h), h + 1)[0]
    B2 = [0] + B1
    require(
        "dot(B1, [e[3 - i] for i in range(2)]) != 0",
        dot(B1, [e[3 - i] for i in range(2)]) != 0,
    )
    family = [B1 + [0], [0] + B1, B2]
    rank = fmpz_mat(family).rank()
    require("rank == 2 < 3", rank == 2 < 3)
    reports.append(
        dict(test="degenerate_pair_counterexample", e=e[:5], B1=B1, B2=B2, rank=rank)
    )
    for ell in (15, 16, 17, 18):
        reports.append(
            dict(
                test="GE_value_unit",
                ell=ell,
                value=F(243 * (y0 + 1), 128**ell),
                paid=243 * (y0 + 1) < 128**ell,
            )
        )
    for z in reports:
        print(
            json.dumps(z, default=lambda v: str(v) if isinstance(v, F) else v),
            flush=True,
        )


if __name__ == "__main__":
    main()
