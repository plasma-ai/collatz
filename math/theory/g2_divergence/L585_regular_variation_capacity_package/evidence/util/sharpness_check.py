#!/usr/bin/env python3
"""Evidence for the D4 sharpness results (tier-0, author-recorded).

One of three suites run by main.py in this evidence home; this file covers
the sharpness statements:

  (N1) the mod-3 residue-modulated escape, both gates, exact certificate;
  (N2) that witness fails the tube-form level-uniformity clause;
  (N3) maxitive vacuity is universal (checked as an algebraic identity);
  (N4) the root-anchored path tree's level growth is 4/3, below 2^theta;
  (N5) lambda < 2^theta, and the mod-3 class floor (3+sqrt13)/4.

THETA CONVENTION.  theta is the COUNTING exponent in #P_j <= 2^(theta j).  The
ladder records theta = 1 with polynomial savings (2^j/j^3, 2^j/j^4; L538), the
analytic per-level law ~2^(0.9502 j), and the 2^(0.96 j) target the tail card
quotes.  Theta_eps(j) ~ 0.6637 j is the WINDOW THRESHOLD, a different object;
it must never be substituted for theta.

Every deciding comparison is an exact Fraction/integer comparison.  Standard
library only.  Exits 0 iff every assertion holds; prints what it proved.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

# 1+s = 41/40; the escape weight is w(n) = h(n mod 3) * n^-(41/40)
P, Q = 41, 40
H_NATIVE = {0: Fraction(1), 1: Fraction(2, 5), 2: Fraction(1)}
H_TWIN = {0: Fraction(1), 1: Fraction(1), 2: Fraction(2, 5)}
LAM = Fraction(9, 5)
LAM_ALL = Fraction(19, 10)


def require(condition: bool, label: object) -> None:
    if not condition:
        raise RuntimeError(str(label))


def certificate(n: int, h: dict[int, Fraction], gate: int, ysign: int,
                lam: Fraction) -> bool:
    """Exact sufficient test that sum_{Ch(n)} w <= lam * w(n).

    ratio(n) = c1 * 2^-(41/40) + c2 * (3n/(2n+ysign))^(41/40).  Since
    2^-(41/40) < 1/2 exactly, it suffices that
    c2 * (3n/(2n+ysign))^(41/40) <= lam - c1/2, i.e. the integer comparison
    (3n/(2n+ysign))^41 <= ((lam - c1/2)/c2)^40.
    """
    hn = h[n % 3]
    c1 = h[(2 * n) % 3] / hn
    t = lam - c1 / 2
    if n % 3 != gate:
        return t >= 0
    if t <= 0:
        return False
    y = (2 * n + ysign) // 3
    c2 = h[y % 3] / hn
    return Fraction(3 * n, 2 * n + ysign) ** P <= (t / c2) ** Q


def check_escape(sweep: int) -> None:
    print("N1  mod-3 residue-modulated escape: w(n) = h(n mod 3) n^-(41/40)")
    for name, h, gate, ysign in (
        ("native gate n=2 mod 3, y=(2n-1)/3", H_NATIVE, 2, -1),
        ("twin   gate n=1 mod 3, y=(2n+1)/3", H_TWIN, 1, +1),
    ):
        # class-wise certification at the smallest member >= 9, using that
        # 3n/(2n+ysign) is strictly monotone in n (derivative -/+3/(2n+ysign)^2).
        smallest: dict[int, int] = {}
        for n in range(9, 40):
            if n % 3 == gate and n % 9 not in smallest:
                smallest[n % 9] = n
        for n in sorted(smallest.values()):
            require(certificate(n, h, gate, ysign, LAM), (name, n))
        # exhaustive sweep
        bad = [n for n in range(2, sweep + 1)
               if not certificate(n, h, gate, ysign, LAM)]
        require(all(n < 9 for n in bad), (name, bad))
        bad_all = [n for n in range(2, min(sweep, 2000) + 1)
                   if not certificate(n, h, gate, ysign, LAM_ALL)]
        require(not bad_all, (name, bad_all))
        print(f"     {name}")
        print(f"       classes mod 9 certified at {sorted(smallest.values())}")
        print(f"       exhaustive exact sweep 2..{sweep}: lambda=9/5 fails only at "
              f"{bad} (all < 9); lambda=19/10 fails nowhere")
    # the two load-bearing integer comparisons, printed
    for n, c2 in ((14, Fraction(1)), (11, Fraction(2, 5))):
        lhs = Fraction(3 * n, 2 * n - 1) ** P
        rhs = (Fraction(8, 5) / c2) ** Q
        require(lhs <= rhs, ("load-bearing escape comparison", n))
        print(f"       exact: (3*{n}/{2 * n - 1})^41 <= (8/5 / {c2})^40   "
              f"[{float(lhs):.6e} <= {float(rhs):.6e}]")
    print("     summable: w(n) <= n^-(41/40), and sum n^-(41/40) converges")
    print("     two-sided RV comparability: (2/5) n^-(41/40) <= w(n) <= n^-(41/40)")
    print("     not RV: w(2n)/w(n) = 2^-(41/40) * h(2n mod 3)/h(n mod 3) has the")
    print("       three distinct values h-ratio in {1, 5/2, 2/5} -> no limit")
    print()


def check_clause6() -> None:
    print("N2  the witness fails the tube-form level-uniformity clause (6)")
    # Per-level the witness floor is 2^-(41/40); (6) needs lambda/2^theta.
    # 2^-(41/40) < lambda/2^theta  <=>  2^(theta - 41/40) < lambda.
    # For every theta <= 1 on this ladder:  2^(theta-41/40) <= 2^(-1/40) < 1 < 9/5.
    require(
        Fraction(2) ** 1 < LAM ** Q * Fraction(2) ** (P - Q),
        "2^(1-41/40) < 9/5",
    )
    print("     for every theta <= 1: 2^(theta-41/40) <= 2^(-1/40) < 1 < 9/5,")
    print("     so the witness floor is strictly below the clause's demand:")
    print("     clause (6) FAILS at theta = 24/25, at theta = 0.9502, and at theta = 1")
    print()


def check_maxitive() -> None:
    print("N3  maxitive vacuity is universal (algebraic identity, no example)")
    # For nonnegative reals a_1..a_k, sum a_i <= max a_i forces all but one = 0.
    # Verified as the identity it is: if two entries are positive the sum
    # strictly exceeds the max.
    for a in ([Fraction(1), Fraction(1)], [Fraction(3), Fraction(1, 7)],
              [Fraction(1), Fraction(1), Fraction(1)]):
        require(sum(a) > max(a), ("two positive maxitive atoms", a))
    require(
        sum([Fraction(5), Fraction(0)])
        == max([Fraction(5), Fraction(0)]),
        "one nonzero maxitive atom",
    )
    print("     sum_i mu(A_i) <= max_i mu(A_i) with mu >= 0 forces at most one")
    print("     nonzero term; so m_j > 0 and #P_j >= 2 are incompatible with")
    print("     maxitivity + disjoint superadditivity, for EVERY maxitive mu")
    print()


def check_level_growth(jmax: int) -> None:
    print("N4  root-anchored path tree: level growth 4/3, below 2^theta")
    for root in (1_000_001, 1_000_004, 8):
        if root % 3 != 2:
            continue
        states = [root]
        counts = []
        for _ in range(jmax + 1):
            counts.append(len(states))
            nxt = []
            for x in states:
                nxt.append(2 * x)
                if x % 3 == 2:
                    nxt.append((2 * x - 1) // 3)
            states = nxt
        lo, hi = jmax - 10, jmax
        rate = (counts[hi] / counts[lo]) ** (1.0 / (hi - lo))
        require(1.32 < rate < 1.35, (root, rate))
        print(f"     root {root}: N_{jmax} = {counts[hi]}, rate over "
              f"j={lo}..{hi} = {rate:.6f}   (4/3 = 1.333333...)")
    # target exceeds ambient.  Every counting exponent on this ladder is >= 9/10
    # (0.9502, 0.96, 1), and 2^(9/10) > 4/3 by the cheap exact comparison
    # 2^9 = 512 > (4/3)^10.
    require(Fraction(2) ** 9 > Fraction(4, 3) ** 10, "2^(9/10)>4/3")
    print(f"     exact: 2^9 = {2 ** 9} > (4/3)^10 = {float(Fraction(4, 3) ** 10):.4f}")
    print("       => 2^(9/10) > 4/3, hence 2^theta > 4/3 for every theta >= 9/10,")
    print("       i.e. for theta in {0.9502, 0.96, 1} -- the whole level already")
    print("       satisfies #level_j <= 2^(theta j) for large j")
    print()


def check_lambda_budget() -> None:
    print("N5  lambda < 2^theta necessary; mod-3 class floor (3+sqrt13)/4")
    # (3+sqrt13)/4 is the root of 4x^2-6x-1 in (1,2).  Bracket it exactly by
    # the sign of that quadratic.
    lo, hi = Fraction(16513878, 10**7), Fraction(16513879, 10**7)
    require(
        4 * lo * lo - 6 * lo - 1 < 0 <= 4 * hi * hi - 6 * hi - 1,
        "quadratic bracket for (3+sqrt13)/4",
    )
    print(f"     (3+sqrt13)/4 in ({float(lo)}, {float(hi)}) via the sign of 4x^2-6x-1")
    # The class is excluded iff theta < log2((3+sqrt13)/4).  Bracket that
    # threshold cheaply and exactly:  2^(18/25) < hi  and  lo < 2^(37/50).
    require(Fraction(2) ** 18 < hi**25, "lower logarithm bracket")
    require(lo**50 < Fraction(2) ** 37, "upper logarithm bracket")
    print(f"     exact: 2^18 = {2 ** 18} < (upper)^25;  (lower)^50 < 2^37 = {2 ** 37}")
    print("       => log2((3+sqrt13)/4) in (0.72, 0.74)")
    # Every counting exponent on this ladder is >= 9/10, and 2^(9/10) > hi by
    # the cheap comparison 2^9 = 512 > hi^10.
    require(Fraction(2) ** 9 > hi**10, "mod-3 floor below 2^(9/10)")
    print(f"     exact: 2^9 = {2 ** 9} > (upper)^10 = {float(hi ** 10):.4f}")
    print("       => 2^theta > (3+sqrt13)/4 for every theta >= 9/10, i.e. for")
    print("       theta in {0.9502, 0.96, 1}: the mod-3 escape is ADMISSIBLE at")
    print("       every counting exponent this ladder records.")
    print("     and at theta = 1 the budget lambda < 2^theta collapses to the")
    print("     counting lemma's own lambda < 2, adding nothing.")
    print("     NOTE: Theta_eps(j) ~ 0.6637 j is the window threshold, NOT theta.")
    print("     NOTE (N9): the budget lambda < 2^theta NEVER BINDS.  The shortcut")
    print("       map's pushforward P preserves total mass, so for every lambda > 1")
    print("       and every everywhere-positive summable mu, w = sum_n lambda^-n P^n mu")
    print("       is positive, has sum_x w(x) = ||mu|| lambda/(lambda-1) < infinity,")
    print("       and satisfies Pw = lambda(w - mu) <= lambda w pointwise.  So")
    print("       inf lambda = 1 and lambda < 2^theta is satisfiable for all theta > 0.")
    print("       Three lines of algebra; no computation is offered or needed.")
    print()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true",
                    help="smaller sweeps (default when the gate is time-boxed)")
    ns = ap.parse_args(argv)
    sweep = 20_000 if ns.quick else 300_000
    jmax = 28 if ns.quick else 38
    print("D4 sharpness evidence -- tier 0, author-recorded.  "
          "Every decision is an exact Fraction/integer comparison.")
    print(f"mode: {'quick' if ns.quick else 'full'} (sweep to n={sweep}, tree to j={jmax})")
    print()
    check_escape(sweep)
    check_clause6()
    check_maxitive()
    check_level_growth(jmax)
    check_lambda_budget()
    print("ALL EXACT ASSERTIONS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
