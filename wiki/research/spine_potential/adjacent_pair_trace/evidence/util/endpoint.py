"""Exact finite diagnostic for one proposed post-prefix coupling reset.

For adjacent starts in [2**k, 2**(k+1)), group their k-step endpoints
by (odd-count difference, primitive affine-line intercept). Measure the
joint total variation from a uniform endpoint residue conditional on that
state, excluding the already absorbed state (0, 0). No asymptotic conclusion.
The largest permitted instance uses integer values safely within int64.
"""

from collections import Counter, defaultdict

import numpy as np


def probe(k, multiplier, offset, bits):
    # On this annulus both endpoints after k steps are < 3*multiplier**k.
    # After primitive rescaling, either term is also below that bound.
    if 6 * multiplier**k >= 2**63:
        raise ValueError("instance exceeds the declared exact int64 bound")
    total = 1 << k
    x = np.arange(total, 2 * total, dtype=np.int64)
    y = x + 1
    a = np.zeros(total, dtype=np.int64)
    b = np.zeros(total, dtype=np.int64)
    for _ in range(k):
        px = x & 1
        py = y & 1
        a += px
        b += py
        x = (x + px * ((multiplier - 1) * x + offset)) // 2
        y = (y + py * ((multiplier - 1) * y + offset)) // 2
    d = a - b
    powers = np.array([multiplier**j for j in range(k + 1)], dtype=np.int64)
    intercept = np.where(
        d >= 0,
        x - powers[np.maximum(d, 0)] * y,
        powers[np.maximum(-d, 0)] * x - y,
    )
    active = (d != 0) | (intercept != 0)
    groups = defaultdict(Counter)
    mask = (1 << max(bits)) - 1
    for dd, ii, xx in zip(d[active], intercept[active], x[active], strict=True):
        groups[(int(dd), int(ii))][int(xx) & mask] += 1
    unresolved = int(active.sum())
    rows = []
    for r in bits:
        modulus = 1 << r
        numerator = 0
        for hist in groups.values():
            n = sum(hist.values())
            coarse = Counter()
            for q, count in hist.items():
                coarse[q % modulus] += count
            numerator += sum(abs(modulus * count - n) for count in coarse.values())
            numerator += (modulus - len(coarse)) * n
        rows.append({
            "bits": r,
            "tv_numerator": numerator,
            "tv_denominator": 2 * modulus * total,
            "tv": numerator / (2 * modulus * total),
            "conditional_tv": numerator / (2 * modulus * unresolved) if unresolved else 0,
        })
    common = sorted(groups.items(), key=lambda item: -sum(item[1].values()))[:12]
    return {
        "k": k, "multiplier": multiplier, "offset": offset,
        "starts": total, "unresolved": unresolved, "states": len(groups),
        "rows": rows,
        "largest_states": [
            {"d": key[0], "intercept": key[1], "count": sum(hist.values()),
             "even": sum(c for q, c in hist.items() if q % 2 == 0)}
            for key, hist in common
        ],
    }
