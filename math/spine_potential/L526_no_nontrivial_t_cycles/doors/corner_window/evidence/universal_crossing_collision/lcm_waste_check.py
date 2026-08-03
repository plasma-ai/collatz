#!/usr/bin/env python3
"""CONVERGE 133.1 new work -- the Mertens waste of an lcm of r conductors.

Tests the estimate  log2 lcm(c_1..c_r) ~ r*(log2 cbar - log2 r)  for r >> 1 and
conductors of size C, i.e. that the per-item lcm yield DEGRADES like log2 r.  The
prediction comes from Mertens: the coprimality defect is
  sum_p log2 p * (sum_nu v_p(c_nu) - max_nu v_p(c_nu)) ~ r * sum_{p<=r} log2 p / p
                                                       ~ r * log2 r.
Two populations: uniform random odd integers (the null model) and actual Collatz
crossing conductors with the 3-part removed (the object MCLD is about).
"""

import random
from math import gcd, log2

K_CORNER = 205632218873398596256
T0 = 11235001691093021257301


def lcm_bits(cs):
    L = 1
    for c in cs:
        L = L * c // gcd(L, c)
    return log2(L)


def v2(m):
    e = 0
    while m % 2 == 0:
        m //= 2
        e += 1
    return e


def crossing_conductors(x, want):
    """The 3-free crossing conductors c_nu along the actual trajectory of x."""
    cs = []
    while len(cs) < want:
        s = v2(x + 1)
        u = (x + 1) // 2 ** s
        while u % 3 == 0:                      # c_nu = u / 3^{v3(u)} once f >= b
            u //= 3
        if u > 1:
            cs.append(u)
        # advance past this crossing: s ones then the zero run
        y = 3 ** s * ((x + 1) // 2 ** s) - 1
        x = y // 2 ** v2(y)
        if x <= 1:
            x = 2 * random.Random(len(cs)).randrange(2 ** 39, 2 ** 40) + 1
    return cs


def report(label, sample, r_values):
    print(f"-- {label}", flush=True)
    for r in r_values:
        cs = sample(r)
        bits = lcm_bits(cs)
        prod = sum(log2(c) for c in cs)
        cbar = prod / r
        pred = r * (cbar - log2(r))
        print(f"   r={r:7d}  log2 cbar={cbar:6.2f}  log2 prod/r={prod / r:6.2f}  "
              f"log2 lcm/r={bits / r:6.2f}  predicted={pred / r:6.2f}  "
              f"waste/r={(prod - bits) / r:6.2f}  (log2 r={log2(r):5.2f})", flush=True)


if __name__ == "__main__":
    rng = random.Random(99)
    report("uniform random odd integers of 30 bits",
           lambda r: [2 * rng.randrange(2 ** 28, 2 ** 29) + 1 for _ in range(r)],
           [10, 100, 1000, 10000, 100000])
    report("uniform random odd integers of 70 bits",
           lambda r: [2 * rng.randrange(2 ** 68, 2 ** 69) + 1 for _ in range(r)],
           [10, 100, 1000, 10000, 100000])
    report("actual Collatz crossing conductors (3-part removed), start ~2^40",
           lambda r: crossing_conductors(2 * rng.randrange(2 ** 39, 2 ** 40) + 1, r),
           [10, 100, 1000, 5000])

    print("\n-- corner extrapolation (the MCLD requirement is 5.52 bits per crossing)",
          flush=True)
    for log2r in (30, 50, 60, 64, 65.9, 67):
        cbar = 73.4 - 2.0                       # floor minus a mean run length of 2
        print(f"   log2 r={log2r:5.1f}  heuristic yield={cbar - log2r:6.2f} bits/crossing"
              f"  {'BEATS' if cbar - log2r > 5.52 else 'FAILS'} the 46-fold growth",
          flush=True)
    print(f"   crossover at log2 r = {73.4 - 2.0 - 5.52:.2f}, i.e. r = "
          f"{2 ** (73.4 - 2.0 - 5.52):.3E}; the corner's crossing count is at most "
          f"K/2 = {K_CORNER / 2:.3E}", flush=True)
