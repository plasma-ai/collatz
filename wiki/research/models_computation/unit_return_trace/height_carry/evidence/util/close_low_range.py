"""Exact closure of both low-range finite remainders.

Run rigorous_counts.py and minimum_counts.py first: their generated integer
arrays are the explicit witnesses checked here, not success flags. The
continued fraction is recomputed from a separate 1024-bit series enclosure.
Every comparison that implies exclusion uses integer powers.
"""

import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
bands = json.loads((HERE / "rigorous_counts.json").read_text())
mins = json.loads((HERE / "minimum_counts.json").read_text())
SCALE = 1 << 1024


def log_series(d, n=400):
    low = sum((2 * SCALE // ((2 * j + 1) * d ** (2 * j + 1)) for j in range(n)))
    tail = F(2 * SCALE, (2 * n + 1) * d ** (2 * n + 1)) / (1 - F(1, d * d))
    return (low, low + n + (tail.numerator + tail.denominator - 1) // tail.denominator)


l2lo, l2hi = log_series(3)
l32lo, l32hi = log_series(5)
lo = F(l2hi + l32lo, l2hi)
hi = F(l2lo + l32hi, l2lo)
R = 10**60
a, b = (lo, hi)
pm2, pm1, qm2, qm1 = (0, 1, 1, 0)
convergents = []
while True:
    aa, bb = (a.numerator // a.denominator, b.numerator // b.denominator)
    if not aa == bb:
        raise AssertionError("close_low_range.py: obligation at source line 34")
    p, q = (aa * pm1 + pm2, aa * qm1 + qm2)
    convergents.append([aa, p, q])
    if q > R:
        break
    pm2, pm1, qm2, qm1 = (pm1, p, qm1, q)
    a, b = (1 / (b - aa), 1 / (a - aa))
K = max((row[0] + 2 for row in convergents[1:]))
print(
    "finite CF",
    dict(R=R, K=K, terms=len(convergents), last=convergents[-1]),
    flush=True,
)
out = {"finite_cf": {"R": R, "K": K, "convergents": convergents}}


def first_length_at(r, num, den):
    rhs = 87**den * (1 << num) * r ** (143 * den // 10)
    ell = 1
    while 3 ** (ell * den) < rhs:
        ell += 1
    return ell


L = 1200
for key, R0 in (("21/20", 3600000), ("11/10", 10**60)):
    width = F(key)
    num, den = (width.numerator, width.denominator)
    M = bands[key]["M"]
    N = mins[key]["N"]

    def upper(ell):
        if ell <= L:
            return N[ell]
        k, rem = divmod(ell, L)
        return 2 * (ell + 1) * M[L] ** k * M[rem]

    ell0 = first_length_at(R0, num, den)
    if not upper(ell0) < R0:
        raise AssertionError("close_low_range.py: obligation at source line 66")
    end = max(ell0, L) + L
    for ell in range(ell0 + 1, end + 1):
        if not upper(ell) ** (143 * den // 10) * 87**den * (1 << num) < 3 ** (
            den * (ell - 1)
        ):
            raise AssertionError((key, ell))
    if not (2 * M[L]) ** 143 < 3 ** (10 * L):
        raise AssertionError("close_low_range.py: obligation at source line 72")
    out[key] = {"large_r_from": R0, "first_length": ell0, "last_base_length": end}
    print("large range closed", key, out[key], flush=True)
N = mins["11/10"]["N"]
R0 = 19
ell0 = 1
while 16 * 3**ell0 < 9 * K * R0**2:
    ell0 += 1
ell1 = ell0
while 16 * 3**ell1 < 9 * K * R**2:
    ell1 += 1
if not N[ell0] < R0:
    raise AssertionError("close_low_range.py: obligation at source line 84")
for ell in range(ell0 + 1, ell1 + 1):
    if not 9 * K * N[ell] ** 2 < 16 * 3 ** (ell - 1):
        raise AssertionError(ell)
out["middle_range"] = {
    "R0": R0,
    "R1": R,
    "K": K,
    "first_length": ell0,
    "last_length": ell1,
}
print("middle range closed", out["middle_range"], flush=True)
for r in range(2, R0):
    rlo, rhi = (r * lo, r * hi)
    A0 = rlo.numerator // rlo.denominator + 1
    if not A0 == rhi.numerator // rhi.denominator + 1:
        raise AssertionError("close_low_range.py: obligation at source line 93")
    if not (1 << A0) * 3075**r >= 3**r * 3076**r:
        raise AssertionError("close_low_range.py: obligation at source line 94")
out["small_r_closed"] = list(range(2, R0))
for key in ("21/20", "11/10"):
    if not mins["finite_cycle_survivors"][key]["remaining_r"] == []:
        raise AssertionError("close_low_range.py: obligation at source line 97")
M = bands["21/20"]["M"][L]
if not M**20000 < 3 ** (673 * L):
    raise AssertionError("close_low_range.py: obligation at source line 101")
if not M < 10**20:
    raise AssertionError("close_low_range.py: obligation at source line 102")
if not 261**673 < 2**20000:
    raise AssertionError("close_low_range.py: obligation at source line 103")
if not 10**293 < 3**620:
    raise AssertionError("close_low_range.py: obligation at source line 104")
if not F(293, 10) * F(673, 20000) < F(493, 500):
    raise AssertionError("close_low_range.py: obligation at source line 105")
if not 4 * (62 * 2000 + 7) * 10**20 < 10**28:
    raise AssertionError("close_low_range.py: obligation at source line 106")
if not F(7, 500) * 2 > F(1, 2000):
    raise AssertionError("close_low_range.py: obligation at source line 107")
if not M**383 > 3 ** (10 * L):
    raise AssertionError("close_low_range.py: obligation at source line 108")
out["local_extension"] = {
    "global_Delta_coefficient": 15,
    "local_range": "21/20",
    "r_from": "10^2000",
    "c24_block_rate_fails": True,
}
print("local extension", out["local_extension"], flush=True)
json.dump(out, (HERE / "close_low_range.json").open("w"), indent=1)
