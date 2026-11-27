"""Complete two/three-digit profiles and an independently enumerated witness."""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from . import cylinders as arithmetic
from .cylinders import require
from .matching import zero_matching
from .phases import add, mul, phase_polynomial, rectangles


def block_rectangles(bands, m, q):
    rects = []
    for b, (F, P) in enumerate(bands, 3):
        fs = defaultdict(lambda: [0] * q)
        ps = defaultdict(lambda: [0] * q)
        for a in F:
            fs[a % m][a // m % q] += 1
        for p in P:
            ps[p % m][p // m % q] += 1
        for u in fs.keys() & ps.keys():
            rects.append((b, u, fs[u], ps[u]))
    return rects


def scope_controls():
    rows = []
    for n in (16, 32, 64):
        b0 = 3
        while 2**b0 <= 432 * n + 4:
            b0 += 1
        bands = []
        for j in range(1, n + 1):
            b = b0 + j
            p = 2**b + 4
            a = p + 432 * j
            require(2**b <= p < a < 2 ** (b + 1), "2 ** b <= p < a < 2 ** (b + 1)")
            require(
                arithmetic.valuation(a) == arithmetic.valuation(p) == 2,
                "arithmetic.valuation(a) == arithmetic.valuation(p) == 2",
            )
            bands.append(([a // 4], [p // 4]))
        nu = n * (n - 1) * (n - 2)
        require(
            all((zero_matching(bands, m) == nu for m in (4, 36, 108))),
            "all((zero_matching(bands, m) == nu for m in (4, 36, 108)))",
        )
        rows.append(
            {
                "N": n,
                "B": b0 + n,
                "nu": nu,
                "two_digit_defect": 80 * nu,
                "three_digit_defect": 728 * nu,
            }
        )
    a, p, m = (30460, 32188, 108)
    require(
        all(
            (
                2**14 <= z < 2**15 and z % 3 == 1 and (arithmetic.valuation(z) == 2)
                for z in (a, p)
            )
        ),
        "all((2 ** 14 <= z < 2 ** 15 and z % 3 == 1 and (arithmetic.valuation(z) == 2) for z in (a, p)))",
    )
    require((a - p) % (4 * m) == 0, "(a - p) % (4 * m) == 0")
    aa, pp = ((25 * a + 4) // 8, (25 * p + 4) // 8)
    require(aa == 95188 and pp == 100588, "aa == 95188 and pp == 100588")
    require(
        arithmetic.valuation(aa) == arithmetic.valuation(pp) == 2,
        "arithmetic.valuation(aa) == arithmetic.valuation(pp) == 2",
    )
    require(
        (8 * p - 4) // 25 == 10300 and (8 * p - 4) % 25 == 0,
        "(8 * p - 4) // 25 == 10300 and (8 * p - 4) % 25 == 0",
    )
    require((8 * a - 4) % 25 == 1, "(8 * a - 4) % 25 == 1")
    require(
        (9 * 4 - 4) // 8 == (8 * 4 + 4) // 9 == 4,
        "(9 * 4 - 4) // 8 == (8 * 4 + 4) // 9 == 4",
    )
    return {
        "generic_band_controls": rows,
        "quinary_local_transport": {
            "a": a,
            "p": p,
            "m": m,
            "next": [aa, pp],
            "p_predecessor": 10300,
            "a_predecessor_integral": False,
        },
        "signed_cycle_anchor": 4,
    }


def profile(B, bands):
    values = []
    m = 4
    while True:
        nu = zero_matching(bands, m)
        values.append(nu)
        if nu == 0 or m >= 2 ** ((9 * B + 9) // 10):
            break
        m *= 3
    require(values[-1] == 0, ("finite sample not empty before coarse cut", B, m))
    values.extend([0] * 3)
    rows = []
    for ell, now in enumerate(values[:-3]):
        if not now:
            continue
        defects = {str(h): 3 ** (2 * h) * values[ell + h] - now for h in (1, 2, 3)}
        best = min(
            (
                (max(Fraction(0), Fraction(defects[str(h)], 3 ** (2 * h) * B * B)), h)
                for h in (2, 3)
            )
        )
        rows.append(
            {
                "ell": ell,
                "m": 4 * 3**ell,
                "nu": now,
                "next": [values[ell + h] for h in (1, 2, 3)],
                "scaled_defects": defects,
                "best_h": best[1],
                "best_toll_over_B2": str(best[0]),
            }
        )
    return {
        "B": B,
        "rows": rows,
        "one_digit_failures": sum((r["scaled_defects"]["1"] > 0 for r in rows)),
        "two_digit_failures": sum((r["scaled_defects"]["2"] > 0 for r in rows)),
        "three_digit_failures": sum((r["scaled_defects"]["3"] > 0 for r in rows)),
        "unrepaired_cells": [r for r in rows if Fraction(r["best_toll_over_B2"]) > 0],
    }


def witness(bands):
    m = 12
    edges = []
    for b, (F, P) in enumerate(bands, 3):
        by = defaultdict(list)
        for p in P:
            by[p % m].append(p)
        for a in F:
            for p in by.get(a % m, []):
                L, K = arithmetic.targets(b)
                require(
                    arithmetic.direct_future(4 * a, L),
                    "arithmetic.direct_future(4 * a, L)",
                )
                require(
                    arithmetic.direct_past(4 * p, K + 2),
                    "arithmetic.direct_past(4 * p, K + 2)",
                )
                edges.append({"b": b, "a": 4 * a, "p": 4 * p})
    literal = []
    for mm in (12, 36, 108):
        count = 0
        selected = [r for r in edges if (r["a"] - r["p"]) % (4 * mm) == 0]
        for tt in permutations(selected, 3):
            if len({r["a"] for r in tt}) == len({r["p"] for r in tt}) == 3:
                count += 1
        require(count == zero_matching(bands, mm), "count == zero_matching(bands, mm)")
        literal.append(count)
    require(literal == [20316, 4932, 204], "literal == [20316, 4932, 204]")
    G = phase_polynomial(rectangles(bands, m))
    require(
        G[0] == literal[0] and sum(G) == 27 * literal[1],
        "G[0] == literal[0] and sum(G) == 27 * literal[1]",
    )
    block_polynomials = {}
    for q in (9, 27):
        block_G = phase_polynomial(block_rectangles(bands, m, q))
        literal_G = [0] * 4
        for tt in permutations(edges, 3):
            if len({r["a"] for r in tt}) != 3 or len({r["p"] for r in tt}) != 3:
                continue
            term = [1, 0, 0, 0]
            for r in tt:
                c = q * int((r["a"] - r["p"]) % (4 * m * q) == 0) - 1
                term = mul(term, [1, c, 0, 0])
            literal_G = add(literal_G, term)
        require(block_G == literal_G, "block_G == literal_G")
        require(
            sum(block_G) == q**3 * zero_matching(bands, q * m),
            "sum(block_G) == q ** 3 * zero_matching(bands, q * m)",
        )
        block_polynomials[str(q)] = block_G
    result = {
        "B": 31,
        "past_threshold": "K_b+2",
        "moduli": [12, 36, 108],
        "counts": literal,
        "G_at_12": G,
        "one_digit_defect": 9 * literal[1] - literal[0],
        "two_digit_defect": 81 * literal[2] - literal[0],
        "edges": edges,
        "block_polynomials": block_polynomials,
    }
    return result
