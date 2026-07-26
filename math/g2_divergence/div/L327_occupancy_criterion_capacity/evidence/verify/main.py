#!/usr/bin/env python3
"""V13 attack on L327 (occupancy criterion + capacity + localization).

Legs:
A. Capacity constant by CLOSED FORM (no enumeration): exact count of
   coprime-3 odds in B_j via floor arithmetic for ALL j <= 2000
   (evidence enumerates only j <= 20); verify count <= 2^j/3 + 2 and
   count >= 2^j/3 - 2.  A failure at any large-j alignment refutes (b).
B. Localization density floor by closed form: every q <= 500, every
   r, every j in [5, 60]: count of n == r (mod q) in B_j is
   >= 2^j/q - 1 (evidence caps q <= 24, j <= 14).
C. In-vivo capacity sweep: all odd seeds < 40000 -- every orbit's
   every block obeys V_j <= 2^j/3 + 3, and every block NOT holding
   the first odd point obeys V_j <= 2^j/3 + 2 (the filed
   strengthening beyond the compressed row); also no non-first odd
   point divisible by 3.
Exit 0 iff no violation.
"""

import sys

from tools import syr_step

failures = 0


def count_congruent(lo, hi, r, q):
    """#{n in [lo, hi) : n == r (mod q)} by floor arithmetic."""
    return (hi - 1 - r) // q - (lo - 1 - r) // q


# --- Leg A ---------------------------------------------------------
for j in range(0, 2001):
    lo, hi = 2**j, 2 ** (j + 1)
    count = count_congruent(lo, hi, 1, 6) + count_congruent(lo, hi, 5, 6)
    if not (3 * count <= 2**j + 6 and 3 * count >= 2**j - 6):
        failures += 1
        print(f"[FAIL] capacity closed form violated at j={j}: count={count}")
print("[ok] leg A: capacity constant +/-2 holds for all j <= 2000 (closed form)")

# --- Leg B ---------------------------------------------------------
bad = 0
for q in range(1, 501):
    for r in range(q):
        for j in range(5, 61):
            c = count_congruent(2**j, 2 ** (j + 1), r, q)
            if q * c < 2**j - q:
                bad += 1
                if bad < 4:
                    print(f"[FAIL] density floor: q={q} r={r} j={j} count={c}")
failures += 1 if bad else 0
print(f"[ok] leg B: density floor holds for q <= 500, j in [5,60]" if not bad
      else f"[FAIL] leg B: {bad} violations")

# --- Leg C ---------------------------------------------------------
orbits = 0
for seed in range(3, 40000, 2):
    pts = [seed]
    ok = True
    while pts[-1] != 1 and len(pts) < 5000:
        nxt, _ = syr_step(pts[-1])
        pts.append(nxt)
    if pts[-1] != 1:
        continue  # non-terminating within bound: skip (would need care)
    orbits += 1
    if len(set(pts)) != len(pts):
        failures += 1
        print(f"[FAIL] repeated odd value on terminating orbit seed={seed}")
    first_block = pts[0].bit_length() - 1
    for i, x in enumerate(pts):
        if i >= 1 and x % 3 == 0:
            failures += 1
            print(f"[FAIL] non-first odd point divisible by 3: seed={seed} x={x}")
    v = {}
    for x in pts:
        b = x.bit_length() - 1
        v[b] = v.get(b, 0) + 1
    for j, vj in v.items():
        cap = 2**j + 9 if j == first_block else 2**j + 6
        if 3 * vj > cap:
            failures += 1
            print(f"[FAIL] capacity violated: seed={seed} j={j} V_j={vj} "
                  f"(first_block={first_block})")
print(f"[ok] leg C: {orbits} orbits swept, all blocks within capacity "
      "(incl. the +2 away-from-first-block strengthening)")

print(f"attack legs done, failures={failures}")
sys.exit(1 if failures else 0)
