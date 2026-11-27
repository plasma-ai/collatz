"""Source-band-centered height circuits, joined at the full odd determinant.

This is a constructor from the original source, not a target fit: select a
band, choose bounded height corrections, join their weighted residues, then
check every exponent, closure and original rank. No transient is accepted.
"""

import json
from itertools import product
from math import gcd
from output_paths import OUTPUT_DIR

from rounding_graphs import bands, canon, cell, cycle, need, primitive


def search(source, center, m, b, q, width):
    K, A = len(source), sum(source)
    need(K % len(center) == 0, "presented center length")
    center = center * (K // len(center))
    need(sum(center) == A, "center counts")
    base = [0]
    for i in range(K - 1):
        base.append(base[-1] + center[i] - source[i])
    base = [h - min(base) for h in base]
    d = 2**A - m**K
    modulus = abs(d) // gcd(abs(d), abs(b * q))
    s, weights = 0, []
    for i, e in enumerate(source):
        weights.append(m ** (K - 1 - i) * 2**s)
        s += e
    options = [
        [base[i] + width + t for t in (range(-width, width + 1) if i else [0])]
        for i in range(K)
    ]
    cut = K // 2

    def halves(lo, hi):
        for hs in product(*options[lo:hi]):
            if any(
                source[i] + hs[i - lo + 1] - hs[i - lo] < 1 for i in range(lo, hi - 1)
            ):
                continue
            val = sum(weights[i] * 2 ** hs[i - lo] for i in range(lo, hi))
            yield val % modulus, hs

    left = {}
    nl = 0
    for residue, hs in halves(0, cut):
        left.setdefault(residue, []).append(hs)
        nl += 1
    nr = joined = valid = trivial = original_rotations = rejected_rank = 0
    hits = {}
    xs = cycle(source, m, b)
    original = K, max(xs)
    for res, rh in halves(cut, K):
        nr += 1
        for lh in left.get((-res) % modulus, []):
            joined += 1
            hs = lh + rh
            v = tuple(source[i] + hs[(i + 1) % K] - hs[i] for i in range(K))
            if min(v) < 1:
                continue
            valid += 1
            vv = primitive(v)
            ys = cycle(vv, m, b)
            need(min(ys) > 0 and q % ys[0].denominator == 0, "full conductor admission")
            Ch = sum(weights[i] * 2 ** hs[i] for i in range(K))
            need(b * q * Ch % abs(d) == 0, "full determinant, including powers")
            root = b * q * Ch // d
            need(root == 2 ** hs[0] * q * ys[0], "closed clock root")
            if len(vv) == 1:
                trivial += 1
                continue
            if canon(vv) == canon(source):
                original_rotations += 1
                continue
            if (len(vv), max(ys)) >= original:
                rejected_rank += 1
                continue
            key = canon(vv)
            hits.setdefault(
                key,
                {
                    "word": vv,
                    "height": hs,
                    "center": center,
                    "correction": [hs[i] - base[i] - width for i in range(K)],
                    "root": root,
                    "C_h": Ch,
                    "conductor": ys[0].denominator,
                    "values": list(map(str, ys)),
                    "rank": [len(vv), str(max(ys))],
                },
            )
    return {
        "center": center,
        "q": q,
        "width": width,
        "D": d,
        "modulus": modulus,
        "left": nl,
        "right": nr,
        "joined": joined,
        "positive_words": valid,
        "trivial": trivial,
        "rotations": original_rotations,
        "rank_rejections": rejected_rank,
        "hits": list(hits.values()),
    }


def main():
    sources = [
        ("retained", (1,) * 12 + (2, 3, 7), 3, 1, (1, 13)),
        ("minus5", (1, 2), 3, -1, (1,)),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1, (1,)),
        ("five1", (1, 4), 5, 1, (1,)),
    ]
    for m, b, k, a in ((5, 1, 3, 7), (3, 59, 6, 10), (3, 281, 4, 11), (3, 233, 8, 13)):
        for j, w in enumerate(cell(m, b, k, a)):
            sources.append((f"cell{m}_{b}_{j}", w, m, b, (1,)))
    out = []
    for name, w, m, b, qs in sources:
        centers = bands(w, m, b) or [w]
        tests = [
            search(w, c, m, b, q, width)
            for c in centers
            for q in qs
            for width in (1, 2)
        ]
        row = {
            "name": name,
            "source": w,
            "m": m,
            "b": b,
            "original_rank": [len(w), str(max(cycle(w, m, b)))],
            "tests": tests,
        }
        out.append(row)
        summary = {
            f"{q},{width}": len(
                {
                    canon(tuple(h["word"]))
                    for t in tests
                    if t["q"] == q and t["width"] == width
                    for h in t["hits"]
                }
            )
            for q in qs
            for width in (1, 2)
        }
        print(name, "classes", summary, flush=True)
    (OUTPUT_DIR / "height_join.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
