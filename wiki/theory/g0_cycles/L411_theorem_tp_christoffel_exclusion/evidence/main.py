#!/usr/bin/env python3
"""L411 evidence: the TP gcd bound on a small-slope Farey grid.

Regenerates, deterministically: all lower Christoffel words of
slope p/q (gcd(p,q) = 1) in the grid; every Farey-adjacent pair
(|p1 q2 - p2 q1| = 1) with D(u), D(v) of the same sign and
|D(u) D(v)| >= 2; every concatenation u^m v^n in the exponent
range; both signs c in {+1, -1}.  Checks with exact integers:

  C1  gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D(u^m v^n)| / 2.

Full grid, the default: p <= 21, q <= 13, m, n <= 4 (< 1 min).
--quick: p <= 13, q <= 8, m, n <= 3 (seconds), reduced coverage.
Exit 0 iff C1 holds on every generated case.
"""

import sys
from math import gcd

from tools import evidence_parser


def christoffel(p, q):
    n = p + q
    return tuple((((i + 1) * p) // n) - ((i * p) // n) for i in range(n))


def rho_d(w, c):
    b = sum(w)
    d = (1 << len(w)) - 3 ** b
    rho = 0
    ones_after = b
    for k, letter in enumerate(w):
        if letter:
            ones_after -= 1
            rho += c * (3 ** ones_after) * (1 << k)
    return rho, d


def main():
    args = evidence_parser('Check the L411 TP gcd bound on the small-slope '
                           'Farey grid.').parse_args()
    pmax, qmax, emax = (13, 8, 3) if args.quick else (21, 13, 4)
    slopes = [(p, q) for q in range(1, qmax + 1)
              for p in range(1, pmax + 1) if gcd(p, q) == 1]
    fails = []
    tested = 0
    for p1, q1 in slopes:
        for p2, q2 in slopes:
            if (p1, q1) == (p2, q2) or abs(p1 * q2 - p2 * q1) != 1:
                continue
            u = christoffel(p1, q1)
            v = christoffel(p2, q2)
            for c in (1, -1):
                _, du = rho_d(u, c)
                _, dv = rho_d(v, c)
                if du * dv <= 0 or abs(du * dv) < 2:
                    continue
                for m in range(1, emax + 1):
                    for n in range(1, emax + 1):
                        w = u * m + v * n
                        rho, d = rho_d(w, c)
                        tested += 1
                        if gcd(abs(rho), abs(d)) > abs(d) // 2:
                            fails.append(f"C1: u={p1}/{q1} v={p2}/{q2} "
                                         f"c={c:+d} m={m} n={n}")
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          f": TP gcd bound on {tested} cases "
          f"(p <= {pmax}, q <= {qmax}, m,n <= {emax})" +
          (" -- quick: reduced coverage" if args.quick else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
