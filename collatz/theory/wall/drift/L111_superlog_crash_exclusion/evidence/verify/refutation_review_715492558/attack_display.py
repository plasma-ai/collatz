#!/usr/bin/env python3
"""Reviewer attacks on L111 clause (i): independent route and counterexample search.

Route A (author's): big-integer comparison 3^{6k} * 20 * p * n0^6 >= 2^{6e}.
Route B (mine, structurally different): exact rational chain
  (a) identity n_p == n0 * 3^k / 2^e * P_p  (P_p exact Fraction over odd values),
  (b) P_p <= C(k) := prod_{i=1..k} (1 + 1/(3(2i-1)))  (distinct odd values),
  (c) C(k)^6 <= 20 * k  for the k met  (so ln C(k) < 1/2 + (1/6) ln k since 20 < e^3),
  (d) hence n_p >= 1 gives the display; check the display itself via Route A only
      as a cross-check of the chain's conclusion.
Also: the display MUST eventually fail once odd values repeat (cycle 1,4,2), which
shows the distinctness hypothesis is load-bearing and the check has teeth on
real orbit data.

Exact arithmetic only.
"""

import sys
from fractions import Fraction
from math import factorial, log

LB = 20


def certify_lb():
    e_lower = sum(Fraction(1, factorial(i)) for i in range(13))
    return Fraction(LB) < e_lower ** 3


def ride_c(n0, steps):
    """Charter ride; yields (p, k, e, n_p, odds tuple, P_p Fraction)."""
    n, k, e, odds, P = n0, 0, 0, [], Fraction(1)
    out = [(0, 0, 0, n0, (), Fraction(1))]
    for p in range(1, steps + 1):
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            P *= Fraction(3 * n + 1, 3 * n)
            odds.append(n)
            n, k = 3 * n + 1, k + 1
        out.append((p, k, e, n, tuple(odds), P))
    return out


def display_A(n0, p, k, e):
    if k >= 1:
        return 3 ** (6 * k) * LB * p * n0 ** 6 >= 2 ** (6 * e)
    return n0 >= 2 ** e


def cap_C(kmax):
    """Exact C(k) for k = 0..kmax."""
    out = [Fraction(1)]
    c = Fraction(1)
    for i in range(1, kmax + 1):
        c *= Fraction(3 * (2 * i - 1) + 1, 3 * (2 * i - 1))
        out.append(c)
    return out


def main():
    fails = []
    assert certify_lb(), "LB certificate failed"

    # --- Route B chain on the author's rides plus extra ones
    rides = [(27, 111), (703, 170), (64, 6), (871, 178), (63728127, 300),
             (9780657630, 1132), (1, 3), (3, 7), (7, 16), (2 ** 20, 20)]
    for n0, steps in rides:
        data = ride_c(n0, steps)
        kmax = data[-1][1]
        C = cap_C(kmax)
        for (p, k, e, n, odds, P) in data:
            # (a) exact identity
            if Fraction(n0) * Fraction(3 ** k, 2 ** e) * P != n:
                fails.append(("identity", n0, p))
            if p == 0:
                continue
            distinct = len(set(odds)) == len(odds)
            if distinct:
                # (b) packing cap
                if P > C[k]:
                    fails.append(("cap P<=C(k)", n0, p))
                # (c) C(k)^6 <= 20 k
                if k >= 1 and C[k] ** 6 > LB * k:
                    fails.append(("C(k)^6<=20k", n0, p))
                # (d) display via route A must then hold
                if not display_A(n0, p, k, e):
                    fails.append(("display A under distinctness", n0, p))
    print("Route B chain on rides:", "no failures" if not fails else fails)

    # --- C(k)^6 <= 20 k for k up to 3000 exactly (chain step (c) in general)
    C = cap_C(3000)
    bad = [k for k in range(1, 3001) if C[k] ** 6 > LB * k]
    print("C(k)^6 <= 20k exact for k<=3000:", "holds" if not bad else bad[:5])
    # ratio C(k)^6 / k at the end, as float commentary
    print("  C(3000)^6/3000 ~", float(C[3000] ** 6 / 3000), " (e^3 ~ 20.0855)")

    # --- counterexample search: every n0 <= N, every cut until first repeated value
    N = 20000
    worst = None  # smallest slack ratio LHS/RHS on distinct cuts
    first_fail_after_repeat = 0
    total_cuts = 0
    for n0 in range(1, N + 1):
        n, k, e, seen, p = n0, 0, 0, {n0}, 0
        repeated = False
        while True:
            p += 1
            if n % 2 == 0:
                n, e = n // 2, e + 1
            else:
                n, k = 3 * n + 1, k + 1
            if not repeated and n in seen:
                repeated = True
                # from here odd values will repeat; display must fail eventually
                q = p
                while display_A(n0, p, k, e):
                    p += 1
                    if n % 2 == 0:
                        n, e = n // 2, e + 1
                    else:
                        n, k = 3 * n + 1, k + 1
                    if p > q + 100000:
                        fails.append(("display never failed after repeat", n0))
                        break
                first_fail_after_repeat += 1
                break
            seen.add(n)
            total_cuts += 1
            if not display_A(n0, p, k, e):
                fails.append(("display FAILS on distinct-value cut", n0, p, k, e))
            if k >= 1:
                lhs = 3 ** (6 * k) * LB * p * n0 ** 6
                rhs = 2 ** (6 * e)
                r = Fraction(lhs, rhs)
                if worst is None or r < worst[0]:
                    worst = (r, n0, p, k, e)
    print(f"Search n0<={N}: distinct-value cuts checked={total_cuts}; "
          f"orbits whose display failed after a value repeat={first_fail_after_repeat}")
    print("  tightest distinct-cut slack LHS/RHS =", float(worst[0]),
          "at (n0,p,k,e)=", worst[1:])

    # --- tightness of the constant: the smallest c such that
    #     3^{6k} c p n0^6 >= 2^{6e} at every distinct cut for n0<=N (float commentary)
    print("  => a constant c >= %.4f would already pass all these cuts (e^3 needed only via L63's proof)"
          % float(1 / worst[0] * LB))

    print("FAILS:", fails if fails else "none")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
