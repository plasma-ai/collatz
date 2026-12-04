"""Small exact checks for the analytic repairs and the one-edit covering."""

import json
import math
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
if not F(8, 2050) < F(1, 256):
    raise AssertionError("analytic_checks.py: obligation at source line 8")
if not F(9, 4 * 3**7) < F(1, 256):
    raise AssertionError("analytic_checks.py: obligation at source line 9")
if not F(11, 10) - F(1, 256) == F(1403, 1280):
    raise AssertionError("analytic_checks.py: obligation at source line 10")
if not F(69, 100) > F(20, 29):
    raise AssertionError("analytic_checks.py: obligation at source line 11")
if not F(1, 2050) < F(1, 1000):
    raise AssertionError("analytic_checks.py: obligation at source line 12")
if not 2**3 < 3**2:
    raise AssertionError("analytic_checks.py: obligation at source line 13")
if not (87 * F(5, 2) < 3**5 and 2**5 < F(5, 2) ** 4):
    raise AssertionError("analytic_checks.py: obligation at source line 14")
if not F(1000, 3) - 8 > F(434, 15) * 7:
    raise AssertionError("analytic_checks.py: obligation at source line 15")
if not F(1, 3) > F(434, 15000):
    raise AssertionError("analytic_checks.py: obligation at source line 16")
tested = 0
for r in range(2, 31):
    for b in range(1, r):
        base = [1 + (i + 1) * b // r - i * b // r for i in range(r)]
        d = math.gcd(r, b)
        K = -pow(b, -1, r) % r if d == 1 else r // d
        if not 0 < K < r:
            raise AssertionError("analytic_checks.py: obligation at source line 23")
        for p in range(r):
            q = (p + 1) % r
            if base[p] == base[q]:
                continue
            w = base.copy()
            w[p], w[q] = (w[q], w[p])
            z = [w[i] != w[(i + K) % r] for i in range(r)]
            if not any(z):
                g = r
            else:
                run = g = 0
                for i in range(2 * r):
                    run = 0 if z[i % r] else run + 1
                    g = max(g, run)
            if not (sum(z) <= 6 and g >= -(-(r - 6) // 3)):
                raise AssertionError((r, b, p, g))
            tested += 1
for xs in ([1, 3, 5, 7, 9], [5, 7], [17, 25, 37, 55, 41, 61, 91], [13, 33, 83]):
    h = min(xs)
    if not sum((F(1, x) for x in xs)) <= sum((F(1, h + 2 * j) for j in range(len(xs)))):
        raise AssertionError("analytic_checks.py: obligation at source line 40")
out = {
    "one_edit_agreement_tests": tested,
    "ordinary_height_spread_exponent": "1403/1280",
    "sqrt_edit_scope": "r>=1000000 and k<=sqrt(r)/2",
    "control_harmonic_checks": 4,
}
print(out)
json.dump(out, (HERE / "analytic_checks.json").open("w"), indent=1)
if not 2 * 64**64 < 65**64:
    raise AssertionError("analytic_checks.py: obligation at source line 47")
if not F(696 * 65, 64) < 729:
    raise AssertionError("analytic_checks.py: obligation at source line 48")
if not F(25) - F(217, 15) > 8:
    raise AssertionError("analytic_checks.py: obligation at source line 49")
