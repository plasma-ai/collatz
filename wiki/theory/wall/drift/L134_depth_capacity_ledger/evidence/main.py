#!/usr/bin/env python3
"""Evidence for L134 (span depth-capacity ledger).

What this checks
----------------
Exact integer/Fraction verification of every display and every
certificate in the claim, on real charter orbits:

1. Span transport identity (i): 2^{e_S} n_{t2} = 3^{a_S} P_S n_{t1}
   exactly, on a dense span grid of the C-orbit of 27 (250 steps,
   through cycle entry) -- full mode adds 15099 (200 steps) -- with
   all full prefixes included.
2. Depth cap: 2^{v_2(q n - r)} <= |q n - r| <= q n + |r| on a
   germ x value grid (the two elementary facts (ii) consumes).
3. Ledger (ii): the full display at every span-x-germ instance of
   the span grid against a germ grid (counts printed; thousands of
   instances in full mode).
4. Funding caps (iii) on PRE-PERIODIC spans only (t <= 111 on the
   27-orbit: before the first repeated value n_112 = n_109 = 4; cycle
   entry is index 109): the packing majorization
   P_S <= C(k_S) and the floor cap P_S <= (1 + 1/(3 V_S))^{k_S},
   both exact. NEGATIVE CONTROL: a cycle-containing span of the
   same orbit has repeated odd values AND explicitly violates
   P_S <= C(k_S) -- the distinctness hypothesis is real, not
   test-set decoration. EQUALITY CASE: the ride of 3 (odd values
   3, 5, 1) attains P_S = C(3) = 128/81 exactly -- the cap is
   sharp on a real span, not only slack.
5. Certificates of (iv), exact comparisons: drift pair
   3^8 = 6561 < 8192 = 2^13 and 5^16 > 2^35; off-base pair
   3 * (10/9) < 4 (i.e. 10 < 12, as Fractions) and 6^4 > 2 * 5^4;
   the exact identity 3 * (10/9) / 4 = 5/6; and the BASE-BALANCE
   identity: on the trivial-cycle span of the orbit of 1 (a_S = 1,
   e_S = 2, P_S = 4/3 computed from the orbit), the full ledger
   factor 3^{a_S} P_S / 2^{e_S} equals 1 exactly.
6. 5x+1 mirror identity (iv)(d): 2^{e_S} m_{t2} = 5^{a_S} P5_S
   m_{t1} on the 5x+1 orbit of 7 (100 steps), sampled spans.

The log shape of (iii) rides L63's certificate chain and is
evidenced on the L63 page; nothing here re-checks it.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick: 27-orbit only, stride-4 span grid),
~0.5 s (default = full: adds 15099 and a stride-2 grid).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def v2(n):
    n = abs(n)
    d = 0
    while n % 2 == 0:
        n, d = n // 2, d + 1
    return d


def ride(n0, steps, mult=3):
    """mx+1 ride: orbit values plus cumulative (a_t, e_t, P_t) at
    every cut t, P built from (1 + 1/(mult * n_j)) on odd steps."""
    vals, a, e, P = [n0], [0], [0], [Fraction(1)]
    n = n0
    for _ in range(steps):
        if n % 2 == 0:
            n = n // 2
            a.append(a[-1])
            e.append(e[-1] + 1)
            P.append(P[-1])
        else:
            P.append(P[-1] * (1 + Fraction(1, mult * n)))
            n = mult * n + 1
            a.append(a[-1] + 1)
            e.append(e[-1])  # odd step adds no halving
        vals.append(n)
    return vals, a, e, P


def span_data(rd, t1, t2):
    """(a_S, e_S, P_S, odd values) of the span [t1, t2)."""
    vals, a, e, P = rd
    odds = [vals[j] for j in range(t1, t2) if vals[j] % 2 == 1]
    return a[t2] - a[t1], e[t2] - e[t1], P[t2] / P[t1], odds


def cap_C(k):
    out = Fraction(1)
    for i in range(1, k + 1):
        out *= 1 + Fraction(1, 3 * (2 * i - 1))
    return out


def main():
    args = evidence_parser("Verify L134 (span depth-capacity ledger): the "
                           "span transport identity on dense span grids, the "
                           "depth cap, the ledger at every span-x-germ "
                           "instance, the funding caps on pre-periodic spans "
                           "with a repeated-value negative control, every "
                           "(iv) certificate exactly, and the 5x+1 mirror "
                           "identity.").parse_args()
    checker = Checker()
    stride = 4 if args.quick else 2

    rides = [(27, 250)]
    if not args.quick:
        rides.append((15099, 200))

    for n0, steps in rides:
        rd = ride(n0, steps)
        vals = rd[0]
        cuts = list(range(0, steps + 1, stride))
        spans = [(0, t2) for t2 in range(1, steps + 1)]  # all prefixes
        spans += [(t1, t2) for t1 in cuts for t2 in cuts if t1 < t2]

        # leg 1: the span transport identity on the grid
        checker.check(
            f"(i) span identity exact on {len(spans)} spans of the "
            f"{n0}-ride",
            all(2 ** sd[1] * vals[t2] == 3 ** sd[0] * sd[2] * vals[t1]
                for t1, t2 in spans
                for sd in [span_data(rd, t1, t2)]))

    # legs 2 + 3 on the 27-ride
    rd27 = ride(27, 250)
    vals27 = rd27[0]
    germs = [(1, 1), (1, -1), (3, 1), (5, -3), (7, 5), (17, 1)]
    cuts = list(range(0, 251, stride))
    grid_spans = [(t1, t2) for t1 in cuts for t2 in cuts if t1 < t2]

    checker.check(
        "depth cap 2^{v_2(qn-r)} <= |qn-r| <= qn + |r| on the germ x "
        "value grid",
        all(2 ** v2(q * n - r) <= abs(q * n - r) <= q * n + abs(r)
            for q, r in germs for n in vals27[:100] if q * n != r))

    instances = 0
    ledger_ok = True
    for t1, t2 in grid_spans:
        a_s, e_s, P_s, _odds = span_data(rd27, t1, t2)
        for q, r in germs:
            if q * vals27[t2] == r:
                continue
            d2 = v2(q * vals27[t2] - r)
            ledger_ok = ledger_ok and (
                2 ** (d2 + e_s) <= q * 3 ** a_s * P_s * vals27[t1]
                + 2 ** e_s * abs(r))
            instances += 1
    checker.check(
        f"(ii) ledger holds at all {instances} span-x-germ instances "
        f"on the 27-ride",
        ledger_ok and instances > 1000)

    # leg 4: funding caps on pre-periodic spans; negative control
    pre = [(t1, t2) for t1, t2 in grid_spans if t2 <= 111]
    caps_ok = True
    for t1, t2 in pre:
        a_s, _e_s, P_s, odds = span_data(rd27, t1, t2)
        if a_s == 0:
            continue
        caps_ok = caps_ok and len(set(odds)) == len(odds)
        caps_ok = caps_ok and P_s <= cap_C(a_s)
        v_s = min(odds)
        caps_ok = caps_ok and P_s <= (1 + Fraction(1, 3 * v_s)) ** a_s
    checker.check(
        f"(iii) both funding caps exact on {len(pre)} pre-periodic "
        f"spans (odd values verified distinct)",
        caps_ok)

    a_c, _e_c, P_c, odds_c = span_data(rd27, 100, 250)
    checker.check(
        "(iii) negative control: a cycle-containing span has repeated "
        "odd values and violates P_S <= C(k_S)",
        len(set(odds_c)) < len(odds_c) and P_c > cap_C(a_c))

    rd3 = ride(3, 8)
    a_3, _e_3, P_3, odds_3 = span_data(rd3, 0, 8)
    checker.check(
        "(iii) equality case: the ride of 3 (odd values 3, 5, 1) "
        "attains P_S = C(3) = 128/81 exactly -- the packing cap is "
        "sharp on a real span, not only slack",
        a_3 == 3 and sorted(odds_3) == [1, 3, 5]
        and P_3 == cap_C(3) == Fraction(128, 81))

    # leg 5: the (iv) certificates, exact
    checker.check("(iv)(a) drift certificate 3^8 < 2^13",
                  3 ** 8 == 6561 < 8192 == 2 ** 13)
    checker.check("(iv)(c) off-base pair 3*(10/9) < 4 and 6^4 > 2*5^4",
                  Fraction(3) * Fraction(10, 9) < 4
                  and 6 ** 4 == 1296 > 1250 == 2 * 5 ** 4)
    checker.check("(iv)(c) exact identity 3*(10/9)/4 = 5/6",
                  Fraction(3) * Fraction(10, 9) / 4 == Fraction(5, 6))
    checker.check("(iv)(d) mirror certificate 5^16 > 2^35",
                  5 ** 16 == 152587890625 > 34359738368 == 2 ** 35)

    rd1 = ride(1, 3)
    a_b, e_b, P_b, _ = span_data(rd1, 0, 3)
    checker.check(
        "(iv)(b) base balance: trivial-cycle span factor "
        "3^{a} P / 2^{e} == 1 exactly (a=1, e=2, P=4/3 from the orbit)",
        (a_b, e_b, P_b) == (1, 2, Fraction(4, 3))
        and 3 ** a_b * P_b / 2 ** e_b == 1)

    # leg 6: the 5x+1 mirror identity on the ride of 7
    rd5 = ride(7, 100, mult=5)
    vals5 = rd5[0]
    cuts5 = list(range(0, 101, stride))
    checker.check(
        "(iv)(d) 5x+1 mirror identity 2^{e_S} m_{t2} = 5^{a_S} P5_S "
        "m_{t1} on sampled spans of the 7-ride",
        all(2 ** sd[1] * vals5[t2] == 5 ** sd[0] * sd[2] * vals5[t1]
            for t1 in cuts5 for t2 in cuts5 if t1 < t2
            for sd in [span_data(rd5, t1, t2)]))

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
