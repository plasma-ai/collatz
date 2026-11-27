"""Replay every reported height-circuit target by actual integer iteration."""

import json
from fractions import Fraction as F
from output_paths import OUTPUT_DIR

from rounding_graphs import cycle, need, v2


def main():
    here = OUTPUT_DIR
    data = json.loads((here / "height_join.json").read_text())
    total = 0
    examples = {}
    for row in data:
        m, b = row["m"], row["b"]
        source = cycle(tuple(row["source"]), m, b)
        original = len(row["source"]), max(source)
        for t in row["tests"]:
            for hit in t["hits"]:
                ys = list(map(F, hit["values"]))
                q = hit["conductor"]
                ns = [int(y * q) for y in ys]
                need([F(n, q) for n in ns] == ys, "reduced integer lift")
                for i, n in enumerate(ns):
                    z = m * n + b * q
                    e = v2(z)
                    need(e == hit["word"][i], "actual target valuation")
                    need(z >> e == ns[(i + 1) % len(ns)], "actual edge and seam")
                    if m == 3 and b == -1:
                        need((3 * (-n) + q) == -(3 * n - q), "negative unit conjugacy")
                need(len(set(ns)) == len(ns), "primitive target")
                need((len(ns), max(ys)) < original, "original lexicographic rank")
                need(t["q"] % q == 0, "final conductor")
                full = hit["word"] * (len(row["source"]) // len(hit["word"]))
                rs = [
                    2 ** hit["height"][i] * t["q"] * ys[i % len(ys)]
                    for i in range(len(full))
                ]
                need(all(r.denominator == 1 for r in rs), "integer clock values")
                for i, e in enumerate(row["source"]):
                    need(
                        2**e * rs[(i + 1) % len(rs)]
                        == m * rs[i] + b * t["q"] * 2 ** hit["height"][i],
                        "original clock row and seam",
                    )
                total += 1
                examples.setdefault(
                    row["name"],
                    {"center": t["center"], "q": t["q"], "width": t["width"], **hit},
                )
    radius = json.loads((here / "radius_census.json").read_text())
    hist = {}
    for row in radius:
        for r, n in row["radius_histogram"].items():
            hist[r] = hist.get(r, 0) + n
    source5 = cycle((1, 1, 5), 5, 1)
    rational5 = cycle((2, 2, 3), 5, 1)
    need(source5 == [F(n) for n in (13, 33, 83)], "ordinary 5 control")
    need(rational5 == [F(n, 3) for n in (61, 77, 97)], "5 control coefficient ring")
    negative_controls = []
    for w in ((1,), (1, 2), (1, 1, 1, 2, 1, 1, 4)):
        minus = cycle(w, 3, -1)
        neg = [-x for x in minus]
        for i, e in enumerate(w):
            need(neg[i].denominator == 1, "ordinary negative phase")
            z = 3 * int(neg[i]) + 1
            need(
                v2(z) == e and F(z, 2**e) == neg[(i + 1) % len(w)],
                "negative unit control literal row and seam",
            )
        negative_controls.append(list(map(str, neg)))
    # Correct phase-dependent nearest-integer tolerance contains 2^h.
    R, lam, x, h, y = F(108, 83), F(109, 83), F(83), 2, F(27)
    need(
        abs(lam - R) > 1 / (2 * x) and abs(lam * x / (2**h) - y) < F(1, 2),
        "missing height factor",
    )
    summary = {
        "replayed_branch_targets": total,
        "radius_sources": sum(r["sources"] for r in radius),
        "radius_nonleast_native": sum(r["has_lower_native_target"] for r in radius),
        "radius_histogram": hist,
        "examples": examples,
        "five_coefficient_ring": list(map(str, rational5)),
        "negative_controls": negative_controls,
    }
    (here / "replay_heights.json").write_text(json.dumps(summary, indent=2))
    print({k: v for k, v in summary.items() if k != "examples"})
    for name in ("retained", "cell5_1_0", "cell3_59_0", "cell3_233_0"):
        print(name, json.dumps(examples[name]))


if __name__ == "__main__":
    main()
