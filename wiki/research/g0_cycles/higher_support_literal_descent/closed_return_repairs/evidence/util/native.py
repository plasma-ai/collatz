"""Complete bounded-period censuses and source-paid changed-count returns."""

from fractions import Fraction as F
from math import gcd

from words import (after, carry, cycle, orbit, primitive_period, require,
                   smooth_denominator, valuation_two)


def minimum_bound(b, k, a):
    require(2**a > 3**k and b > 0, "positive minimum-bound domain")

    def possible(z):
        return 2**a * z**k <= (3 * z + b)**k

    lo, hi = 0, 1
    while possible(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if possible(mid):
            lo = mid
        else:
            hi = mid
    return lo


def bounded_census(b, period):
    top, kb, ab = max((minimum_bound(b, k, (3**k).bit_length()), k, (3**k).bit_length())
                      for k in range(1, period + 1))
    rows = []
    for z in range(1, top + 1, 2):
        x, word, phases = z, [], []
        for _ in range(period):
            phases.append(x)
            numerator = 3 * x + b
            e = (numerator & -numerator).bit_length() - 1
            require(e >= 1, "exact odd native step")
            word.append(e)
            x = numerator >> e
            if x == z:
                rows.append(dict(min=z, max=max(phases), period=len(word),
                                 total=sum(word), word=word, phases=phases, gcd=gcd(z, b)))
                break
            if x < z:
                break
    return dict(b=b, max_period=period, bound=top, binding_counts=[kb, ab],
                cycles=sorted(rows, key=lambda r: (r["period"], r["max"])))


def censuses(data):
    require([(d["b"], d["max_period"]) for d in data["censuses"]] ==
            [(53, 17), (59, 6), (125, 74), (251, 50)], "complete declared census domains")
    for expected in data["censuses"]:
        actual = bounded_census(expected["b"], expected["max_period"])
        require(actual == expected, "complete native census including every word")


def crossing_data(row, b):
    w, xs = row["word"], row["phases"]
    k, a = len(w), sum(w)
    require(k % 2 == a % 2 == 0, "half crossing domain")
    v, a = k // 2, a // 2
    ds = [sum((w + w)[i:i + v]) - a for i in range(k)]
    ms = [(F(2)**ds[i] * xs[(i + v) % k] - xs[i]) / b for i in range(k)]
    for i, e in enumerate(w):
        require(ms[(i + 1) % k] == (3 * ms[i] + F(2)**ds[i] - 1) / 2**e,
                "actual difference recurrence")
    return [(ms[i], ds[i]) for i in range(k) if ms[i] < 0 < ms[(i + 1) % k]]


def terminal_and_boundary(data):
    tables = {d["b"]: d["cycles"] for d in data["censuses"]}
    require([(r["period"], r["min"], r["max"]) for r in tables[53]] ==
            [(1, 53, 53), (17, 103, 757)], "native53 terminal except fixed point")
    require([(r["period"], r["max"]) for r in tables[59]] ==
            [(1, 59), (6, 559), (6, 571), (6, 751), (6, 775), (6, 967), (6, 1399)],
            "native59 least nonfixed cycle")
    require([(r["period"], r["min"], r["max"]) for r in tables[251]] ==
            [(1, 251, 251), (40, 91, 15787), (50, 1445, 319051)],
            "native251 above-forcing distinction")
    even = [r for r in tables[125] if r["period"] % 2 == 0]
    require([(r["period"], r["total"]) for r in even] == [(4, 8), (8, 16), (74, 118)],
            "all native125 even primitive periods")
    require([crossing_data(r, 125) for r in even] ==
            [[(F(-7, 25), 1)], [(F(-1), 4)], [(F(-1), 3)]],
            "no smaller native125 minimal half crossing")
    source = even[-1]
    start_index = source["phases"].index(12133)
    w = source["word"][start_index:] + source["word"][:start_index]
    xs = source["phases"][start_index:] + source["phases"][:start_index]
    v = len(w) // 2
    require(xs[v] == 1501 and xs[0] == 8 * xs[v] + 125, "original surgery boundary")
    e, f = w[:v], w[v:]
    require(e[35] == f[35] == 1, "erased common step")
    shortened = e[:35] + e[36:] + f[:35] + f[36:]
    erasure = data["erasure"]
    require(shortened == erasure["source_word"], "erasure derives from actual source")
    ys = cycle(shortened, 125)
    d = 2**58 - 3**36
    require(d == int(erasure["D0"]) and ys[36] == F(erasure["light"]), "new fixed point")
    require(ys[0] == 8 * ys[36] + 125, "retained minimal boundary")
    require(xs[v + 35] == 5323 and sum(f[:35]) == 54, "actual erased row and prefix")
    require(ys[36] == 1501 - F(3 * 2**53 * (5323 + 125), d), "unpaid determinant identity")
    require(gcd(d, 5448) == 1 and ys[36].denominator == d, "full failure of native admission")
    require(F(5 * 899 + 89093 * 125, 131072) == 85 < 125, "positive chart can cross forcing")
    require(F(9 * 1445 + 41 * 251, 256) == 91 < 251, "second forcing counterexample")


def point_returns(data):
    require(len(data["point_returns"]) == 5, "two native repairs and three ordinary controls")
    for row in data["point_returns"]:
        m, b, x = row["multiplier"], row["forcing"], int(row["source_anchor"])
        source, target = row["source_word"], row["target_word"]
        xs, actual = orbit(m, b, x)
        require(actual == source, "entire actual source word and seam")
        require(primitive_period(source) == len(source), "original point source primitive")
        u, t = map(F, row["T"])
        z = u * x + b * t
        require(z.denominator == 1 and z.numerator % 2, "integer odd point target")
        zs, actual = orbit(m, b, int(z))
        require(actual == target and zs == row["target_phases"], "entire actual target")

        def affine(word):
            c = a = 0
            for e in word:
                c, a = m * c + 2**a, a + e
            return F(m**len(word), 2**a), F(b * c, 2**a)

        sf, tf, chart = affine(source), affine(target), (u, b * t)
        alpha = u * (tf[0] - 1) / (sf[0] - 1)
        require(alpha == F(row["alpha"]), "residual multiplier")
        residual = after(tf, chart)
        require((residual[0] - u, residual[1] - b * t) ==
                (alpha * (sf[0] - 1), alpha * sf[1]), "full source-paid residual identity")
        require((after(tf, chart) == after(chart, sf)) == row["functional_semiconjugacy"],
                "functional conjugacy is a different condition")
        if b in (125, 251):
            require(smooth_denominator(u) and smooth_denominator(t) and u > 0 and t > 0,
                    "smooth positive native charts")
            require(len(target) < len(source) and min(zs) > 0, "positive changed-count descent")
            four = row["four_phase"]
            require(xs[:4] == four["phases"], "four consecutive actual source phases")
            require(F(sum(c * y for c, y in zip(four["coefficients"], xs[:4])),
                      four["denominator"]) == z, "four-phase target expression")
        if m == 5:
            require(len(target) == len(source) == 3 and (max(xs), max(zs)) == (43, 83),
                    "control seam identity does not imply rank descent")
