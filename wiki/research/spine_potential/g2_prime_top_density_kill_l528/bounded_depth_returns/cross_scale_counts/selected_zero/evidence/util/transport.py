"""Integral inverse transport with literal intervals and history budgets."""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from . import cylinders as arithmetic
from .cylinders import require
from .phases import add, mul, phase_polynomial, rectangles


def branch(p, target):
    choices = []
    for d in (2, 3):
        if (2 * p - 1) % 3**d == 0:
            old = 2**d * ((2 * p - 1) // 3**d)
            if old >= 4 and arithmetic.direct_past(old, target - d):
                choices.append((d, old))
    require(len(choices) == 1, (p, target, choices))
    return choices[0]


def transport(B, m, bands):
    require(m % (4 * 27) == 0, "m % (4 * 27) == 0")
    edges = []
    future_map, past_map = ({}, {})
    split_band = []
    lost_past = []
    for b, (F, P) in enumerate(bands, 3):
        L, K = arithmetic.targets(b)
        pd = defaultdict(list)
        for pn in P:
            pd[pn % m].append(pn)
        for an in F:
            for pn in pd.get(an % m, []):
                a, p = (4 * an, 4 * pn)
                d, pp = branch(p, K)
                require((2 * a - 1) % 3**d == 0, "(2 * a - 1) % 3 ** d == 0")
                aa = 2**d * ((2 * a - 1) // 3**d)
                mm = m * 2 ** (d + 1) // 3**d
                require(aa >= 4 and pp >= 4, "aa >= 4 and pp >= 4")
                require(
                    arithmetic.valuation(aa) == arithmetic.valuation(pp) == d,
                    "arithmetic.valuation(aa) == arithmetic.valuation(pp) == d",
                )
                require(
                    arithmetic.direct_future(aa, L + d + 1),
                    "arithmetic.direct_future(aa, L + d + 1)",
                )
                require(
                    arithmetic.direct_past(pp, K - d),
                    "arithmetic.direct_past(pp, K - d)",
                )
                require(
                    Fraction(aa - pp, 4 * mm) == Fraction(a - p, 4 * m),
                    "Fraction(aa - pp, 4 * mm) == Fraction(a - p, 4 * m)",
                )
                require(
                    Fraction(4 * mm, Fraction(2 ** (d + 1) * 2**b, 3**d))
                    == Fraction(4 * m, 2**b),
                    "Fraction(4 * mm, Fraction(2 ** (d + 1) * 2 ** b, 3 ** d)) == Fraction(4 * m, 2 ** b)",
                )
                require(
                    future_map.setdefault(a, aa) == aa,
                    "future_map.setdefault(a, aa) == aa",
                )
                require(
                    past_map.setdefault(p, pp) == pp, "past_map.setdefault(p, pp) == pp"
                )
                ab, pb = (aa.bit_length() - 1, pp.bit_length() - 1)
                row = {
                    "b": b,
                    "a": a,
                    "p": p,
                    "d": d,
                    "a_old": aa,
                    "p_old": pp,
                    "m_old": mm,
                    "q": (an - pn) // m,
                    "old_bands": [ab, pb],
                    "future_target": L + d + 1,
                    "past_target": K - d,
                }
                if ab != pb and len(split_band) < 4:
                    split_band.append(row)
                if (
                    not arithmetic.direct_past(pp, arithmetic.targets(pb)[1])
                    and len(lost_past) < 4
                ):
                    lost_past.append(row)
                edges.append(row)
    require(
        len(set(future_map.values())) == len(future_map),
        "len(set(future_map.values())) == len(future_map)",
    )
    require(
        len(set(past_map.values())) == len(past_map),
        "len(set(past_map.values())) == len(past_map)",
    )
    literal = None
    if len(edges) <= 30:
        old_G, new_G = ([0] * 4, [0] * 4)
        for tt in permutations(edges, 3):
            old_ok = len({r["a"] for r in tt}) == len({r["p"] for r in tt}) == 3
            new_ok = len({r["a_old"] for r in tt}) == len({r["p_old"] for r in tt}) == 3
            require(old_ok == new_ok, "old_ok == new_ok")
            if old_ok:
                term_old, term_new = ([1, 0, 0, 0], [1, 0, 0, 0])
                for r in tt:
                    c = 3 * int(r["q"] % 3 == 0) - 1
                    q_new = (r["a_old"] - r["p_old"]) // (4 * r["m_old"])
                    c_new = 3 * int(q_new % 3 == 0) - 1
                    term_old = mul(term_old, [1, c, 0, 0])
                    term_new = mul(term_new, [1, c_new, 0, 0])
                old_G, new_G = (add(old_G, term_old), add(new_G, term_new))
        require(
            old_G == new_G == phase_polynomial(rectangles(bands, m)),
            "old_G == new_G == phase_polynomial(rectangles(bands, m))",
        )
        literal = old_G
    result = {
        "B": B,
        "m": m,
        "edges": len(edges),
        "literal_G": literal,
        "split_band": split_band,
        "past_budget_failure": lost_past,
    }
    return result
