"""Source-only lower-envelope constructor over all balanced rotation subsets.

This exhausts nonempty subsets with the one fixed balanced shift convention.
It does not claim exhaustive integer shifts or ordinary-unit coverage.
"""

import json
from fractions import Fraction as F
from math import gcd
from output_paths import OUTPUT_DIR

from rounding_graphs import canon, cell, cycle, need, primitive
from rotation_exchange import profiles, word


def relation(e, pp, support, h, m, b):
    """Telescope actual source rows along a selected envelope strand."""
    k, a = len(e), sum(e)
    d = 2**a - m**k
    hh = tuple(t - min(h) for t in h)
    pp = [tuple(t - min(h) for t in p) for p in pp]
    chosen = [next(j for j in support if pp[j][i] == hh[i]) for i in range(k)]
    weights = []
    s = 0
    for i, t in enumerate(e):
        weights.append(m ** (k - 1 - i) * 2**s)
        s += t
    coeffs = [F(0)] * k
    last = chosen[-1]
    coeffs[last] += F(2) ** pp[last][0]
    for i, j in enumerate(chosen):
        prev = chosen[i - 1]
        coeffs[(i + prev) % k] += F(m * weights[i], d) * F(2) ** pp[prev][i]
        coeffs[(i + j) % k] -= F(m * weights[i], d) * F(2) ** pp[j][i]
    coeffs = [z / F(2) ** hh[0] for z in coeffs]
    ys = cycle(word(e, hh), m, b)
    xs = cycle(e, m, b)
    need(
        sum(c * x for c, x in zip(coeffs, xs)) == ys[0], "actual source-row telescoping"
    )
    return {
        "chosen": chosen,
        "coefficients": list(map(str, coeffs)),
        "nonzero_source_phases": sum(bool(c) for c in coeffs),
    }


def run(name, e, m, b, q):
    k, a = len(e), sum(e)
    d = 2**a - m**k
    mod = abs(d) // gcd(abs(d), abs(b * q))
    pp = profiles(e)
    xs = cycle(e, m, b)
    need(min(xs) > 0 and b * d > 0, "positive inverse of normalized forcing domain")
    weights = []
    s = 0
    for i, t in enumerate(e):
        weights.append(m ** (k - 1 - i) * 2**s)
        s += t
    hs = [None] * (1 << k)
    seen = set()
    hits = {}
    distinct = admitted = rotations = 0
    for mask in range(1, 1 << k):
        bit = mask & -mask
        j = bit.bit_length() - 1
        prev = mask ^ bit
        h = pp[j] if not prev else tuple(min(u, v) for u, v in zip(hs[prev], pp[j]))
        hs[mask] = h
        normalized = tuple(t - h[0] for t in h)
        if normalized in seen:
            continue
        seen.add(normalized)
        distinct += 1
        lo = min(h)
        hh = tuple(t - lo for t in h)
        ch = sum(w * 2**t for w, t in zip(weights, hh))
        if ch % mod:
            continue
        admitted += 1
        v = word(e, h)
        need(min(v) >= 1, "positive envelope exponents including seam")
        if canon(v) == canon(e):
            rotations += 1
            continue
        ys = cycle(v, m, b)
        need(max(ys) < max(xs), "strict lower maximum from source envelope")
        need(all(q % y.denominator == 0 for y in ys), "whole determinant admission")
        support = [j for j in range(k) if mask >> j & 1]
        pv = primitive(v)
        if len(pv) == 1:
            continue
        rec = {
            "word": pv,
            "support": support,
            "height": hh,
            "C_h": ch,
            "clock_root": b * q * ch // d,
            "values": list(map(str, cycle(pv, m, b))),
            "conductor": ys[0].denominator,
            "max": str(max(ys)),
            "source_relation": relation(e, pp, support, h, m, b),
        }
        key = canon(v)
        if key not in hits or len(support) < len(hits[key]["support"]):
            hits[key] = rec
    out = {
        "name": name,
        "source": e,
        "m": m,
        "b": b,
        "q": q,
        "D": d,
        "modulus": mod,
        "subsets": (1 << k) - 1,
        "distinct_profiles": distinct,
        "admitted": admitted,
        "rotations": rotations,
        "hits": list(hits.values()),
    }
    print(
        name,
        "subsets",
        (1 << k) - 1,
        "profiles",
        distinct,
        "admitted",
        admitted,
        "classes",
        len(hits),
        "supports",
        [len(r["support"]) for r in hits.values()],
        flush=True,
    )
    return out


def main():
    tests = [
        ("retainedQ13", (1,) * 12 + (2, 3, 7), 3, 1, 13),
        ("retainedQ1", (1,) * 12 + (2, 3, 7), 3, 1, 1),
        ("five13", (1, 1, 5), 5, 1, 1),
        ("five17", (1, 3, 3), 5, 1, 1),
        ("minus5", (1, 2), 3, -1, 1),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ("hard5", (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2), 3, 5, 1),
    ]
    for b, k, a in ((59, 6, 10), (281, 4, 11), (233, 8, 13)):
        for j, w in enumerate(cell(3, b, k, a)):
            tests.append((f"cell{b}_{j}", w, 3, b, 1))
    rows = [run(*t) for t in tests]
    (OUTPUT_DIR / "minimum_constructor.json").write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
