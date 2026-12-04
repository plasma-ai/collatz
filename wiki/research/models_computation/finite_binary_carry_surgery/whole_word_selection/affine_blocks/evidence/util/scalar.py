"""Scalar block replacement, resonance fixtures, and bounded carry tests."""

import math
from fractions import Fraction as F

from .checks import require
from .ring import orbit


def word(ls, target=False):
    prefix = (2, 1) if target else (1, 2)
    return "".join(("1" + "0" * (a - 1) for l in ls for a in (*prefix, l)))


def case(ls):
    w = word(ls)
    v = word(ls, True)
    D, a = orbit(w)
    Dt, b = orbit(v)
    require(D == Dt and D > 0, "D == Dt and D > 0")
    s = D // math.gcd(D, a[0])
    src = [F(s * x, D) for x in a]
    dst = [F(s * x, D) for x in b]
    require(
        all((x.denominator == 1 for x in src)), "all((x.denominator == 1 for x in src))"
    )
    anchors = []
    t = 0
    for l in ls:
        anchors.append(src[t])
        t += l + 3
    require(dst[0] == F(29, 23) * src[0], "dst[0] == F(29, 23) * src[0]")
    require(max(anchors) >= F(s, 3), "max(anchors) >= F(s, 3)")
    require(
        max(src) == (9 * max(anchors) + 5 * s) / 4,
        "max(src) == (9 * max(anchors) + 5 * s) / 4",
    )
    require(
        max(dst) == (783 * max(anchors) + 667 * s) / 368,
        "max(dst) == (783 * max(anchors) + 667 * s) / 368",
    )
    require(
        (max(dst) < max(src)) == (max(anchors) > F(23 * s, 5)),
        "(max(dst) < max(src)) == (max(anchors) > F(23 * s, 5))",
    )
    require(
        all((x.denominator == 1 for x in dst)) == (src[0] % 23 == 0),
        "all((x.denominator == 1 for x in dst)) == (src[0] % 23 == 0)",
    )
    D2, b2 = orbit(v + v)
    sigma = 2 ** len(v) + 3 ** v.count("1")
    require(
        D2 == sigma * D and b2[0] == sigma * b[0],
        "D2 == sigma * D and b2[0] == sigma * b[0]",
    )
    require(
        all((F(s * x, D2) == dst[i % len(v)] for i, x in enumerate(b2))),
        "all((F(s * x, D2) == dst[i % len(v)] for i, x in enumerate(b2)))",
    )
    return {
        "ls": ls,
        "source": w,
        "target": v,
        "p": len(w),
        "k": w.count("1"),
        "D": D,
        "offset": s,
        "source_start": str(src[0]),
        "target_start": str(dst[0]),
        "source_min": str(min(src)),
        "target_min": str(min(dst)),
        "source_max": str(max(src)),
        "target_max": str(max(dst)),
        "source_min_over_offset": str(min(src) / s),
        "target_integral": all((x.denominator == 1 for x in dst)),
        "denominator_has_23": D % 23 == 0,
    }


def carry_edges(L, radius):
    states = range(-radius, radius + 1, 2)
    edges = []
    for c in states:
        for a in range(2, L - 1):
            for b in range(1, L - a):
                B = 9 + 3 * 2**a + 2 ** (a + b)
                z = 27 * c + 23 * (B - 29)
                if z % 2**L:
                    continue
                cp = z // 2**L
                if cp in states:
                    edges.append((c, a, b, L - a - b, cp))
    return edges


def check():
    fixtures = [case([1, 3]), case([2]), case([1, 3] + [2] * 9)]
    require(
        fixtures[0]["target_integral"]
        and F(fixtures[0]["target_max"]) < F(fixtures[0]["source_max"]),
        "fixtures[0]['target_integral'] and F(fixtures[0]['target_max']) < F(fixtures[0]['source_max'])",
    )
    require(
        fixtures[1]["source_max"] == fixtures[1]["target_max"],
        "fixtures[1]['source_max'] == fixtures[1]['target_max']",
    )
    require(
        fixtures[2]["denominator_has_23"] and (not fixtures[2]["target_integral"]),
        "fixtures[2]['denominator_has_23'] and (not fixtures[2]['target_integral'])",
    )
    require(
        F(fixtures[2]["source_min_over_offset"]) > 3,
        "F(fixtures[2]['source_min_over_offset']) > 3",
    )
    require(
        F(fixtures[2]["target_max"]) < F(fixtures[2]["source_max"]),
        "F(fixtures[2]['target_max']) < F(fixtures[2]['source_max'])",
    )
    pass
    for radius in (22, 44, 92):
        rows = []
        for L in range(4, 10):
            es = carry_edges(L, radius)
            rows.append(
                {
                    "L": L,
                    "edges": len(es),
                    "nonzero_inputs": len({e[0] for e in es if e[0]}),
                }
            )
        pass
    for t in (1, 2, 3):
        w = "1101" * t
        p, k = (len(w), w.count("1"))
        loc = [j for j, ch in enumerate(w) if ch == "1"]
        B = sum((3 ** (k - 1 - i) * 2**j for i, j in enumerate(loc)))
        mod = 2 ** (p + 1)
        X = (2**p - B) * pow(3**k, -1, mod) % mod
        require(X > 0 and X % 23 != 0, "X > 0 and X % 23 != 0")
        n = X
        seen = ""
        for _ in range(p):
            seen += str(n % 2)
            n = (3 * n + 1) // 2 if n % 2 else n // 2
        require(seen == w and n % 2 == 1, "seen == w and n % 2 == 1")
        pass
