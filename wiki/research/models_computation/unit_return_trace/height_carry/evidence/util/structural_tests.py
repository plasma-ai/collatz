"""First test of the ordered-phase cover and cyclic-range repair.

Exhaustive rational binary profiles through length 16. Exact rational
arithmetic proves the finite assertions; reported real ranges are descriptive.
"""

import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"


def profile(w, m=3, sign=1):
    r = len(w)
    D = (1 << sum(w)) - m**r
    C, p = (0, 0)
    for j, a in enumerate(w):
        C += m ** (r - j - 1) << p
        p += a
    Cs = [C]
    for a in w[:-1]:
        num = m * Cs[-1] + D
        if not num % (1 << a) == 0:
            raise AssertionError("structural_tests.py: obligation at source line 25")
        Cs.append(num >> a)
    if not m * Cs[-1] + D == (1 << w[-1]) * Cs[0]:
        raise AssertionError("structural_tests.py: obligation at source line 27")
    return [F(sign * c, D) for c in Cs]


def mechanical(r, b):
    w = tuple((1 + (j + 1) * b // r - j * b // r for j in range(r)))
    return {w[j:] + w[:j] for j in range(r)}


out = {"binary_checked": 0, "flat_profiles": 0, "flat_primitive": 0}
flat_example = None
for r in range(2, 17):
    bases = {b: mechanical(r, b) for b in range(1, r)}
    for w in itertools.product((1, 2), repeat=r):
        if 1 << sum(w) <= 3**r:
            continue
        xs = profile(w)
        out["binary_checked"] += 1
        h, H = (min(xs), max(xs))
        if h > 1 and H < 2 * h:
            out["flat_profiles"] += 1
            if not w in bases[sum(w) - r]:
                raise AssertionError((w, str(h), str(H)))
            if len(set(xs)) == r:
                out["flat_primitive"] += 1
                if not math.gcd(r, sum(w) - r) == 1:
                    raise AssertionError(
                        "structural_tests.py: obligation at source line 50"
                    )
                ranks = {x: j for j, x in enumerate(sorted(xs))}
                shifts = {(ranks[xs[(j + 1) % r]] - ranks[xs[j]]) % r for j in range(r)}
                if not len(shifts) == 1:
                    raise AssertionError(
                        "structural_tests.py: obligation at source line 53"
                    )
                if flat_example is None:
                    flat_example = (w, xs)


def cyclic_range(w, m=3):
    W = [0.0]
    for a in w * 2:
        W.append(W[-1] + math.log2(m) - a)
    r = len(w)
    return max((max(W[i : i + r + 1]) - min(W[i : i + r + 1]) for i in range(r)))


out["flat_example"] = (
    None
    if flat_example is None
    else {"word": flat_example[0], "profile": list(map(str, flat_example[1]))}
)
out["range_controls"] = []
for w, m, c in [
    ((2,), 3, 1),
    ((2, 1, 2), 3, 1),
    ((1, 1, 3), 3, 1),
    ((1, 3), 3, 1),
    ((1, 1, 5), 5, 1),
    ((1, 3, 3), 5, 1),
    ((1,), 3, -1),
    ((1, 2), 3, -1),
    ((1, 1, 1, 2, 1, 1, 4), 3, -1),
]:
    xs = profile(w, m, c)
    h, H = (min(xs), max(xs))
    W = [0.0]
    for a in w:
        W.append(W[-1] + math.log2(m) - a)
    d0 = max(W) - min(W)
    dc = cyclic_range(w, m)
    out["range_controls"].append(
        dict(
            word=w, m=m, c=c, anchored=d0, cyclic=dc, spread_log=math.log2(float(H / h))
        )
    )
s = math.log2(3)
out["composition_tangent"] = math.log2(s / (s - 1))
print(json.dumps(out, indent=1))
json.dump(out, (HERE / "structural_tests.json").open("w"), indent=1)
