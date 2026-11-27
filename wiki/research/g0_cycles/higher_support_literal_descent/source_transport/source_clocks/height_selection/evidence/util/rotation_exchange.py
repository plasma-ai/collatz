"""Two-row exchanges among exact source-rotation height profiles.

No target is input. Internal and seam inequalities are imposed on both
complementary words; the entire odd determinant controls admission.
"""

import json
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from output_paths import OUTPUT_DIR

from rounding_graphs import canon, cell, cycle, need, primitive


def powers(h):
    return [F(2) ** t for t in h]


def profiles(e):
    k, a = len(e), sum(e)
    s = [0]
    for t in e:
        s.append(s[-1] + t)
    return [
        tuple(
            s[(i + j) % k] + ((i + j) // k) * a - s[i] - (j * a // k) for i in range(k)
        )
        for j in range(k)
    ]


def word(e, h):
    return tuple(e[i] + h[(i + 1) % len(e)] - h[i] for i in range(len(e)))


def unpack(e, h, m, b, q, original):
    v = word(e, h)
    need(min(v) >= 1, "positive target word")
    pv = primitive(v)
    ys = cycle(pv, m, b)
    need(q % ys[0].denominator == 0, "full determinant admission")
    accepted = (
        min(ys) > 0
        and len(pv) > 1
        and canon(pv) != canon(e)
        and (len(pv), max(ys)) < original
    )
    return accepted, {
        "h": h,
        "word": pv,
        "values": list(map(str, ys)),
        "conductor": ys[0].denominator,
    }


def run(name, e, m=3, b=1, q=1, shifts=(-2, -1, 0, 1, 2)):
    k, a = len(e), sum(e)
    xs = cycle(e, m, b)
    original = k, max(xs)
    d = 2**a - m**k
    mod = abs(d) // gcd(abs(d), abs(b * q))
    pp = profiles(e)
    weights = []
    s = 0
    for i, t in enumerate(e):
        weights.append(m ** (k - 1 - i) * 2**s)
        s += t
    need(
        all(word(e, h) == e[j:] + e[:j] for j, h in enumerate(pp)), "rotation profiles"
    )
    ordinary_input = xs[0].denominator == 1
    cut = k // 2
    counts = {
        "pairs": 0,
        "left": 0,
        "right": 0,
        "matches": 0,
        "valid": 0,
        "admitted_meet_join": 0,
        "meet_join_pairs": 0,
    }
    hits = {}
    meet_examples = []
    for r, s in combinations(range(k), 2):
        for shift in shifts:
            f, g = pp[r], tuple(t + shift for t in pp[s])
            lo = min(f + g)
            f, g = tuple(t - lo for t in f), tuple(t - lo for t in g)
            cf = sum(w * 2**t for w, t in zip(weights, f))
            cg = sum(w * 2**t for w, t in zip(weights, g))
            admitted_start = cf % mod == cg % mod == 0
            if ordinary_input and q == 1:
                need(admitted_start, "ordinary input supplies both admitted rotations")
            dd = [w * (2**v - 2**u) for w, u, v in zip(weights, f, g)]
            mn = tuple(min(u, v) for u, v in zip(f, g))
            mx = tuple(max(u, v) for u, v in zip(f, g))
            need(
                min(word(e, mn) + word(e, mx)) >= 1, "lattice meet and join positivity"
            )
            cmn = sum(w * 2**t for w, t in zip(weights, mn))
            cmx = sum(w * 2**t for w, t in zip(weights, mx))
            need(cmn + cmx == cf + cg, "carry sum preservation")
            counts["meet_join_pairs"] += 1
            if cmn % mod == cmx % mod == 0:
                counts["admitted_meet_join"] += 1
            elif admitted_start and len(meet_examples) < 2 and mn not in (f, g):
                meet_examples.append(
                    {
                        "r": r,
                        "s": s,
                        "shift": shift,
                        "f": f,
                        "g": g,
                        "meet": mn,
                        "join": mx,
                        "residues": [cmn % mod, cmx % mod],
                        "words": [word(e, mn), word(e, mx)],
                        "conductors": [
                            cycle(word(e, mn), m, b)[0].denominator,
                            cycle(word(e, mx), m, b)[0].denominator,
                        ],
                    }
                )

            def half(low, high):
                for bits in product((0, 1), repeat=high - low):
                    hs = tuple(
                        (g if bit else f)[i] for i, bit in zip(range(low, high), bits)
                    )
                    js = tuple(
                        (f if bit else g)[i] for i, bit in zip(range(low, high), bits)
                    )
                    if any(
                        e[i] + hs[i - low + 1] - hs[i - low] < 1
                        or e[i] + js[i - low + 1] - js[i - low] < 1
                        for i in range(low, high - 1)
                    ):
                        continue
                    residue = (
                        sum(dd[i] * bit for i, bit in zip(range(low, high), bits)) % mod
                    )
                    yield residue, hs, js, bits

            left = {}
            for residue, hs, js, bits in half(0, cut):
                counts["left"] += 1
                left.setdefault(residue, []).append((hs, js, bits))
            counts["pairs"] += 1
            for residue, rh, rj, rb in half(cut, k):
                counts["right"] += 1
                for lh, lj, lb in left.get((-cf - residue) % mod, []):
                    counts["matches"] += 1
                    h, j = lh + rh, lj + rj
                    if min(word(e, h) + word(e, j)) < 1:
                        continue
                    counts["valid"] += 1
                    if admitted_start:
                        need(
                            sum(w * 2**t for w, t in zip(weights, j)) % mod == 0,
                            "complementary target is admitted",
                        )
                    accept, rec = unpack(e, h, m, b, q, original)
                    if accept:
                        rec.update(
                            {
                                "r": r,
                                "s": s,
                                "shift": shift,
                                "f": f,
                                "g": g,
                                "bits": lb + rb,
                                "admitted_start": admitted_start,
                                "complement": word(e, j),
                            }
                        )
                        hits.setdefault(canon(rec["word"]), rec)
    result = {
        "name": name,
        "source": e,
        "m": m,
        "b": b,
        "q": q,
        "D": d,
        "modulus": mod,
        "source_values": list(map(str, xs)),
        "counts": counts,
        "meet_join_failures": meet_examples,
        "hits": list(hits.values()),
    }
    print(
        name,
        "mod",
        mod,
        "pairs",
        counts["pairs"],
        "valid",
        counts["valid"],
        "classes",
        len(hits),
        "meet_join",
        counts["admitted_meet_join"],
        "/",
        counts["meet_join_pairs"],
        flush=True,
    )
    return result


def main():
    tests = [
        ("retainedQ13", (1,) * 12 + (2, 3, 7), 3, 1, 13),
        ("retainedQ1", (1,) * 12 + (2, 3, 7), 3, 1, 1),
        ("five13", (1, 1, 5), 5, 1, 1),
        ("five17", (1, 3, 3), 5, 1, 1),
        ("minus5", (1, 2), 3, -1, 1),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ("offset59least", (1, 2, 1, 2, 1, 3), 3, 59, 1),
        ("hard5", (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2), 3, 5, 1),
    ]
    for b, k, a in ((59, 6, 10), (281, 4, 11), (233, 8, 13)):
        for j, w in enumerate(cell(3, b, k, a)):
            tests.append((f"cell{b}_{j}", w, 3, b, 1))
    result = [run(*t) for t in tests]
    (OUTPUT_DIR / "rotation_exchange.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
