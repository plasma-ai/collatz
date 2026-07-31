#!/usr/bin/env python3
"""Independent histogram/transition verifier for PR-3 result.json."""

import argparse
import json
import math
from collections import Counter


def local(A: int, K: int, deep_v: int) -> dict:
    D = abs(2**A - 3**K)
    M = 1 << A
    Q, rem = divmod(M, D)
    owners = [0] * M
    sizes = Counter()
    threshold_counts = {v: Counter() for v in {math.ceil(math.log2(Q + 1)), deep_v, 2}}
    observable = True
    for x in range(M):
        h = D * x
        xhat = h % M
        r = xhat % D
        owners[x] = r
        sizes[r] += 1
        for v, counts in threshold_counts.items():
            if (x + 1) % (1 << v) == 0:
                counts[r] += 1
        if (A, K) == (19, 12):
            observable &= r == (-pow(3, K, D) * (h // M)) % D
    assert len(sizes) == D
    # Count entries into each owner around the cyclic state order.  A fiber is
    # one cyclic interval iff it has at most one entry.
    entries = Counter()
    for x in range(M):
        if owners[x - 1] != owners[x]:
            entries[owners[x]] += 1
    consecutive = all(entries[r] <= 1 for r in sizes)
    ellmax = max(sizes.values())
    vmin = math.ceil(math.log2(ellmax))
    lowered = Counter()
    for x, r in enumerate(owners):
        if (x + 1) % (1 << (vmin - 1)) == 0:
            lowered[r] += 1
    return {
        "A": A,
        "K": K,
        "states": M,
        "fibers": len(sizes),
        "D": D,
        "Q": Q,
        "remainder_2A_mod_D": rem,
        "ell_max": ellmax,
        "v_min": vmin,
        "deep_v": deep_v,
        "worst_by_v": {str(v): max(threshold_counts[v].values(), default=0) for v in sorted({vmin, deep_v})},
        "lowered_v": vmin - 1,
        "lowered_double_fibers": sum(n >= 2 for n in lowered.values()),
        "shallow_v2_double_fibers": sum(n >= 2 for n in threshold_counts[2].values()),
        "all_fibers_cyclic_consecutive": consecutive,
        "observable_identity": observable,
    }


def joint() -> dict:
    rungs = [(5, 3), (8, 5), (19, 12)]
    M = 1 << 19
    sizes = Counter()
    d2 = Counter()
    d3 = Counter()
    for x in range(M):
        key = []
        for A, K in rungs:
            modulus = 1 << A
            D = abs(modulus - 3**K)
            key.append(((D * (x & (modulus - 1))) % modulus) % D)
        key = tuple(key)
        sizes[key] += 1
        if (x + 1) % 4 == 0:
            d2[key] += 1
        if (x + 1) % 8 == 0:
            d3[key] += 1
    return {
        "rungs": [list(r) for r in rungs],
        "states": M,
        "fibers": len(sizes),
        "max_fiber": max(sizes.values()),
        "depth3_max_multiplicity": max(d3.values()),
        "depth2_double_fibers": sum(n >= 2 for n in d2.values()),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    with open(args.input, encoding="utf-8") as fh:
        claimed = json.load(fh)
    recomputed = {
        "local": [local(8, 5, 5), local(19, 12, 11)],
        "joint": joint(),
    }
    assert claimed["local"] == recomputed["local"]
    assert claimed["joint"] == recomputed["joint"]
    out = {
        "probe": "independent PR-3 histogram/transition verifier",
        "matches_result_json": True,
        "local_rows": 2,
        "joint_states": recomputed["joint"]["states"],
    }
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS independent PR-3 verifier: all local and joint fields match")


if __name__ == "__main__":
    main()
