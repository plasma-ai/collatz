"""Height loss: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from math import log2
import json

HERE = OUT
import random
from finite_prefix import actual_orbit, v2


def run():
    rnd = random.Random(91273)
    seeds = sorted(
        set(range(1, 16384, 2))
        | {2**h - 1 for h in range(2, 32)}
        | {27, 9663, 63728127}
        | {rnd.randrange(1, 2**32) for _ in range(4096)}
    )
    total = 0
    A = 0
    rows = {}
    limiting = None
    for seed in seeds:
        vals = actual_orbit(seed)
        _require(vals is not None and 1 in vals, "vals is not None and 1 in vals")
        ds = [v2(x + 1) for x in vals]
        scores = [3 * d - 2 * t for t, d in enumerate(ds)]
        pd = [False] * len(vals)
        best = -(10**9)
        for t in range(len(vals) - 1, -1, -1):
            pd[t] = scores[t] >= best
            best = max(best, scores[t])
        anc = [
            (t, ds[t], vals[t] + 1 >> ds[t])
            for t in range(len(vals))
            if pd[t] and ds[t] and (t == 0 or not vals[t - 1] & 1)
        ]
        tolls = []
        for (t, d, m), (tp, dp, mp) in zip(anc, anc[1:]):
            G = tp - t - d
            o = sum((x & 1 for x in vals[t + d : tp]))
            C = (mp << G + dp) - 3 ** (d + o) * m
            _require(
                C > 0 and C & 1 and (C <= 3**G), "C > 0 and C & 1 and (C <= 3 ** G)"
            )
            tolls.append(C)
        for i, (t0, d0, m0) in enumerate(anc):
            prod = m0
            for j in range(i + 1, len(anc)):
                t, d, m = anc[j]
                prod *= tolls[j - 1]
                k = j - i
                K = t + d - t0 - d0
                upper = 99 * K - 100 * (prod.bit_length() - 1) - (m.bit_length() - 1)
                needed = max(0, (upper + 100 * k - 1) // (100 * k))
                if needed > A:
                    A = needed
                    limiting = dict(
                        seed=seed, k=k, K=K, upper100=upper, start=t0, end=t
                    )
                sigma = (99 * K - 100 * log2(prod) - log2(m)) / 100
                total += 1
                if k not in rows or sigma > rows[k]["sigma"]:
                    rows[k] = dict(
                        seed=seed,
                        k=k,
                        K=K,
                        start=t0,
                        end=t,
                        depth0=d0,
                        first_bank=m0,
                        last_bank=m,
                        product_hex=hex(prod),
                        tolls=[hex(v) for v in tolls[i:j]],
                        sigma=sigma,
                        upper100=upper,
                    )
    _require(
        all((r["upper100"] <= 100 * A * r["k"] for r in rows.values())),
        "all((r['upper100'] <= 100 * A * r['k'] for r in rows.values()))",
    )
    out = dict(
        epsilon="1/100",
        seed_count=len(seeds),
        chain_count=total,
        certified_finite_linear_A=A,
        limiting_bit_bound=limiting,
        diagnostic_maxima=[rows[k] for k in sorted(rows)],
    )
    (HERE / "sigma_full.json").write_text(json.dumps(out, indent=2) + "\n")
    print(
        "seeds",
        len(seeds),
        "chains",
        total,
        "certified finite A",
        A,
        "limiting",
        limiting,
        flush=True,
    )
    for k in (1, 2, 3, 4, 8, 16, 32, 64, max(rows)):
        r = rows[k]
        print(k, round(r["sigma"], 6), r["seed"], r["K"], flush=True)
