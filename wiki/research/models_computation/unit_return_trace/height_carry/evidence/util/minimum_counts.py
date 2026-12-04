"""Count range-bounded words exactly by their unique minimum.

N(n,delta) = sum_{p=0}^n R(p,delta) F(n-p,delta), where F and R
are forward and reversed walks confined to [0,delta] starting at zero.
Irrationality makes each word's minimum unique. This removes the
multiple-start overcount in U.
"""

import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from exact_counts import SCALE, SHI, SLO, cel, exact_words, flr, l2lo


def counts(n, width):
    arrays = []
    for reverse in (False, True):
        cur = {0: 1}
        arr = [1]
        for j in range(1, n + 1):
            low, high = (cel(j), flr(j, width)) if reverse else (cel(j, -width), flr(j))
            nxt = {
                v: sum((cn for u, cn in cur.items() if u < v))
                for v in range(low, high + 1)
            }
            cur = {v: cn for v, cn in nxt.items() if cn}
            arr.append(sum(cur.values()))
        arrays.append(arr)
    fw, rev = arrays
    exact = [sum((rev[j] * fw[l - j] for j in range(l + 1))) for l in range(n + 1)]
    return (exact, fw, rev)


out = {}
for width in (F(1), F(21, 20), F(11, 10)):
    N, fw, rev = counts(1200, width)
    for n in range(1, 13):
        if not N[n] == exact_words(n, width):
            raise AssertionError("minimum_counts.py: obligation at source line 39")
    if width == 1:
        if not all((v == j + 1 for j, v in enumerate(N))):
            raise AssertionError("minimum_counts.py: obligation at source line 40")
    out[str(width)] = {"N": N, "forward": fw, "reverse": rev}
    print(
        str(width),
        {n: N[n] for n in (10, 20, 30, 50, 100, 200, 400, 800, 1200)},
        flush=True,
    )
bound = 3600000
best = None
for r in range(1, bound + 1):
    low, high = (r * SLO // SCALE, r * SHI // SCALE)
    if not low == high:
        raise AssertionError("minimum_counts.py: obligation at source line 50")
    e = (low + 1) * SCALE - r * SHI
    val = r * e
    if best is None or val < best[0]:
        best = (val, r, low + 1)
K = SCALE // best[0] + 1
if not K * best[0] > SCALE:
    raise AssertionError("minimum_counts.py: obligation at source line 55")
out["finite_measure"] = {
    "R": bound,
    "K": K,
    "minimizer_r": best[1],
    "minimizer_A": best[2],
    "r_epsilon_lower_numerator": best[0],
    "scale": SCALE,
}
print(
    "finite_measure",
    {
        k: v
        for k, v in out["finite_measure"].items()
        if k not in ("scale", "r_epsilon_lower_numerator")
    },
    flush=True,
)
if not 2**11 * 4**10 < 9**10:
    raise AssertionError("minimum_counts.py: obligation at source line 62")
if not l2lo * 3 > 2 * SCALE:
    raise AssertionError("minimum_counts.py: obligation at source line 63")
bad = {}
for key in ("21/20", "11/10"):
    N = out[key]["N"]
    survivors = []
    ell = 1
    for r in range(2, bound + 1):
        while 16 * 3**ell < 9 * K * r * r:
            ell += 1
        if r <= N[ell]:
            survivors.append(r)
        elif not ell <= r:
            raise AssertionError("minimum_counts.py: obligation at source line 72")
    remaining = []
    for r in survivors:
        A = cel(r)
        if (1 << A) * 3075**r < 3**r * 3076**r:
            remaining.append(r)
    bad[key] = {"surviving_r_before_height_floor": survivors, "remaining_r": remaining}
    print("finite cycle survivors", key, bad[key], flush=True)
out["finite_cycle_survivors"] = bad
json.dump(out, (HERE / "minimum_counts.json").open("w"), indent=1)
