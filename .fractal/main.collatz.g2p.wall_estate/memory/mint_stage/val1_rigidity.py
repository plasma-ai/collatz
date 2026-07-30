#!/usr/bin/env python3
"""CONVERGE 21.3 -- N12: rigidity of valuation-1 runs in the signed Syracuse orbit.

CLAIM.  For odd m (any sign) let m_0 = m, m_{k+1} = (3 m_k + 1)/2^(v_k),
v_k = v_2(3 m_k + 1).  Then

    v_0 = v_1 = ... = v_{r-1} = 1   <==>   m == -1  (mod 2^(r+1)).

Consequently a margin m != -1 admits at most  r <= log2(|m|+1) - 1  consecutive
valuation-1 steps from its own start, and (with the staged spine reduction S,
which makes the event chain's valuations the margin orbit's valuations before
the gate) the event chain cannot hold a long valuation-1 run unless m = -1.

All-assert over every odd m in a box and every r; exits 0.
"""
import sys

def v2(n):
    n = abs(n); k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

M = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 18
runs = {}
for m in range(-M, M + 1):
    if m % 2 == 0:
        continue
    x, r = m, 0
    while r < RMAX and v2(3 * x + 1) == 1:
        x = (3 * x + 1) // 2
        r += 1
    # forward direction: r consecutive valuation-1 steps  ==>  m = -1 mod 2^(r+1)
    assert (m + 1) % (1 << (r + 1)) == 0, (m, r)
    # sharpness: the run stops exactly there, so m != -1 mod 2^(r+2) unless capped
    if r < RMAX:
        assert (m + 1) % (1 << (r + 2)) != 0, (m, r)
    runs.setdefault(r, []).append(m)
print(f"N12 VALUATION-1 RUN RIGIDITY: |m| <= {M} odd, r cap {RMAX}")
print("  r  ->  count, smallest |m| with a run of exactly r (m != -1)")
for r in sorted(runs):
    ms = [x for x in runs[r] if x != -1]
    lo = min(ms, key=abs) if ms else None
    print(f"  {r:3d} -> {len(runs[r]):6d}   smallest |m|: "
          f"{abs(lo) if lo is not None else '--'} (m={lo}); 2^(r+1)-1 = "
          f"{(1 << (r + 1)) - 1}")
print("  equivalence m == -1 mod 2^(r+1) asserted in both directions: PASS")
print("  => a margin m != -1 with |m| <= M sustains at most "
      f"r = {max(r for r in runs if [x for x in runs[r] if x != -1])} "
      "valuation-1 steps in this box, and r <= log2(|m|+1)-1 in general")
