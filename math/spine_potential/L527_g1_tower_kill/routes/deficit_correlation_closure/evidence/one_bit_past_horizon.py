#!/usr/bin/env python3
"""THE MINIMAL OPEN INSTANCE: one letter past the horizon.

Claim under measurement: over odd n < 2^beta, P(T^beta(n) odd) -> 1/2.
Equivalent (dictionary form): over all length-beta cylinders, the balance of
the ATOM's next letter -- the carry bit  bit_beta(3^{O(w)} R(w) + C(w)).
Exact balance over the full modulus 2^{beta+1} is trivial (Theorem A);
the top-zero slice is open.  Measure the defect and its decay in beta."""

def defect(beta):
    odd = tot = 0
    for n in range(1, 1 << beta, 2):
        x = n
        for _ in range(beta):
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        tot += 1
        odd += x & 1
    return odd / tot - 0.5

print(f"{'beta':>5} {'P(odd)-1/2':>12} {'log2|defect|':>13}")
from math import log2
for beta in range(8, 23):
    d = defect(beta)
    l = log2(abs(d)) if d != 0 else float("-inf")
    print(f"{beta:>5} {d:>+12.6f} {l:>13.2f}")
