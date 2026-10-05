"""L248 leg 1 — qualified slope limits (c = 1) and the all-real weak cone.

Attacks (commissioning hints 1 and 2):
 a. JUMP_X1 fiber: on the fixed class t == 3 mod 4 the read-increment
    vector of the c = 1 window on x0 = 2(2^t - 1) is EXACTLY
    (-1, 1, 4, 2, 2), verified by DIRECT T-iteration cross-checked
    against the closed form y = 2*3^(t-1) - 1 (two routes must agree).
    Failing input: two distinct vectors on the class, or a route
    disagreement.
 b. Global non-constancy: over t in [2, 255] the JUMP_X1 vectors take
    EXACTLY 14 distinct values (the displayed fiber count).  Failing
    input: any other count — a globally constant vector would void the
    fixed-class qualification the card leans on.
 c. Odd-t JUMP_X at c = 1: endpoint 4, vector (1, 0, 0, 0, 0) — the
    opposite slope -alpha.  Failing input: a nonzero non-principal
    read increment.
 d. Reading-B infeasibility at c = 1 AND at c in (0, 1) via the
    (1-c, 1) combinations: alpha(L3-1) <= -delta' and -alpha <= -delta'
    with delta' > 0 has no solution — exact L3 sign arithmetic (own QL3
    type; the enclosure and the E4 bracket re-proved first).
 e. Reading-A constant absorption vs reading-B strictness: a zero-slope
    candidate with positive bounded part survives reading A once
    C >= b + delta but dies under reading B; a positive-slope candidate
    is refuted under reading A by an EXPLICIT exact witness t*.
 f. The all-real weak cone: the (1-c, 1) combinations cancel B1 resp.
    B0 as POLYNOMIAL IDENTITIES IN c (not sampled at rational points),
    leaving alpha(L3-1) <= 0 and -alpha <= 0; with 1 - c > 0 on (0, 1)
    the triple zero alpha = B0 = B1 = 0 follows.  Failing input: any
    nonzero cancellation coefficient at any power of c.
 g. The four c < 1 families re-derived at sample rational c by the
    EXACT-SCHEDULE primitive (integer power comparison; no floor-period
    subsequences): words, closed forms, principal reads (the o(t) claim:
    every non-principal increment is exactly 0 or 1 here), and the
    |q*k - p*t| <= p + q affinity bound.  Failing input: an unexpected
    word, a route disagreement, or a non-principal increment that is
    not O(1).

Exact arithmetic only.  Rerun:  $PLASMA_PY l248_slope_cone.py
"""

import sys

from fractions import Fraction

from l248lib import (Legs, QL3, dvec, hop_direct, k_sched, l3_gt, padd,
                     pmul, pzero)

L = Legs()

# -- a. JUMP_X1 fiber on t == 3 mod 4 at c = 1 ------------------------------
ok = True
for t in range(3, 260, 4):
    x0 = 2 * (2 ** t - 1)
    k = k_sched(x0, 1, 1)
    ok = ok and k == t                       # horizon window = bitlen - 1
    y, word = hop_direct(x0, k)
    ok = ok and word == "0" + "1" * (t - 1)
    ok = ok and y == 2 * 3 ** (t - 1) - 1    # closed form: second route
    ok = ok and dvec(x0, y) == (-1, 1, 4, 2, 2)
L.check("JUMP_X1 fiber t == 3 mod 4, t in [3, 259]: word 0 1^(t-1), "
        "closed form y = 2*3^(t-1) - 1 agrees with direct iteration, "
        "read-increment vector constant (-1, 1, 4, 2, 2)", ok)

# -- b. global non-constancy: exactly 14 distinct vectors over [2, 255] ----
vecs = set()
for t in range(2, 256):
    x0 = 2 * (2 ** t - 1)
    y, _ = hop_direct(x0, k_sched(x0, 1, 1))
    vecs.add(dvec(x0, y))
L.check(f"JUMP_X1 global vectors over t in [2, 255]: {len(vecs)} distinct "
        "(committed count 14; not globally constant), fiber vector "
        "(-1, 1, 4, 2, 2) among them",
        len(vecs) == 14 and (-1, 1, 4, 2, 2) in vecs)

