"""Exact radius needed to recover a lower native same-count target.

All positive compositions at each stated slice are enumerated. This tests a
local-height hypothesis conditional on a lower admitted target existing; it
does not assert existence on an ordinary unit source.
"""

import json
from output_paths import OUTPUT_DIR

from rounding_graphs import bands, canon, comps, cycle, primitive


def radius(center, target):
    k = len(center)
    target = target * (k // len(target))
    ans = k + sum(center)
    for r in range(len(primitive(target))):
        v = target[r:] + target[:r]
        z, hs = 0, [0]
        for i in range(k - 1):
            z += v[i] - center[i]
            hs.append(z)
        ans = min(ans, max(abs(t) for t in hs))
    return ans


def main():
    out = []
    for K in range(3, 10):
        for A in range(K, 2 * K):
            if 2**A <= 3**K:
                continue
            cls = {}
            for w in comps(K, A):
                c = canon(w)
                if c not in cls:
                    xs = cycle(c)
                    cls[c] = (xs[0].denominator, max(xs))
            nsource = nnonleast = 0
            hist = {}
            failures = []
            for w, (q, M) in cls.items():
                if len(w) != K:
                    continue
                nsource += 1
                targets = [
                    v
                    for v, (qq, MM) in cls.items()
                    if q % qq == 0 and len(v) > 1 and (len(v), MM) < (K, M)
                ]
                if not targets:
                    continue
                nnonleast += 1
                centers = bands(w, 3, 1) or [w]
                choices = [
                    (radius(c * (K // len(c)), v), c, v)
                    for c in centers
                    for v in targets
                ]
                rr, cc, vv = min(choices)
                hist[rr] = hist.get(rr, 0) + 1
                if rr > 1:
                    failures.append(
                        {
                            "source": w,
                            "source_conductor": q,
                            "radius": rr,
                            "center": cc,
                            "target": vv,
                            "max": str(M),
                        }
                    )
            row = {
                "slice": [K, A],
                "sources": nsource,
                "has_lower_native_target": nnonleast,
                "radius_histogram": hist,
                "radius_one_failures": failures,
            }
            out.append(row)
            print(K, A, nsource, nnonleast, hist, "first", failures[:1], flush=True)
    (OUTPUT_DIR / "radius_census.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
