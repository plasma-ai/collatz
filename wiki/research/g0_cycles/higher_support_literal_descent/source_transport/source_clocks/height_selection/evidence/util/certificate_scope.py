"""Exact counterexamples and complete small-cell termwise comparisons."""

import json
from fractions import Fraction as F
from output_paths import OUTPUT_DIR

from rounding_graphs import canon, comps, cycle, need, primitive


def ring_examples():
    w = (1, 1, 3)
    x = cycle(w)
    v = (1, 1, 1, 1, 2, 5, 1, 4)
    y = cycle(v)
    need(y == [F(t, 25) for t in (7, 23, 47, 83, 137, 109, 11, 29)], "q25 target")
    need((4 * x[0] - 15) == F(1, 5), "inverse conductor")
    need(7 * (4 * x[0] - 15) ** 2 == y[0], "quadratic target")
    longword = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)
    longx = cycle(longword)
    need(longx[0] == F(187, 5) and max(longx) == F(2773, 5), "long q5 source")
    need(7 * (3 * longx[0] - 112) ** 2 == y[0], "lower-rank quadratic target")
    need(
        len(v) < len(longword) and max(y) < max(longx),
        "polynomial example original rank",
    )
    need(
        len(w) < len(longword) and len(longword) % len(w) != 0,
        "nonclock lower q5 target",
    )
    # Every affine Z[1/6] evaluation has denominator with v5 at most 1.
    need(x[2].numerator == 49 and x[0].numerator == 19, "unequal positive v7")
    clock_source = (1, 2, 1, 2, 2)
    cs = cycle(clock_source)
    need(cs[0].denominator == 13, "q13 source")
    need(cycle((4,))[0] == F(1, 13), "same-conductor different-count target")
    return {
        "affine_vs_polynomial": {
            "source": w,
            "source_values": list(map(str, x)),
            "target": v,
            "target_values": list(map(str, y)),
            "polynomial": "7*(4*X_0-15)^2",
        },
        "lower_rank_versions": {
            "source": longword,
            "source_root": str(longx[0]),
            "source_max": str(max(longx)),
            "polynomial": "7*(3*X_0-112)^2",
            "nonclock_target": w,
        },
        "clock_counts": {
            "source": clock_source,
            "source_counts": [5, 8],
            "target": [4],
            "target_counts": [1, 4],
        },
        "valuation_correction": {
            "prime": 7,
            "source_values": list(map(str, x)),
            "valuations": [0, 0, 2],
        },
    }


def termwise():
    out = []
    for k in range(3, 10):
        for a in range(k, 2 * k):
            d = 2**a - 3**k
            if d <= 1:
                continue
            groups = {}
            words = 0
            for w in comps(k, a):
                if canon(w) != w or len(primitive(w)) != k:
                    continue
                terms, s = [], 0
                for i, e in enumerate(w):
                    terms.append(pow(3, k - 1 - i, d) * pow(2, s, d) % d)
                    s += e
                key = min(
                    tuple(sorted(t * pow(u, -1, d) % d for t in terms)) for u in terms
                )
                groups.setdefault(key, []).append(w)
                words += 1
            collisions = [ws for ws in groups.values() if len(ws) > 1]
            out.append(
                {"slice": [k, a], "classes": words, "nonrotation_groups": collisions}
            )
    return out


def main():
    r = {"rings": ring_examples(), "termwise": termwise()}
    (OUTPUT_DIR / "certificate_scope.json").write_text(json.dumps(r, indent=2))
    print(json.dumps(r["rings"], indent=2))
    print(
        "nonrotation termwise groups",
        [(r["slice"], len(r["nonrotation_groups"])) for r in r["termwise"]],
    )


if __name__ == "__main__":
    main()
