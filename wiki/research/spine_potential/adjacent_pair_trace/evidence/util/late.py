"""Exact finite one-step reset defects along the actual adjacent-pair trace."""

from collections import defaultdict
import json

import numpy as np


def probe(k, offset):
    total = 1 << k
    x = np.arange(total, 2 * total, dtype=np.int64)
    y = x + 1
    a = np.zeros(total, dtype=np.int64)
    b = np.zeros(total, dtype=np.int64)
    hitx = np.zeros(total, dtype=bool)
    hity = np.zeros(total, dtype=bool)
    active = np.ones(total, dtype=bool)
    checkpoints = sorted({k * p // 4 for p in [4, 5, 6, 7, 8, 10, 12, 16, 24, 32, 64]})
    rows = []
    for t in range(1, max(checkpoints) + 1):
        if max(int(x.max()), int(y.max())) > (2**63 - 2) // 3:
            raise OverflowError("the exact finite run would overflow int64")
        px = x & 1
        py = y & 1
        a += px
        b += py
        x = (x + px * (2 * x + offset)) // 2
        y = (y + py * (2 * y + offset)) // 2
        hitx |= x == 1
        hity |= y == 1
        active &= (x != y) & ~(hitx & hity)
        if t not in checkpoints:
            continue
        groups = defaultdict(lambda: [0, 0])
        for xx, yy, aa, bb in zip(x[active], y[active], a[active], b[active], strict=True):
            xx, yy, dd = int(xx), int(yy), int(aa - bb)
            intercept = xx - 3**dd * yy if dd >= 0 else 3**(-dd) * xx - yy
            counts = groups[(dd, intercept)]
            counts[0] += 1
            counts[1] += 1 if xx & 1 else -1
        signed_l1 = sum(abs(counts[1]) for counts in groups.values())
        largest = sorted(groups.items(), key=lambda item: -item[1][0])[:6]
        row = {
            "k": k, "offset": offset, "time": t, "active": int(active.sum()),
            "states": len(groups), "signed_l1": signed_l1,
            "tv_denominator": 2 * total, "tv": signed_l1 / (2 * total),
            "largest_states": [{"d": key[0], "intercept": key[1], "count": value[0],
                                "odd_minus_even": value[1]} for key, value in largest],
        }
        rows.append(row)
        print(json.dumps({key: row[key] for key in row if key != "largest_states"}), flush=True)
    return rows
