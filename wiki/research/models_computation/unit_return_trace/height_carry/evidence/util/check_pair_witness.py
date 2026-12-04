"""Check the retained hard word without repeating its random search."""

import json
import math
from fractions import Fraction as F
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
HERE = BASE / "output"
ASSETS = BASE / "assets"
witness = json.loads((ASSETS / "wide_word.json").read_text())
w = witness["word"]
if not all(isinstance(a, int) and a >= 1 for a in w):
    raise AssertionError("first word must have positive integer exponents")
r, A = (len(w), sum(w))
D = (1 << A) - 3**r
C = 0
prefix = 0
for j, a in enumerate(w):
    C += 3 ** (r - j - 1) * (1 << prefix)
    prefix += a
if not (
    r == 306 and A == 485 and (str(D) == witness["D"]) and (str(C) == witness["C0"])
):
    raise AssertionError("check_pair_witness.py: obligation at source line 19")
if not (math.gcd(r, A) == 1 and math.gcd(C, D) == 1):
    raise AssertionError("check_pair_witness.py: obligation at source line 20")
Cs = [C]
for a in w[:-1]:
    num = 3 * Cs[-1] + D
    if not num % (1 << a) == 0:
        raise AssertionError("check_pair_witness.py: obligation at source line 24")
    Cs.append(num >> a)
if not 3 * Cs[-1] + D == (1 << w[-1]) * Cs[0]:
    raise AssertionError("check_pair_witness.py: obligation at source line 26")
if not all((c % 2 and c > 1025 * D for c in Cs)):
    raise AssertionError("check_pair_witness.py: obligation at source line 27")
for cut, value in enumerate(Cs):
    direct = prefix = 0
    for j in range(r):
        direct += 3 ** (r - j - 1) * (1 << prefix)
        prefix += w[(cut + j) % r]
    if direct != value:
        raise AssertionError(("first rotated numerator", cut))
worst = None
for i in range(r):
    for j in range(i):
        S = abs(Cs[i] - Cs[j])
        if not S:
            raise AssertionError(("first repeated phase", j, i))
        v2 = (S & -S).bit_length() - 1
        v3 = 0
        ss = S
        while ss % 3 == 0:
            ss //= 3
            v3 += 1
        divisor = (1 << v2) * 3**v3
        if not S > 3 * D * divisor:
            raise AssertionError("check_pair_witness.py: obligation at source line 39")
        ratio = F(S, D * divisor)
        if worst is None or ratio < worst[0]:
            worst = (ratio, j, i, v2, v3)
ell = 1
while 2 * 3**ell * D <= max(Cs) - min(Cs):
    ell += 1
if not ell == 22:
    raise AssertionError("check_pair_witness.py: obligation at source line 44")
if not len({tuple((w[(i + j) % r] for j in range(ell))) for i in range(r)}) == r:
    raise AssertionError("check_pair_witness.py: obligation at source line 45")
out = {
    "all_pairs": r * (r - 1) // 2,
    "strict_size_margin": 3,
    "worst_pair": list(worst[1:]),
    "minimum_ratio_exact": str(worst[0]),
    "C0_mod_929": C % 929,
    "D_mod_929": D % 929,
    "max_exponent": max(w),
    "original_denominator_is_D": True,
}
second = json.loads((ASSETS / "prime_word.json").read_text())
sw = second["word"]
if not all(isinstance(a, int) and a >= 1 for a in sw):
    raise AssertionError("second word must have positive integer exponents")
if not (len(sw) == r and sum(sw) == A):
    raise AssertionError("check_pair_witness.py: obligation at source line 51")
SC = 0
sp = 0
for j, a in enumerate(sw):
    SC += 3 ** (r - j - 1) * (1 << sp)
    sp += a
if not (str(SC) == second["C0"] and math.gcd(SC, D) == 929 and (D > 929)):
    raise AssertionError("check_pair_witness.py: obligation at source line 57")
SV = [SC]
for a in sw[:-1]:
    num = 3 * SV[-1] + D
    if not num % (1 << a) == 0:
        raise AssertionError("check_pair_witness.py: obligation at source line 61")
    SV.append(num >> a)
if not 3 * SV[-1] + D == (1 << sw[-1]) * SV[0]:
    raise AssertionError("check_pair_witness.py: obligation at source line 63")
if not all((c % 2 and c > 1025 * D for c in SV)):
    raise AssertionError("check_pair_witness.py: obligation at source line 64")
for cut, value in enumerate(SV):
    direct = prefix = 0
    for j in range(r):
        direct += 3 ** (r - j - 1) * (1 << prefix)
        prefix += sw[(cut + j) % r]
    if direct != value:
        raise AssertionError(("second rotated numerator", cut))
sworst = None
for i in range(r):
    for j in range(i):
        S = abs(SV[i] - SV[j])
        if not S:
            raise AssertionError(("second repeated phase", j, i))
        vp = S & -S
        rem = S // vp
        while rem % 3 == 0:
            vp *= 3
            rem //= 3
        if not S > D * vp:
            raise AssertionError("check_pair_witness.py: obligation at source line 74")
        ratio = F(S, D * vp)
        if sworst is None or ratio < sworst[0]:
            sworst = (ratio, j, i)
out["sieved_witness"] = {
    "all_pairs": r * (r - 1) // 2,
    "gcd_C_D": 929,
    "minimum_ratio_exact": str(sworst[0]),
    "worst_pair": list(sworst[1:]),
    "original_denominator_is_D_over_929": True,
}
print(json.dumps(out, indent=1))
json.dump(out, (HERE / "check_pair_witness.json").open("w"), indent=1)
