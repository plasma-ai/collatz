"""Finite connection failures and the bounded-discrepancy square calibration."""

from fractions import Fraction as F
from math import gcd, lcm

from words import (after, carry, cycle, decode, literal, odd_part,
                   primitive_period, require, value)
from powered import power


def connection(u, r, v, k, a):
    q = after(u, r)
    if k < 1 or a < k or q[0] / v[0] != F(3**k, 2**a):
        return None
    word = decode(2**a * q[1] - 3**k * v[1], k, a)
    if word is not None:
        require(q == after(literal(word), v), "complete connection identity")
    return word


def scope_examples(data):
    square = data["parent_square"]
    w, u, v, p = [square[key] for key in ("W", "U", "V", "P")]
    require(w + u + w + v == square["source_word"] and w + p == square["target_word"],
            "square actual word parsing")
    require(2 * carry(p) == carry(u) + carry(v), "connector carry average")
    require(len(u) == len(v) == len(p) and sum(u) == sum(v) == sum(p), "connector counts")
    # C(U)=3^8+2^alpha*C(U_tail), and likewise for V and P.  P's
    # first exponent is alpha+1.  Carries do not depend on their last letter.
    require(carry(u[1:]) + carry(v[1:]) == 4 * carry(p[1:]), "all endpoint carry identity")
    source, target, b = square["source_word"], square["target_word"], square["forcing"]
    xs, zs = cycle(source, b), cycle(target, b)
    h, a = len(target), sum(target)
    ds = [sum((source + source)[i:i + h]) - a for i in range(len(source))]
    mus = [(F(2)**ds[i] * xs[(i + h) % len(xs)] - xs[i]) / b for i in range(len(xs))]
    require(max(map(abs, ds)) == 1 and max(odd_part(mu.denominator) for mu in mus) == square["mu_odd"],
            "low height and failed normalized difference admission")
    require(all(x.denominator == 1 for x in xs + zs), "square full native admission")
    require(zs[0] == (xs[0] + xs[h]) / 2 == square["target_start"], "actual square half target")
    require(min(xs) / b == F(square["source_min"]), "square calibration minimum")

    test = data["two_interiors"]
    t, sc = tuple(map(F, test["T"])), tuple(map(F, test["SC"]))
    sa = F(168205, 18432), F(197965, 18432)
    pa, pc, hc = [1, 1, 1, 2, 2], test["PC"], test["HC"]
    a = F(531441, 131072), F(607537, 131072)
    b = F(59049, 65536), F(70025, 65536)
    c = F(243, 1024), F(83, 1024)
    require(after(literal(pc), t) == sc and after(sc, c) == after(literal(hc), sc),
            "C entry and full interior")
    runs = []
    for n in range(31):
        r = after(b, power(c, n))
        runs.append(dict(n=n, direct=connection(t, r, t, 5 * n + 10, 10 * n + 16),
                         exit=connection(t, r, sc, 5 * n + 10 - len(pc), 10 * n + 16 - sum(pc))))
    require(runs == test["C_runs_B"], "all thirty-one C-run connection tests")
    forward, reverse, exit_b, exit_a = [], [], [], []
    for s in range(1, 9):
        for r in range(9):
            word = connection(sc, after(power(c, r), power(a, s)), sa,
                              12 * s + 5 * r + len(pc) - len(pa),
                              17 * s + 10 * r + sum(pc) - sum(pa))
            if word is not None:
                forward.append(dict(A=s, C=r, word=word))
            word = connection(sa, after(power(a, r), power(c, s)), sc,
                              5 * s + 12 * r + len(pa) - len(pc),
                              10 * s + 17 * r + sum(pa) - sum(pc))
            if word is not None:
                reverse.append(dict(C=s, A=r, word=word))
    for r in range(1, 13):
        for s in range(1, 13):
            ret = after(power(b, s), power(c, r))
            word = connection(t, ret, sc, 5 * r + 10 * s - len(pc), 10 * r + 16 * s - sum(pc))
            if word is not None:
                exit_b.append(dict(C=r, B=s, word=word))
            word = connection(sa, ret, sc, 5 * r + 10 * s + len(pa) - len(pc),
                              10 * r + 16 * s + sum(pa) - sum(pc))
            if word is not None:
                exit_a.append(dict(C=r, B=s, word=word))
    require(len(forward) == test["A_to_C_count"] and forward[0] == test["A_to_C_bridge"],
            "finite successful A-to-C bridges")
    require((reverse, exit_b, exit_a) == (test["C_to_A"], test["C_B_exit"], test["C_B_to_A"]),
            "finite missing exit connections")


