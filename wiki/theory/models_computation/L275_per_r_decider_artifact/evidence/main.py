#!/usr/bin/env python3
"""L275 (3) evidence: bounded cycle-face census, both signs.

Enumerates every parity word w with 1 <= m <= 7 ones (odd steps)
and length m <= n <= N_MAX, both signs c in {+1, -1}; solves the
cycle equation (2^n - 3^m) x_0 = rho_c(w) exactly; keeps positive
odd integer solutions whose orbit under T_c genuinely realizes w
(parity match at every step, return to x_0).  Checks:

  C1  the surviving c = -1 cycles are exactly the three known:
      {1}, {5, 7}, {17, 25, 37, 55, 41, 61, 91}.
  C2  the surviving c = +1 cycles are exactly the trivial {1, 2}
      (odd support {1}).

Default: N_MAX = 28 (seconds).  --quick: N_MAX = 24, reduced coverage.
--full is accepted and runs the default.
Exit 0 iff both checks pass.  This is a bounded corroboration of
the decider's no-length-cap verdict, not a re-proof.
"""

import sys
from itertools import combinations

KNOWN_MINUS = [frozenset({1}), frozenset({5, 7}),
               frozenset({17, 25, 37, 55, 41, 61, 91})]
KNOWN_PLUS = [frozenset({1})]


def orbit_realizes(x0, w, c):
    """Follow T_c from x0 along w; return odd support if w is realized."""
    x = x0
    support = set()
    for letter in w:
        if x <= 0 or (x % 2) != letter:
            return None
        if letter:
            support.add(x)
            x = (3 * x + c) // 2
        else:
            x //= 2
    return support if x == x0 else None


def main():
    n_max = 24 if "--quick" in sys.argv[1:] else 28
    found = {1: set(), -1: set()}
    n_words = 0
    for m in range(1, 8):
        p3 = 3 ** m
        for n in range(m, n_max + 1):
            d = (1 << n) - p3
            if d == 0:
                continue
            for ones in combinations(range(n), m):
                if 0 not in ones:
                    continue          # fix rotation: word starts odd
                n_words += 1
                for c in (1, -1):
                    rho = 0
                    left = m
                    for k in ones:
                        left -= 1
                        rho += c * (3 ** left) * (1 << k)
                    if rho % d:
                        continue
                    x0 = rho // d
                    if x0 <= 0 or x0 % 2 == 0:
                        continue
                    w = tuple(1 if i in ones else 0 for i in range(n))
                    support = orbit_realizes(x0, w, c)
                    if support:
                        found[c].add(frozenset(support))
    fails = []
    if sorted(found[-1], key=min) != sorted(KNOWN_MINUS, key=min):
        fails.append(f"C1: c=-1 cycles {sorted(map(sorted, found[-1]))}")
    if sorted(found[1], key=min) != sorted(KNOWN_PLUS, key=min):
        fails.append(f"C2: c=+1 cycles {sorted(map(sorted, found[1]))}")
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          f": cycle-face census, {n_words} rotation-fixed words, "
          f"m <= 7, n <= {n_max}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
