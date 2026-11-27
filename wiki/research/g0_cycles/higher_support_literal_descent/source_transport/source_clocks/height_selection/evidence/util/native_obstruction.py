"""Adversarial test of local-height recovery at the known (17,27) q=5 cell.

Enumerate every odd integer start below the original maximum, so all smaller
maximum same-count ordinary targets are covered, not just known targets.
"""

import json
from output_paths import OUTPUT_DIR

from radius_census import radius
from height_join import search
from rounding_graphs import bands, canon, need, v2


def orbit(n, m, b, cap):
    start = n
    es, xs = [], []
    for _ in range(cap):
        xs.append(n)
        z = m * n + b
        e = v2(z)
        n = z >> e
        es.append(e)
        if n == start:
            return tuple(es), xs
    return None


def main():
    sources = [orbit(n, 3, 5, 100) for n in (187, 347)]
    need(all(r is not None for r in sources), "known native source closes")
    rows = []
    for w, xs in sources:
        K, A, M = len(w), sum(w), max(xs)
        targets = {}
        for n in range(1, M, 2):
            r = orbit(n, 3, 5, K)
            if r is None:
                continue
            v, ys = r
            if len(v) == K and sum(v) == A and max(ys) < M:
                targets[canon(v)] = ys
        centers = bands(w, 3, 5) or [w]
        vals = [(radius(c * (K // len(c)), v), c, v) for c in centers for v in targets]
        oscillations = []
        for c in centers:
            c = c * (K // len(c))
            for v in targets:
                for j in range(len(v)):
                    vr = v[j:] + v[:j]
                    hh = [0]
                    for i in range(K - 1):
                        hh.append(hh[-1] + vr[i] - c[i])
                    oscillations.append(max(hh) - min(hh))
        row = {
            "source": w,
            "source_values": xs,
            "counts": [K, A],
            "maximum": M,
            "centers": centers,
            "all_lower_targets": list(targets),
            "best": min(vals) if vals else None,
            "min_height_oscillation": min(oscillations) if oscillations else None,
        }
        if vals:
            row["source_only_constructions"] = [
                search(w, c, 3, 5, 1, width) for c in centers for width in (1, 2)
            ]
            need(
                min(oscillations) == 3,
                "radius one fails even after global height shifts",
            )
            for t in row["source_only_constructions"]:
                for hit in t["hits"]:
                    ys = [int(y) for y in hit["values"]]
                    for i, y in enumerate(ys):
                        z = 3 * y + 5
                        e = v2(z)
                        need(
                            e == hit["word"][i] and z >> e == ys[(i + 1) % len(ys)],
                            "hard control actual edge and seam",
                        )
        rows.append(row)
        print(
            "source",
            xs[0],
            "counts",
            row["counts"],
            "max",
            M,
            "best",
            row["best"],
            "constructor_hits",
            [
                (r["width"], len(r["hits"]))
                for r in row.get("source_only_constructions", [])
            ],
            flush=True,
        )
    (OUTPUT_DIR / "native_obstruction.json").write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
