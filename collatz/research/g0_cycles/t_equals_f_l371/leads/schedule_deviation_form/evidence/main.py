#!/usr/bin/env python3
"""Exact checks for the schedule-deviation lead on L371's ladder.

1. The even-step count identity f_{i_j} = i_j - (j-1) on all odd starts
   below 2^12, iterated to shortcut depth 40 (every even step of every
   sampled orbit checks the identity: at the j-th even step, the number
   of odd steps seen equals its time minus the evens seen).
2. The window-pinch corollaries at the corner cell, pure integers:
   floor((X*+1) * 3^100 / (t_0 * 2^100)) = 623631067620920772, so at
   least E - that = 119663505913402451337 even steps have d_j > 100.
3. The forced-lag certificate: (X*+1) * 3^112 < E * t_0 * 2^112 (so some
   d_j > 112), and (X*+1) * 3^113 > E * t_0 * 2^113 (so 113 fails) --
   the exact integer pair behind the "> 112.97" display.

Deterministic, stdlib only. Prints one PASS line per check; exit 0 iff
all pass.
"""

import sys

FAILS = []


def check(label, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + ("  " + detail if detail else ""))
    if not ok:
        FAILS.append(label)


# corner-cell constants (as on L619 / L370(3) / L230)
K = 205632218873398596256
A = 325919355854421968365
t0 = 11235001691093021257301
Xs = 17233559145553948757361
E = A - K

# --- check 1: f_{i_j} = i_j - (j-1) on sampled orbits -------------------
bad = 0
orbits = 0
for x in range(1, 1 << 12, 2):
    n = x
    f = 0          # odd steps seen
    evens = 0      # even steps seen
    for i in range(40):
        if n % 2 == 1:
            n = (3 * n + 1) // 2
            f += 1
        else:
            # this is the (evens+1)-th even step, at time i, f_i = f
            j = evens + 1
            if f != i - (j - 1):
                bad += 1
            n //= 2
            evens += 1
    orbits += 1
check(
    "even-step identity f_{i_j} = i_j - (j-1) on all odd x < 2^12, depth 40",
    bad == 0,
    f"{orbits} orbits, 0 violations" if bad == 0 else f"{bad} violations",
)

# --- check 2: the D = 100 tail count, exact integers --------------------
bound_100 = ((Xs + 1) * 3**100) // (t0 * 2**100)
check(
    "floor((X*+1) 3^100 / (t_0 2^100)) = 623631067620920772",
    bound_100 == 623631067620920772,
    f"got {bound_100}",
)
tail_count = E - bound_100
check(
    "at least 119663505913402451337 even steps have d_j > 100",
    tail_count == 119663505913402451337,
    f"E - bound = {tail_count}",
)

# --- check 3: the forced-lag certificate at D = 112 / 113 ---------------
holds_112 = (Xs + 1) * 3**112 < E * t0 * 2**112
fails_113 = (Xs + 1) * 3**113 > E * t0 * 2**113
check("(X*+1) 3^112 < E t_0 2^112  (some d_j > 112)", holds_112)
check("(X*+1) 3^113 > E t_0 2^113  (the D = 113 form fails)", fails_113)

print()
if FAILS:
    print(f"{len(FAILS)} FAILURES: {FAILS}")
    sys.exit(1)
print("5/5 checks passed")
sys.exit(0)
