#!/usr/bin/env python3
"""Pin the bounded-demand density wall against the NT threshold 0.29047.

Runs the parity-level search in narrow density windows with tight slack
(the swing driver's default slack is 0.02; here the windows themselves are
narrow so the effective resolution is ~0.02). Reports the found word's
actual 1-density, its exact-scanner max demand, and WALL/FOUND per window.
"""

import types
swing = types.SimpleNamespace()
_ns = {"__name__": "swing"}
exec(open("family_and_evasion.py").read(), _ns)
swing.__dict__.update(_ns)

def run(lo, hi, N_d=1200, P0=12):
    found = swing.parity_bounded_search(N_d=N_d, P0=P0, lo=lo, hi=hi)
    if found is None:
        print(f"  window [{lo:.3f}, {hi:.3f}]: WALL (N_d={N_d}, P0={P0}, "
              f"dead-cap 60000)")
        return None
    ones = found.count(1)
    W = swing.parity_word(found)
    occ = swing.scan_occurrences(W)
    max_dm = max((L * (j - 1) for (_t, L, j, _dm) in occ), default=0)
    print(f"  window [{lo:.3f}, {hi:.3f}]: FOUND {len(found)} blocks, "
          f"actual 1-density {ones}/{len(found)} = {ones/len(found):.4f}, "
          f"parity len {len(W)}, exact-scanner max N1 demand = {max_dm} bits")
    return found

print("pinning the density wall (NT threshold = 2 - 1/(L3-1) = 0.29047):")
run(0.24, 0.27)
run(0.27, 0.285)
run(0.286, 0.294)
run(0.295, 0.310)
run(0.310, 0.340)
print("done")
