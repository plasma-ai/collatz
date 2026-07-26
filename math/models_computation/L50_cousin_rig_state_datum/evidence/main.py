#!/usr/bin/env python3
"""L50 (3) evidence: saturation-cap arithmetic.

Computes, exactly, the multiplicative orders ord_{2^j}(3) and
ord_{2^j}(5) for j = 1..24 and the saturation caps
ord_{2^j}(m) * 2^j.  Checks:

  C1  caps agree for m = 3 vs m = 5 at every j in 1..24 except
      j = 2.
  C2  at j = 2 the caps are exactly 8 (m = 3) and 4 (m = 5).

Instant; exit 0 iff both checks pass.
"""

import sys


def ord_mod(m, mod):
    if mod <= 2:
        return 1
    x, k = m % mod, 1
    while x != 1:
        x = (x * m) % mod
        k += 1
    return k


def main():
    fails = []
    for j in range(1, 25):
        mod = 1 << j
        cap3 = ord_mod(3, mod) * mod
        cap5 = ord_mod(5, mod) * mod
        if j == 2:
            if (cap3, cap5) != (8, 4):
                fails.append(f"C2: j=2 caps ({cap3}, {cap5}) != (8, 4)")
        elif cap3 != cap5:
            fails.append(f"C1: j={j} caps differ ({cap3} vs {cap5})")
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") + ": saturation caps C1-C2, j = 1..24")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
