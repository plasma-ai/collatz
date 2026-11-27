"""Chain loss: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from math import log2
import json

HERE = OUT
import random
from fractions import Fraction as Q
from finite_prefix import actual_orbit, v2


def run():
    rnd = random.Random(91273)
    seeds = sorted(
        set(range(1, 16384, 2))
        | {2**h - 1 for h in range(2, 32)}
        | {27, 9663, 63728127}
        | {rnd.randrange(1, 2**32) for _ in range(4096)}
    )
    maxima = {}
    counts = {}
    total = 0
    threshold_maxima = {}
    for M in seeds:
        vals = actual_orbit(M)
        _require(vals is not None and 1 in vals, "vals is not None and 1 in vals")
        ds = [v2(x + 1) for x in vals]
        scores = [3 * d - 2 * t for t, d in enumerate(ds)]
        pd = [False] * len(vals)
        best = -(10**9)
        for t in range(len(vals) - 1, -1, -1):
            pd[t] = scores[t] >= best
            best = max(best, scores[t])
        anchors = [
            (t, ds[t], vals[t] + 1 >> ds[t])
            for t in range(len(vals))
            if pd[t] and ds[t] and (t == 0 or not vals[t - 1] & 1)
        ]
        for i, (t0, d0, m0) in enumerate(anchors):
            F = 0
            min_pd = 10**9
            for j in range(i + 1, len(anchors)):
                t, d, m = anchors[j]
                k = j - i
                F += d
                N = t + d - t0 - d0
                _require(N >= F, "N >= F")
                R = Q(1 << N, 3 ** (N - F) * m0)
                total += 1
                counts[k] = counts.get(k, 0) + 1
                old = anchors[j - 1][0]
                min_pd = min(
                    min_pd, min((ds[s] for s in range(old, t) if pd[s]), default=10**9)
                )
                row = dict(
                    seed=M,
                    k=k,
                    start=t0,
                    end=t,
                    depth0=d0,
                    bank0=m0,
                    N=N,
                    F=F,
                    depths=[a[1] for a in anchors[i : j + 1]],
                    min_intervening_pd_depth=min_pd,
                    ratio=[hex(R.numerator), hex(R.denominator)],
                    excess=log2(R.numerator) - log2(R.denominator),
                )
                if k not in maxima or R > maxima[k][0]:
                    maxima[k] = (R, row)
                for D in (2, 3, 4, 6, 8):
                    if min_pd >= D and d >= D:
                        key = (D, k)
                        if key not in threshold_maxima or R > threshold_maxima[key][0]:
                            threshold_maxima[key] = (R, row)
    A = 0
    while any((R > 1 << A * k for k, (R, row) in maxima.items())):
        A += 1
    for k, (R, row) in maxima.items():
        _require(R <= 1 << A * k, "R <= 1 << A * k")
    out = dict(
        seed_count=len(seeds),
        chain_count=total,
        counts=counts,
        exact_tested_bound_A=A,
        maxima=[maxima[k][1] for k in sorted(maxima)],
        thresholds=[
            dict(threshold=D, **value[1])
            for (D, k), value in sorted(threshold_maxima.items())
        ],
    )
    (HERE / "sigma.json").write_text(json.dumps(out, indent=2) + "\n")
    print(
        "seeds",
        len(seeds),
        "chains",
        total,
        "largest k",
        max(maxima),
        "finite A",
        A,
        flush=True,
    )
    for k, (R, row) in sorted(maxima.items()):
        print(
            k,
            round(row["excess"], 6),
            round(row["excess"] / k, 6),
            "seed",
            row["seed"],
            "depths",
            row["depths"],
            flush=True,
        )
