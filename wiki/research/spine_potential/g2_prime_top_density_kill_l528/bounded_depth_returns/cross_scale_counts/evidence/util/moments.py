"""Exact first test of factorial moments and separated-band collisions.

Rebuilds the complete CRT-cylinder sets; never scans an interval of starts.
Finite tests only. The full run needs less than 4 GiB and one numerical thread.
"""

from collections import Counter

import numpy as np

from .cylinders import (
    direct_future,
    direct_past,
    future_set,
    past_set,
    require,
    targets,
)


def falling(n, k):
    out = 1
    for j in range(k):
        out *= max(0, n - j)
    return out


def run():
    upper = 60
    require(upper <= 60, "upper <= 60")
    sets = {}
    sizes = []
    aligned = {5: {"pairs": 0, "C2": 0}, 10: {"pairs": 0, "C2": 0}}
    for b in range(3, upper + 1):
        future, _ = future_set(b)
        past, _, _ = past_set(b)
        sets[b] = (
            np.array(sorted(future), dtype=np.int64),
            np.array(sorted(past), dtype=np.int64),
        )
        sizes.append([b, len(future), len(past), len(future & past)])
        for denominator, totals in aligned.items():
            modulus = 2 ** ((b + denominator - 1) // denominator)
            residues = Counter(a % modulus for a in future)
            totals["pairs"] += sum(residues[p % modulus] for p in past)
    pairs = sum((f * p for b, f, p, hits in sizes))
    sums = {k: 0 for k in (2, 3, 4)}
    collisions = []
    max_reps = 0
    processed = 0
    for residue in (0, 4, 8, 12):
        parts = []
        for future, past in sets.values():
            for ar in (0, 4, 8, 12):
                aa = future[future % 16 == ar]
                pp = past[past % 16 == (ar - residue) % 16]
                if len(aa) and len(pp):
                    parts.append(np.subtract.outer(aa, pp).ravel())
        if not parts:
            continue
        diffs = np.concatenate(parts)
        processed += len(diffs)
        del parts
        diffs.sort()
        change = np.flatnonzero(diffs[1:] != diffs[:-1]) + 1
        starts = np.concatenate((np.array([0]), change))
        ends = np.concatenate((change, np.array([len(diffs)])))
        counts = ends - starts
        max_reps = max(max_reps, int(counts.max()))
        repeated = np.flatnonzero(counts >= 2)
        for index in repeated:
            t = int(diffs[starts[index]])
            n = int(counts[index])
            records = []
            for b, (future, past) in sets.items():
                ps = set(map(int, past))
                for a in map(int, future):
                    if a - t in ps:
                        p = a - t
                        L, K = targets(b)
                        require(
                            direct_future(a, L) and direct_past(p, K),
                            "direct_future(a, L) and direct_past(p, K)",
                        )
                        records.append([b, a, p])
            require(len(records) == n, "len(records) == n")
            collisions.append({"translation": t, "representations": records})
            for k in sums:
                sums[k] += falling(n, k)
        del diffs, change, starts, ends, counts
    require(processed == pairs, "residue buckets partition every labelled pair")
    distinct_band_ordered = 0
    separated_ordered = 0
    for entry in collisions:
        records = entry["representations"]
        for denominator, totals in aligned.items():
            retained = sum(
                (a - p) % 2 ** ((b + denominator - 1) // denominator) == 0
                for b, a, p in records
            )
            totals["C2"] += retained * (retained - 1)
        for u in records:
            for v in records:
                if u[0] != v[0]:
                    distinct_band_ordered += 1
                b, c = sorted((u[0], v[0]))
                if u != v and 5 * b <= 4 * c:
                    separated_ordered += 1
    control = [(3, 12, 12), (4, 20, 20), (5, 40, 40)]
    counts = Counter((a - p for _, a, p in control))
    require(
        sum((falling(n, 3) for n in counts.values())) == 6,
        "sum((falling(n, 3) for n in counts.values())) == 6",
    )
    require(
        sum(
            (
                u != v and u[1] - u[2] == v[1] - v[2]
                for u in control[:2]
                for v in control[:2]
            )
        )
        == 2,
        "sum((u != v and u[1] - u[2] == v[1] - v[2] for u in control[:2] for v in control[:2])) == 2",
    )
    result = {
        "bands": [3, upper],
        "sizes": sizes,
        "pairs": pairs,
        "hits": sum((row[3] for row in sizes)),
        "factorial_moments": sums,
        "maximum_multiplicity": max_reps,
        "distinct_band_ordered_collisions": distinct_band_ordered,
        "separated_ordered_collisions_rho_5_4": separated_ordered,
        "collisions": collisions,
        "aligned": aligned,
    }
    return result
