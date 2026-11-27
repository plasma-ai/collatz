"""Exact first tests for growing-order source-positive faces.

A numerical vertex selects a support.  Its rational solution, complete
integer kernel on that support, all contacts, full polynomial content,
and (on actual sources) integral charge and entire price are checked exactly.
Nothing here asserts an infinite source or a universal height bound.
"""

from checks import require
import json
from fractions import Fraction as Q
from math import ceil, comb, gcd, isqrt, log, log2
import random
from positive_tools import exact_positive_kernel
from arithmetic import Case, orbit, dot, kernel_lattice
from words import beatty, tri


def lg(x):
    x = Q(x)
    return log(x.numerator) - log(x.denominator) if x else None


def run(name, e, h, K, D, C=None):
    require("len(e) >= h + K + 1", len(e) >= h + K + 1)
    cols = []
    tags = []
    for d in range(1, D + 1):
        f = [(-1) ** i * comb(d, i) for i in range(d + 1)]
        for m in range(1, h + 2 - d):
            if C and sum((f[i] * C.ys[m + d - i] for i in range(d + 1))) <= 0:
                continue
            cols.append(
                [sum((f[i] * e[m + d + k - i] for i in range(d + 1))) for k in range(K)]
            )
            tags.append((m, d))
    mat = [[col[k] for col in cols] for k in range(K)]
    co, sep = exact_positive_kernel(mat)
    rec = dict(name=name, h=h, K=K, D=D, columns=len(cols))
    if co is None:
        return dict(rec, status="separator", separator=sep)
    supp = [j for j, z in enumerate(co) if z]
    v = [co[j] for j in supp]
    small = [[row[j] for j in supp] for row in mat]
    L = kernel_lattice(small, len(supp))
    require("len(L) == 1 and gcd(*L[0]) == 1", len(L) == 1 and gcd(*L[0]) == 1)
    require(
        "L[0] == v or L[0] == [-x for x in v]", L[0] == v or L[0] == [-x for x in v]
    )
    H = sum(v)
    Bmass = sum(map(abs, L[0]))
    delta = Q(min(v), H)
    bound = 1 + Q(Bmass, 2) * (1 + 1 / delta)
    require("H <= bound", H <= bound)
    B = [0] * (h + 1)
    for j in supp:
        m, d = tags[j]
        start = h + 1 - m - d
        require("0 <= start and start + d <= h", 0 <= start and start + d <= h)
        for i in range(d + 1):
            B[start + i] += co[j] * (-1) ** i * comb(d, i)
    content = gcd(*B)
    require("content > 0", content > 0)
    B = [x // content for x in B]
    require("gcd(*B) == 1", gcd(*B) == 1)
    require(
        "all((sum((B[i] * e[n - i] for i in range(h + 1))) == 0 for n in range(h + 1, h + K + 1)))",
        all(
            (
                sum((B[i] * e[n - i] for i in range(h + 1))) == 0
                for n in range(h + 1, h + K + 1)
            )
        ),
    )
    Qnorm = Q(sum(map(abs, B)) + abs(sum(B)), 2)
    margins = {}
    for key, (a, b, M) in dict(
        GE=(243, 128, 115),
        L110=(9, 8, 1),
        L11=(2187, 2048, 1),
        T1=(3, 2, 1),
        five=(5, 2, 1),
    ).items():
        x = Q(b, a)
        r = Q(a, b)
        val = sum((B[i] * x**i for i in range(h + 1))) * r ** (h + 1)
        require("val > 0", val > 0)
        margins[key] = round((K * log(b) - lg(val)) / K, 5)
    rec.update(
        status="face",
        support=len(supp),
        orders=sorted(set((tags[j][1] for j in supp))),
        H=H,
        logH=round(log(H), 5),
        Bmass=Bmass,
        delta=str(delta),
        bound_log=round(lg(bound), 5),
        polynomial_content=content,
        Q=str(Qnorm),
        word_value_margin=margins,
    )
    if C:
        S = dot(B, C.src(h))
        require("S > 0 and S % C.b ** K == 0", S > 0 and S % C.b**K == 0)
        charge = Q(S, C.b**K)
        price, value, tail = C.price(B, h, K)
        require("price >= charge >= 1", price >= charge >= 1)
        rec.update(
            charge=str(charge),
            price_log=lg(price),
            value_log=lg(value),
            tail_log=lg(tail),
            xi_log=lg(C.xi),
        )
    return rec


def main():
    rng = random.Random(11078)
    N = 270
    words = {
        "squares": [isqrt(n + 2) - isqrt(n + 1) for n in range(N)],
        "beatty_half": beatty(N),
        "triangular": tri(N),
        "random": [rng.randrange(2) for _ in range(N)],
    }
    for name, e in words.items():
        for K in (10, 20, 40, 80):
            print(json.dumps(run(name, e, 2 * K, K, ceil(log2(K + 1)))), flush=True)
    y0 = 2608289966896035103518189240573311
    ys, e = orbit(y0, 243, 128, 115, 18)
    C = Case("GE_actual", e, ys, 243, 128, 115, Q(y0 + 1))
    require("len(e) == 18", len(e) == 18)
    for h, K in ((8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)):
        print(
            json.dumps(run(C.name, e, h, K, min(h, ceil(log2(K + 1))), C)), flush=True
        )
    ys, e = orbit(1, 3, 2, 1, 250)
    xi = (
        1
        + Q(1, 3) * sum((v * Q(2, 3) ** j for j, v in enumerate(e)))
        + Q(2, 3) ** len(e)
    )
    C = Case("T1_actual", e, ys, 3, 2, 1, xi)
    for K in (70, 80, 90, 100, 110, 115, 118):
        print(json.dumps(run(C.name, e, 120, K, ceil(log2(K + 1)), C)), flush=True)


if __name__ == "__main__":
    main()