# -- c. odd-t JUMP_X at c = 1 ----------------------------------------------
ok = True
for t in range(3, 260, 2):
    num = 2 ** (t + 1) - 1                   # wt = 1 needs t odd
    ok = ok and num % 3 == 0
    x0 = 2 * (num // 3)
    k = k_sched(x0, 1, 1)
    ok = ok and k == t
    y, word = hop_direct(x0, k)
    ok = ok and word == "01" + "0" * (t - 2)
    ok = ok and y == 4
    ok = ok and dvec(x0, y) == (1, 0, 0, 0, 0)
L.check("odd-t JUMP_X at c = 1, t in [3, 259]: word 01 0^(t-2), endpoint "
        "4, read-increment vector (1, 0, 0, 0, 0) — the -alpha slope row",
        ok)

# -- d. reading-B slope-system infeasibility (own L3 machinery) ------------
L.check("enclosure 84/53 < L3 < 485/306 re-proved (2^84 < 3^53, "
        "3^306 < 2^485); bracket 4/7 < L3 - 1 < 3/5 (3^7 > 2^11, "
        "3^5 < 2^8); L3 - 1 > 0 by own power comparison",
        2 ** 84 < 3 ** 53 and 3 ** 306 < 2 ** 485
        and 3 ** 7 > 2 ** 11 and 3 ** 5 < 2 ** 8
        and l3_gt(1, 1) and QL3(-1, 1).sign() > 0)

ok = True
for delta in (Fraction(1), Fraction(1, 7), Fraction(1, 10 ** 6)):
    # -alpha <= -delta forces alpha >= delta; then alpha*(L3 - 1) >=
    # delta*(L3 - 1) > 0 > -delta, contradicting alpha*(L3-1) <= -delta.
    ok = ok and QL3(-1, 1).scale(delta).sign() > 0 > -delta
for c in (Fraction(1, 2), Fraction(2, 3), Fraction(9, 10)):
    for delta in (Fraction(1), Fraction(1, 10 ** 6)):
        # (1-c, 1)-combined reading-B rows have right side
        # -(2 - c)*delta < 0: same two-row system, same infeasibility.
        dprime = (2 - c) * delta
        ok = ok and dprime > 0 and QL3(-1, 1).scale(dprime).sign() > 0
L.check("reading-B system alpha(L3-1) <= -d' and -alpha <= -d' infeasible "
        "for every d' > 0: at c = 1 (d' = delta) and at sampled "
        "c in (0,1) via (1-c, 1) combinations (d' = (2-c)delta)", ok)

# -- e. reading-A absorbs constants; reading-B keeps a strict -delta -------
# Candidate response models a*t + b (a, b exact QL3 forms), window ~ c*t.
delta, C = Fraction(1, 10), Fraction(100)
# zero slope, positive bounded part b = 3 + 0*L3:
b = QL3(3)
survives_A = (QL3(3).a - C <= -delta)        # b - C <= -delta: all-t bound
dies_B = not (Fraction(0) <= -delta)         # slope limit 0 <= -delta fails
L.check("reading-A absorption vs reading-B strictness: zero-slope "
        "candidate with b = 3 satisfies a*t + b <= -delta + C for all t "
        "at C = 100 (constants absorbed) yet fails reading B "
        "(0 <= -delta false): the strict normalized -delta is what kills",
        survives_A and dies_B)
# positive slope a = -1 + L3 > 0: explicit reading-A witness t*.
a = QL3(-1, 1)
t_star, found = 1, False
for _ in range(120):
    if (a.scale(t_star) + b + QL3(delta - C)).sign() > 0:
        found = True
        break
    t_star *= 2
L.check(f"positive-slope candidate refuted under reading A by explicit "
        f"witness t* = {t_star} with a*t* + b > -delta + C (exact QL3 "
        "sign; constants only delay, never save)", found)

# -- f. the weak cone as polynomial identities in c -------------------------
# Rows LHS <= 0 in (alpha, B0, B1); each coefficient a pair of
# polynomials in c: (rational part, L3 part).
row_anchor = {"alpha": ([Fraction(-1)], [Fraction(1)]),
              "B1": ([Fraction(-1)], [Fraction(0)])}
row_jx1 = {"alpha": ([Fraction(0), Fraction(-1)], [Fraction(0), Fraction(1)]),
           "B1": ([Fraction(1), Fraction(-1)], [Fraction(0)])}
row_desc = {"alpha": ([Fraction(-1)], [Fraction(0)]),
            "B0": ([Fraction(-1)], [Fraction(0)])}
row_jx = {"alpha": ([Fraction(0), Fraction(-1)], [Fraction(0)]),
          "B0": ([Fraction(1), Fraction(-1)], [Fraction(0)])}
one_minus_c = [Fraction(1), Fraction(-1)]


def comb_poly(w1, r1, r2):
    """w1*r1 + 1*r2 with w1 a polynomial in c."""
    out = {}
    for key in set(r1) | set(r2):
        a1, b1 = r1.get(key, ([Fraction(0)], [Fraction(0)]))
        a2, b2 = r2.get(key, ([Fraction(0)], [Fraction(0)]))
        out[key] = (padd(pmul(w1, a1), a2), padd(pmul(w1, b1), b2))
    return out


c1 = comb_poly(one_minus_c, row_anchor, row_jx1)
c2 = comb_poly(one_minus_c, row_desc, row_jx)
ok = (pzero(c1["B1"][0]) and pzero(c1["B1"][1])              # B1 cancels
      and pzero(padd(c1["alpha"][0], [Fraction(1)]))         # rat part -1
      and pzero(padd(c1["alpha"][1], [Fraction(-1)]))        # L3 part +1
      and pzero(c2["B0"][0]) and pzero(c2["B0"][1])          # B0 cancels
      and pzero(padd(c2["alpha"][0], [Fraction(1)]))         # rat part -1
      and pzero(c2["alpha"][1]))                             # L3 part 0
L.check("(1-c)*ANCHOR + JUMP_X1 cancels B1 IDENTICALLY IN c leaving "
        "alpha(L3-1) <= 0; (1-c)*DESC + JUMP_X cancels B0 identically "
        "leaving -alpha <= 0 (polynomial identities over Q, every real "
        "c at once; weights (1-c, 1) positive on (0,1))", ok)
# triple zero: alpha = 0 from the residual pair (L3 - 1 > 0 checked in d);
# then JUMP_X1 gives (1-c)B1 <= 0 so B1 <= 0, weak ANCHOR gives -B1 <= 0;
# DESC/JUMP_X pin B0 = 0 the same way.  Machine content: coefficient of
# B1 in JUMP_X1 is the polynomial 1 - c (positive on (0,1)) and of B1 in
# ANCHOR is -1; likewise for B0.
L.check("triple-zero forcing shape: JUMP_X1's B1 coefficient is exactly "
        "1 - c and ANCHOR's is -1; JUMP_X's B0 coefficient is exactly "
        "1 - c and DESC's is -1 (with alpha = 0 these pin B1 = B0 = 0 "
        "for every c in (0,1))",
        row_jx1["B1"][0] == [Fraction(1), Fraction(-1)]
        and row_anchor["B1"][0] == [Fraction(-1)]
        and row_jx["B0"][0] == [Fraction(1), Fraction(-1)]
        and row_desc["B0"][0] == [Fraction(-1)])

# -- g. the four families at sampled rational c by the exact schedule ------
for (p, q) in ((1, 2), (2, 3)):
    ok = True
    for t in range(20, 220, 7):
        # ANCHOR x0 = 2^t - 1: word 1^k, y = 3^k 2^(t-k) - 1,
        # dvec (0, -k, 0, 0, 0).
        x0 = 2 ** t - 1
        k = k_sched(x0, p, q)
        y, word = hop_direct(x0, k)
        ok = (ok and 1 <= k <= t - 2 and word == "1" * k
              and y == 3 ** k * 2 ** (t - k) - 1
              and dvec(x0, y) == (0, -k, 0, 0, 0)
              and abs(q * k - p * t) <= p + q)
        # JUMP_X1 x0 = 2(2^t - 1): word 0 1^(k-1),
        # y = 3^(k-1) 2^(t-k+1) - 1, dvec (-1, t-k+1, 1, 1, 1).
        x0 = 2 * (2 ** t - 1)
        k = k_sched(x0, p, q)
        y, word = hop_direct(x0, k)
        ok = (ok and 2 <= k <= t - 1 and word == "0" + "1" * (k - 1)
              and y == 3 ** (k - 1) * 2 ** (t - k + 1) - 1
              and dvec(x0, y) == (-1, t - k + 1, 1, 1, 1)
              and abs(q * k - p * t) <= p + q)
        # DESC x0 = 2^t: word 0^k, y = 2^(t-k), dvec (-k, 0, 0, 0, 0).
        x0 = 2 ** t
        k = k_sched(x0, p, q)
        y, word = hop_direct(x0, k)
        ok = (ok and k == (p * t) // q and word == "0" * k
              and y == 2 ** (t - k)
              and dvec(x0, y) == (-k, 0, 0, 0, 0))
        # JUMP_X x0 = 2z, 3z = 2^(t+1) wt - 1 (wt = 1 odd t, 5 even t):
        # word 01 0^(k-2), y = wt * 2^(t-k+2), dvec (t-k+1, 0, 0, 0, 0).
        wt = 1 if t % 2 else 5
        num = 2 ** (t + 1) * wt - 1
        ok = ok and num % 3 == 0
        x0 = 2 * (num // 3)
        k = k_sched(x0, p, q)
        y, word = hop_direct(x0, k)
        ok = (ok and 2 <= k <= t and word == "01" + "0" * (k - 2)
              and y == wt * 2 ** (t - k + 2)
              and dvec(x0, y) == (t - k + 1, 0, 0, 0, 0))
    L.check(f"c = {p}/{q}: all four families re-derived on t in "
            "[20, 219] via the exact power-comparison schedule — words, "
            "closed forms, principal reads (ANCHOR -k on x+1; JUMP_X1 "
            "t-k+1 on x+1; DESC -k on x; JUMP_X t-k+1 on x), every "
            "non-principal increment in {0, 1}, |q*k - p*t| <= p + q "
            "(slope c per family exactly as the card's four rows)", ok)

sys.exit(L.finish())
