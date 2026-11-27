"""Exact integer-clock ray obstruction and source-only tube completion.

All finite searches have an explicit height bound. No uniform supplier is
inferred. The independent native census supplies the all-scale ray obstruction.
"""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json


def valuation(n):
    require(n > 0, "n > 0")
    return (n & -n).bit_length() - 1


def cycle(start, m, b):
    x, e = ([], [])
    z = start
    while z not in x:
        require(len(x) < 1000 and z > 0 and z % 2, "len(x) < 1000 and z > 0 and z % 2")
        x.append(z)
        n = m * z + b
        require(n > 0, "n > 0")
        a = valuation(n)
        require(a >= 1, "a >= 1")
        e.append(a)
        z = n >> a
    require(z == start, "z == start")
    return (x, e)


def canonical(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))))


def period(w):
    for n in range(1, len(w) + 1):
        if len(w) % n == 0 and w == w[:n] * (len(w) // n):
            return n


def check(x, e, m, b):
    require(len(x) == len(e), "len(x) == len(e)")
    for i, a in enumerate(e):
        require(a >= 1 and x[i] > 0 and x[i] % 2, "a >= 1 and x[i] > 0 and x[i] % 2")
        require(
            (1 << a) * x[(i + 1) % len(x)] == m * x[i] + b,
            "(1 << a) * x[(i + 1) % len(x)] == m * x[i] + b",
        )


def tube_radius(x, r):
    """Least B>=0 with r_i=floor(alpha*x_i)+eps_i, |eps_i|<=B.

    The pairwise formula retains the strict upper interval endpoint.
    """
    B, witness = (0, None)
    for i in range(len(x)):
        for j in range(len(x)):
            n = x[j] * r[i] - x[i] * r[j] - x[i]
            need = n // (x[i] + x[j]) + 1
            if need > B:
                B, witness = (need, (i, j))
    lo = max((F(r[i] - B, x[i]) for i in range(len(x))))
    hi = min((F(r[i] + B + 1, x[i]) for i in range(len(x))))
    require(lo < hi, "lo < hi")
    if B:
        oldlo = max((F(r[i] - B + 1, x[i]) for i in range(len(x))))
        oldhi = min((F(r[i] + B, x[i]) for i in range(len(x))))
        require(oldlo >= oldhi, "oldlo >= oldhi")
    return (B, lo, hi, witness)


def clock_of_target(x, e, y, f, m, b):
    require(
        len(e) == len(f) and sum(e) == sum(f), "len(e) == len(f) and sum(e) == sum(f)"
    )
    h = [0]
    for i in range(len(e) - 1):
        h.append(h[-1] + f[i] - e[i])
    low = min(h)
    h = [a - low for a in h]
    r = [(1 << h[i]) * y[i] for i in range(len(e))]
    for i, a in enumerate(e):
        require(
            (1 << a) * r[(i + 1) % len(e)] - m * r[i] == b * (1 << h[i]),
            "(1 << a) * r[(i + 1) % len(e)] - m * r[i] == b * (1 << h[i])",
        )
    require(
        all((x[i] <= r[i] <= (1 << max(h)) * x[i] for i in range(len(x)))),
        "all((x[i] <= r[i] <= (1 << max(h)) * x[i] for i in range(len(x))))",
    )
    return (h, r)


def all_native_lower():
    """Independent exhaustive same-count census below the native source max."""
    out = set()
    for seed in range(1, 3397, 2):
        z, seen, e = (seed, [], [])
        for _ in range(17):
            if z <= 0 or z >= 3397 or z in seen:
                break
            seen.append(z)
            n = 3 * z + 5
            a = valuation(n)
            e.append(a)
            z = n >> a
        if len(seen) == 17 and z == seed and (sum(e) == 27):
            out.add(canonical(e))
    _, expected = cycle(187, 3, 5)
    require(out == {canonical(expected)}, "out == {canonical(expected)}")
    return sorted(out)


def ray_obstruction():
    x, e = cycle(347, 3, 5)
    y, f = cycle(187, 3, 5)
    census = all_native_lower()
    records = []
    for j in range(len(e)):
        yy, ff = (y[j:] + y[:j], f[j:] + f[:j])
        h, r = clock_of_target(x, e, yy, ff, 3, 5)
        lower = max((F(r[i], x[i]) for i in range(len(x))))
        upper = min((F(r[i] + 1, x[i]) for i in range(len(x))))
        require(lower >= upper, "lower >= upper")
        B, lo, hi, pair = tube_radius(x, r)
        records.append(
            dict(
                rotation=j,
                h=h,
                r=r,
                target=yy,
                word=ff,
                ray_lower=str(lower),
                ray_upper=str(upper),
                min_radius=B,
                tube_interval=[str(lo), str(hi)],
                critical_pair=pair,
            )
        )
    require(
        min((r["min_radius"] for r in records)) == 9,
        "min((r['min_radius'] for r in records)) == 9",
    )
    winner = records[1]
    require(winner["min_radius"] == 9, "winner['min_radius'] == 9")
    alpha = F(209, 64)
    eps = [
        winner["r"][i] - (alpha * x[i]).numerator // (alpha * x[i]).denominator
        for i in range(len(x))
    ]
    require(max(map(abs, eps)) == 9, "max(map(abs, eps)) == 9")
    winner["dyadic_alpha"] = str(alpha)
    winner["integer_corrections"] = eps
    return dict(source=x, source_word=e, lower_census=census, rotations=records)


def source_only(start, m, b, H=3):
    """Complete bounded-height integer-clock search with no target input.

    Given a seed r0, local forcing and v2 compatibility determine every next
    state. Positive inverse bounds x<=r<=2^H*x justify the entire seed range.
    """
    x, e = cycle(start, m, b)
    K, Q = (len(e), 1 << H)
    counts, records, classes, lower = (Counter(), [], set(), set())
    oldrank = (K, max(x))
    for r0 in range(x[0], Q * x[0] + 1):
        counts["seeds"] += 1
        r, h, z, ok = ([], [], r0, True)
        for i in range(K):
            if z <= 0 or not x[i] <= z <= Q * x[i]:
                counts["state_bound_reject"] += 1
                ok = False
                break
            a = valuation(z)
            if a > H:
                counts["height_reject"] += 1
                ok = False
                break
            r.append(z)
            h.append(a)
            n = m * z + b * (1 << a)
            if n <= 0 or n % (1 << e[i]):
                counts["integer_row_reject"] += 1
                ok = False
                break
            z = n >> e[i]
        if not ok:
            continue
        counts["full_traces"] += 1
        if z != r0:
            counts["seam_reject"] += 1
            continue
        counts["closed_clocks"] += 1
        if min(h):
            counts["unnormalized_clocks"] += 1
            continue
        counts["normalized_clocks"] += 1
        y = [r[i] >> h[i] for i in range(K)]
        f = [e[i] + h[(i + 1) % K] - h[i] for i in range(K)]
        check(y, f, m, b)
        cc = canonical(f)
        classes.add(cc)
        B, lo, hi, pair = tube_radius(x, r)
        rank = (period(f), max(y))
        if rank < oldrank:
            lower.add(cc)
            counts["lower_clocks"] += 1
            records.append(
                dict(
                    r0=r0,
                    h=h,
                    r=r,
                    target=y,
                    word=f,
                    rank=rank,
                    min_radius=B,
                    tube_interval=[str(lo), str(hi)],
                    critical_pair=pair,
                )
            )
        else:
            counts["rank_reject_clocks"] += 1
    records.sort(key=lambda v: (v["min_radius"], v["rank"], v["r0"]))
    return dict(
        start=start,
        m=m,
        b=b,
        H=H,
        source=x,
        source_word=e,
        counts=dict(counts),
        classes=len(classes),
        lower_classes=len(lower),
        lower_records=records,
    )


out = {}


def put(name, value):
    out[name] = value
    summary = {
        k: v for k, v in value.items() if k not in ("rotations", "lower_records")
    }
    if "lower_records" in value:
        summary["best_lower"] = value["lower_records"][:1]
    print(json.dumps(dict(name=name, data=summary)), flush=True)


put("native347_all_scale_ray_obstruction", ray_obstruction())
for name, start, m, b in [
    ("ordinary1", 1, 3, 1),
    ("minus5", 5, 3, -1),
    ("minus17", 17, 3, -1),
    ("five13", 13, 5, 1),
    ("five17", 17, 5, 1),
    ("offset59_181", 181, 3, 59),
    ("offset59_217", 217, 3, 59),
    ("offset281", 19, 3, 281),
    ("native347", 347, 3, 5),
    ("native131", 131, 3, 13),
    ("native421", 421, 3, 5467),
    ("native2731", 2731, 3, 1909),
]:
    put(name, source_only(start, m, b))
require(
    out["native347"]["lower_classes"] == 1, "out['native347']['lower_classes'] == 1"
)
require(
    out["native347"]["lower_records"][0]["min_radius"] == 9,
    "out['native347']['lower_records'][0]['min_radius'] == 9",
)
require(out["five13"]["lower_classes"] == 1, "out['five13']['lower_classes'] == 1")
for name, source in [
    ("negative1", "ordinary1"),
    ("negative5", "minus5"),
    ("negative17", "minus17"),
]:
    if name == "negative1":
        oriented = source_only(1, 3, -1)
    else:
        oriented = out[source]
    xx = [-v for v in oriented["source"]]
    ee = oriented["source_word"]
    for i, a in enumerate(ee):
        require(
            (1 << a) * xx[(i + 1) % len(xx)] == 3 * xx[i] + 1,
            "(1 << a) * xx[(i + 1) % len(xx)] == 3 * xx[i] + 1",
        )
    out[name] = dict(algebraic_conjugacy_only=True, oriented=oriented)
(OUT / "integer_tubes.json").write_text(json.dumps(out, indent=2) + "\n")
