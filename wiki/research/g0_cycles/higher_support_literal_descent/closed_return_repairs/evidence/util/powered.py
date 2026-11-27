"""All-period fixed-mean censuses and arbitrary-power common-chart classification."""

from collections import Counter
from fractions import Fraction as F
from math import gcd

from native import minimum_bound
from words import (after, literal, require, smooth_denominator, valuation_two,
                   value)


def mean_census(b, k, a):
    top = minimum_bound(b, k, a)
    cycles, longest, steps_total = [], 0, 0
    for z in range(1, top + 1, 2):
        x, seen, xs, es = z, set(), [], []
        while x >= z and x not in seen:
            require(len(es) < 1000000 and x.bit_length() <= 20000,
                    "fixed-mean census resolved within guards")
            seen.add(x)
            xs.append(x)
            n = 3 * x + b
            e = (n & -n).bit_length() - 1
            require(e >= 1, "fixed-mean exact odd edge")
            es.append(e)
            x = n >> e
        if x == z:
            cycles.append(dict(phases=xs, word=es, minimum=z,
                               requested_mean=(k * sum(es) == a * len(es))))
        longest = max(longest, len(es))
        steps_total += len(es)
    summary = dict(forcing=b, mean=[a, k], minimum_bound=top,
                   tested_minima=(top + 1) // 2, longest_orbit=longest,
                   total_steps=steps_total, unresolved=[])
    return cycles, summary


def phases(cycles, length):
    out = []
    for row in cycles:
        if not row["requested_mean"]:
            continue
        for j, x in enumerate(row["phases"]):
            w = row["word"][j:] + row["word"][:j]
            common = gcd(length, len(w))
            out.append(dict(x=x, word=w * (length // common), power=len(w) // common,
                            primitive_period=len(w), minimum=row["minimum"]))
    return out


def power(affine, n):
    out = F(1), F(0)
    for _ in range(n):
        out = after(affine, out)
    return out


def negative_orbit(z):
    if z >= 0:
        return dict(status="nonnegative", start=str(z), prefix=[])
    if z.denominator % 2 == 0 or z.numerator % 2 == 0:
        return dict(status="not odd 2-adic", start=str(z))
    seen, xs, es, x = {}, [], [], z
    while True:
        require(len(es) < 20000 and abs(x.numerator).bit_length() <= 20000,
                "negative orbit fully resolved")
        if x >= 0:
            return dict(status="nonnegative", start=str(z), prefix=es)
        if x in seen:
            j = seen[x]
            return dict(status="closed", start=str(z), prefix=es[:j], word=es[j:],
                        period=len(xs) - j, total=sum(es[j:]), cycle=list(map(str, xs[j:])))
        seen[x] = len(xs)
        xs.append(x)
        n = 3 * x + 1
        require(n != 0, "negative orbit nonzero numerator")
        e = valuation_two(n)
        require(e >= 1, "negative exact branch")
        es.append(e)
        x = n / 2**e


def classification(expected, mean_summaries):
    bc, bsum = mean_census(6487, 5, 8)
    cc, csum = mean_census(781, 1, 2)
    require([bsum, csum] == mean_summaries, "complete all-period census domains and termination")
    require(dict(Counter(len(r["word"]) for r in bc if r["requested_mean"])) ==
            {5: 7, 10: 497, 15: 1, 20: 65, 30: 13, 40: 5, 50: 2, 60: 1},
            "all B-mean primitive periods")
    require(dict(Counter(len(r["word"]) for r in cc if r["requested_mean"])) ==
            {1: 1, 5: 25, 10: 4, 15: 2, 20: 2}, "all C-mean primitive periods")
    bs, cs = phases(bc, 10), phases(cc, 5)
    require((len(bs), len(cs)) == (7070, 236), "complete fixed-point phase sets")
    j = 70025 * 781 - 83 * 6487
    core = j
    for p in (2, 3):
        while core % p == 0:
            core //= p
    require((j, core) == (expected["normalizer"], expected["odd_core"]), "normalizer core")
    lookup = {}
    for c in cs:
        lookup.setdefault(6487 * c["x"] % core, []).append(c)
    maps = {"A": (F(531441, 131072), F(607537, 131072)),
            "B": (F(59049, 65536), F(70025, 65536)), "C": (F(243, 1024), F(83, 1024))}
    rows = []
    for b in bs:
        for c in lookup.get(781 * b["x"] % core, []):
            u, t = F(781 * b["x"] - 6487 * c["x"], j), F(70025 * c["x"] - 83 * b["x"], j)
            if u <= 0 or not (smooth_denominator(u) and smooth_denominator(t)):
                continue
            chart = u, t
            for label, phase in (("B", b), ("C", c)):
                require(after(chart, power(maps[label], phase["power"])) ==
                        after(literal(phase["word"]), chart), "complete powered loop identity")
            orb = negative_orbit(value(chart, F(-607537, 400369)))
            rows.append(dict(T=list(map(str, chart)), B=b, C=c, A_orbit=orb))
    require(len(rows) == 20, "exact common smooth chart count")
    require(rows == [{k: r[k] for k in ("T", "B", "C", "A_orbit")}
                     for r in expected["charts"]], "every classified chart and exact A orbit")
    survivors = []
    for row in rows:
        orb = row["A_orbit"]
        if orb["status"] != "closed":
            continue
        require(orb["prefix"] == [] and (orb["period"], orb["total"]) == (24, 34),
                "A-compatible physical phase cycle")
        require(row["B"]["primitive_period"] == 20 and row["C"]["primitive_period"] == 10,
                "B and C physical cycle periods")
        chart = tuple(map(F, row["T"]))
        require(after(chart, power(maps["A"], 2)) == after(literal(orb["word"]), chart),
                "actual complete A squared loop")
        survivors.append(chart)
    require(set(survivors) == {(F(1), F(0)), (F(3, 2), F(1, 2)), (F(9, 4), F(5, 4)),
                              (F(27, 8), F(19, 8)), (F(81, 16), F(65, 16)),
                              (F(8), F(1)), (F(6), F(1)), (F(9), F(2)),
                              (F(27, 4), F(7, 4)), (F(81, 8), F(25, 8))},
            "ten physical charts and no other A-compatible chart")
