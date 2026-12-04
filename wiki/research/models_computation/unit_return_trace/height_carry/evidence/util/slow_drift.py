"""Test the local-roughness repair and the remaining pair-size conditions."""

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"


def profile(w, keep=True):
    A = sum(w)
    D = (1 << A) - 3 ** len(w)
    if not D > 0:
        raise AssertionError("slow_drift.py: obligation at source line 13")
    C, p = (0, 0)
    for a in w:
        C = 3 * C + (1 << p)
        p += a
    C0 = C
    Cs = []
    low = high = C
    for a in w:
        if keep:
            Cs.append(C)
        low, high = (min(low, C), max(high, C))
        v = 3 * C + D
        if not v % (1 << a) == 0:
            raise AssertionError("slow_drift.py: obligation at source line 25")
        C = v >> a
        if not C % 2 == 1:
            raise AssertionError("slow_drift.py: obligation at source line 27")
    if not C == C0:
        raise AssertionError("slow_drift.py: obligation at source line 28")
    return (D, Cs, low, high, C0)


def primitive(w):
    pi = [0] * len(w)
    for i in range(1, len(w)):
        j = pi[i - 1]
        while j and w[i] != w[j]:
            j = pi[j - 1]
        if w[i] == w[j]:
            j += 1
        pi[i] = j
    p = len(w) - pi[-1]
    return len(w) % p != 0 or p == len(w)


out = {}
r, A = (20000, 31700)
if not 3**r < 1 << A < 2 * 3**r:
    raise AssertionError("slow_drift.py: obligation at source line 47")
P = [(A * j - 4 * min(j, r - j)) // r for j in range(r + 1)]
w = [P[j + 1] - P[j] for j in range(r)]
if not (min(w) == 1 and max(w) == 2 and (sum(w) == A) and primitive(w)):
    raise AssertionError("slow_drift.py: obligation at source line 50")
if not 3 ** (200 * 10) > 1392**10 * r**143:
    raise AssertionError("slow_drift.py: obligation at source line 51")
if not 3**r > 1 << 2 * P[r // 2] + 3:
    raise AssertionError("slow_drift.py: obligation at source line 53")
D, _, low, high, C0 = profile(w, False)
out["slow_drift"] = {
    "r": r,
    "A": A,
    "definition": "P_j=floor((A*j-4*min(j,r-j))/r), a_j=P_(j+1)-P_j",
    "cyclic_range_lower": "3/2",
    "cyclic_range_upper": "4",
    "L0_at_most": 200,
    "local_range_upper": "21/20",
    "original_denominator_D_over": math.gcd(D, C0),
    "D_bits": D.bit_length(),
    "minimum": low / D,
    "maximum": high / D,
}
print("slow drift", out["slow_drift"], flush=True)
if not (low > 5025 * D and math.gcd(D, C0) == 5):
    raise AssertionError("slow_drift.py: obligation at source line 63")
json.dump(out, (HERE / "slow_drift.json").open("w"), indent=1)