def crossing_and_factor(data):
    for census in data["censuses"]:
        b = census["b"]
        for row in census["cycles"]:
            w, xs = row["word"], row["phases"]
            if len(w) % 2 or sum(w) % 2:
                continue
            v, a = len(w) // 2, sum(w) // 2
            d0, ep = 2**a - 3**v, 2**a + 3**v
            ds = [sum((w + w)[i:i + v]) - a for i in range(len(w))]
            ms = [F(2)**ds[i] * xs[(i + v) % len(w)] - xs[i] for i in range(len(w))]
            nus = [(F(2)**ds[i] * xs[(i + v) % len(w)] + xs[i]) / b for i in range(len(w))]
            require(all(ms), "nonzero primitive aligned gaps")
            crossings = 0
            for i, d in enumerate(ds):
                require(ms[(i + 1) % len(w)] == (3 * ms[i] + b * (F(2)**d - 1)) / 2**w[i],
                        "aligned difference recurrence")
                if ms[i] < 0 < ms[(i + 1) % len(w)]:
                    crossings += 1
                    require(d > 0 and -3 * ms[i] < b * (2**d - 1), "strict crossing bound")
                    mu = -ms[i] / b
                    if odd_part(mu.denominator) == 1:
                        require(mu.denominator == 1 and mu.numerator % 2 and d >= 3,
                                "integral normalized crossing")
                    e, f = (w * 3)[i:i + v], (w * 3)[i + v:i + 2 * v]
                    require(2**d * carry(f) - carry(e) == mu * ep, "two incident carry identity")
                    require(d0 * xs[(i + v) % len(w)] == b * (carry(f) - mu * F(2)**(a - d)),
                            "full actual light admission")
                    if d == 3 and mu == 1:
                        require(e[:2] == [2, 1], "forced heavy prefix")
            require(crossings % 2 == 1, "odd number of oriented crossings")
            if gcd(b, xs[0]) == 1:
                require(all(odd_part((m / b).denominator) == 1 for m in ms) == (gcd(b, ep) == 1),
                        "coprime-native difference admission")
                require(all(odd_part(nu.denominator) == 1 for nu in nus) == (gcd(b, d0) == 1),
                        "coprime-native sum admission")
    rows = next(c["cycles"] for c in data["censuses"] if c["b"] == 251)
    row = next(r for r in rows if r["period"] == 50)
    xs, w = row["phases"], row["word"]
    require(row["min"] > 251 and gcd(row["min"], 251) == 1, "native251 source guards")
    d0, ep = 2**40 - 3**25, 2**40 + 3**25
    require(d0 == 252223018333 and d0 % 251 == 0 and gcd(ep, 251) == 1, "half-split admission")
    require(gcd(50, 80) == 10 and 2**8 - 3**5 == 13 and 13 % 251 != 0, "finest split differs")
    for k, a in ((25, 40), (10, 16), (5, 8)):
        require(not any(k % r["period"] == 0 and a == r["total"] * (k // r["period"])
                        for r in rows), "no positive target at stated split counts")
    for i in range(50):
        for length in range(1, 50):
            factor = (w + w)[i:i + length]
            d = 2**sum(factor) - 3**length
            if d <= 0 or all(e == 2 for e in factor):
                continue
            require((xs[(i + length) % 50] - xs[i]) % d != 0, "no eligible actual closing factor")
            require((251 * carry(factor)) % d != 0, "word-coordinate factor criterion agrees")
