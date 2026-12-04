"""First test of a fixed-prime transfer on a genuine bounded word family.

Count positive exponent words with W_j in [-3/2,3/2], total A, and
C_word modulo a small prime divisor of 2^A-3^r. Exact band decisions,
exact integer counts. This is a fixed strip, not every translated strip.
"""

import json
import math
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from exact_counts import cel, flr

cap = 100000
sieve = bytearray(b"\x01") * (cap + 1)
sieve[:2] = b"\x00\x00"
for i in range(2, math.isqrt(cap) + 1):
    if sieve[i]:
        sieve[i * i : cap + 1 : i] = b"\x00" * ((cap - i * i) // i + 1)
primes = [i for i in range(2, cap + 1) if sieve[i]]
out = {}
for r, A in ((306, 485), (665, 1054)):
    D = (1 << A) - 3**r
    ps = [p for p in primes if D % p == 0]
    selected = [p for p in ps if p <= 5000][:3]
    ans = {
        "r": r,
        "A": A,
        "D_sign": 1 if D > 0 else -1,
        "small_prime_factors": ps,
        "counts": [],
    }
    if not math.gcd(r, A) == 1:
        raise AssertionError("small_prime_test.py: obligation at source line 28")
    for p in selected:
        cur = {0: [1] + [0] * (p - 1)}
        for j in range(1, r + 1):
            low, high = (cel(j, -F(3, 2)), flr(j, F(3, 2)))
            nxt = {v: [0] * p for v in range(low, high + 1)}
            for u, arr in cur.items():
                vlist = [v for v in nxt if v > u]
                shift = pow(2, u, p)
                for c, count in enumerate(arr):
                    if not count:
                        continue
                    cc = (3 * c + shift) % p
                    for v in vlist:
                        nxt[v][cc] += count
            cur = nxt
        counts = cur[A]
        total = sum(counts)
        zero = counts[0]
        if not (total and zero and all(counts)):
            raise AssertionError("small_prime_test.py: obligation at source line 45")
        ans["counts"].append(
            {
                "p": p,
                "total": str(total),
                "zero": str(zero),
                "p_times_zero_over_total": p * zero / total,
                "exact_deviation_numerator": str(p * zero - total),
                "occupied_residues": sum((bool(v) for v in counts)),
            }
        )
    out[str(r)] = ans
    print(ans, flush=True)
json.dump(out, (HERE / "small_prime_test.json").open("w"), indent=1)
