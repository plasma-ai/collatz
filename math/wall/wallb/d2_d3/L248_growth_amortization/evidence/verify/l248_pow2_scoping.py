"""L248 leg 2 — THE STRUCTURALLY DISJOINT LEG: scoped reading A, the
scoping lemma, and the fence-free c < 1 power-of-2 kill, all by routes
the author's evidence never takes.

Author's route: closed-form exponent recursion (pow2_hop_exp), a
BACKWARD minimal-start recursion for the committed chains, rational c
only, plus separate streamed spot identities.  This leg instead:

 a. DIRECT big-integer T-iteration of hop_c on materialized powers of 2
    (every intermediate checked even; parity word recorded), for four
    rational c including two the author never runs (3/5, 7/11).
 b. INDEPENDENT FORWARD construction of the committed chains from the
    card's DISPLAYED formula s_1 >= H/(1-c)^r with H = 61: the committed
    start exponents are asserted to EQUAL 61*2^r resp. 61*3^r exactly
    (so the displayed sufficient condition alone reproduces the
    committed fixtures — no backward recursion executed), then the chain
    is run forward and every validity exponent checked >= 61.
 c. The displayed sufficiency at FRESH (n0, r, c) samples: s_1 =
    ceil(H*q^r/(q-p)^r) keeps every exponent >= H (the card's "for
    every (n0, r)" sentence exercised beyond the committed instances).
 d. Exponent-recurrence termination for c in (0, 1) at rational
    samples AND at two exact quadratic irrationals (1/sqrt(2) and
    (sqrt(5)-1)/2, floors via integer isqrt — exact), reaching a
    positive e with floor(c*e) = 0 where hop_c fixes 2^e: the unscoped
    reading-A failure then follows by explicit arithmetic.
 e. Scoping exhibit at c = 1: hop(2^200) = 1 by direct iteration; the
    endpoint 1 sits below every n0, has k(1) = 0 (hop fixes it), and
    puts the x - 1 read at nu2(0) — outside the read domain.
 f. Reads on powers of two: reads5(2^s) = (s, 0, 0, 0, 0) — so the
    R-difference between two power-of-2 ends is B0*(s - s') + the gamma
    difference: the forced B0 = 0 is LOAD-BEARING (nu2(x) grows), B1's
    read is 0 anyway, and the three unnamed betas vanish; with both
    exponents >= m the gamma classes coincide (difference EXACTLY 0 for
    every table, m <= 4 and beyond), giving r*delta <= C with r
    unbounded and no delta > 0 at C = 0.
 g. Observation (recorded, not a defect): on power-of-2 trajectories
    every step is even, so shortcut T and charter C agree — the c < 1
    kill is map-convention-robust; the map named by the card is T.

Exact arithmetic only.  Rerun:  $PLASMA_PY l248_pow2_scoping.py
"""

import sys

from fractions import Fraction
from math import isqrt

from l247lib import C as charter_C
from l248lib import Legs, hop_direct, k_sched, reads5

L = Legs()
N0 = 1 << 60

# committed start exponents, copied from the pinned evidence bytes
# (anchored there by leg 4's grep of the author's live output)
POW2_STARTS = {
    ((1, 2), 20): 63963136,
    ((1, 2), 40): 67070209294336,
    ((2, 3), 20): 212693848461,
    ((2, 3), 40): 741617593002472656861,
}

# -- a. direct-iteration hop identity on materialized powers of 2 ----------
ok = True
for (p, q) in ((1, 2), (2, 3), (3, 5), (7, 11)):
    for s in (61, 100, 500, 1001, 2001):
        k = k_sched(1 << s, p, q)
        ok = ok and k == (p * s) // q            # exact schedule on 2^s
        y, word = hop_direct(1 << s, k)
        ok = ok and word == "0" * k              # every step even
        ok = ok and y == 1 << (s - k)
L.check("hop_c(2^s) = 2^(s - floor(cs)) by DIRECT T-iteration on "
        "materialized members, c in {1/2, 2/3, 3/5, 7/11}, s in "
        "{61, 100, 500, 1001, 2001}; schedule matches the exact "
        "power-comparison primitive; parity word all-even", ok)

# -- g. T = C on these trajectories (recorded observation) ------------------
y = 1 << 500
ok = True
for _ in range((1 * 500) // 2):
    ok = ok and y % 2 == 0 and charter_C(y) == y // 2
    y //= 2
L.check("observation: every step of the c = 1/2 window on 2^500 is even, "
        "so charter C and shortcut T coincide on the power-of-2 chains "
        "(map-convention-robust kill; the card's named map is T)", ok)

# -- b. committed starts == the displayed formula; forward re-run ----------
ok = True
for (cc, r), s1_committed in POW2_STARTS.items():
    p, q = cc
    ok = ok and s1_committed == 61 * (q // (q - p)) ** r  # 61*2^r / 61*3^r
    exps = [s1_committed]
    for _ in range(r):
        exps.append(exps[-1] - (p * exps[-1]) // q)
    ok = (ok and len(exps) == r + 1 and exps[-1] == 61
          and min(exps) == 61 and all(e >= 61 for e in exps)
          and all(b < a for a, b in zip(exps, exps[1:])))
    # geometric envelope (1-c)s <= next <= (1-c)s + 1, exact rationals
    for a, b in zip(exps, exps[1:]):
        lo = Fraction(q - p, q) * a
        ok = ok and lo <= b <= lo + 1
L.check("committed power-of-2 starts EQUAL the displayed formula "
        "H/(1-c)^r at H = 61 exactly (61*2^20, 61*2^40, 61*3^20, "
        "61*3^40); forward runs end at exponent 61 in exactly r hops, "
        "every validity exponent >= 61 (members >= 2^61 > 2^60 = n0 and "
        ">= 2^m), each hop inside [(1-c)s, (1-c)s + 1]", ok)

# author's E3b code comment says "smallest s' with s' - floor(c s') >= s1";
# the produced value is NOT minimal (a documentation finding, nothing on
# the card rides on minimality — the card displays an inequality).
ok = (122 - (1 * 122) // 2 >= 61 and 121 - (1 * 121) // 2 >= 61
      and 3 * 61 - (2 * (3 * 61)) // 3 >= 61
      and (3 * 61 - 1) - (2 * (3 * 61 - 1)) // 3 >= 61)
L.check("finding (minor, author lane): the E3b backward step is labeled "
        "'smallest s'' but 121 (c = 1/2) and 182 (c = 2/3) also satisfy "
        "s' - floor(c s') >= 61 below the produced 122/183 — the "
        "committed chains remain valid; the card's displayed condition "
        "is an inequality, not a minimality claim", ok)

# -- c. displayed sufficiency at fresh (n0, r, c) samples -------------------
ok = True
for (p, q) in ((1, 4), (3, 4), (5, 7)):
    for (n0, m) in ((2, 0), (10 ** 9, 4), (1 << 60, 4)):
        for r in (7, 25):
            H = max(m, (n0 - 1).bit_length(), 1)   # ceil(log2 n0) for n0>1
            need = Fraction(H * q ** r, (q - p) ** r)
            s1 = need.numerator // need.denominator + 1
            exps = [s1]
            for _ in range(r):
                exps.append(exps[-1] - (p * exps[-1]) // q)
            # the card claims exponents >= H, NOT strict decrease: at
            # small H the chain may stall on a fixed exponent e with
            # floor(ce) = 0 — still >= H, and a fixed validity point
            # refutes the candidate even more directly (drop 0 <= -delta)
            ok = (ok and all(e >= H for e in exps)
                  and (1 << H) >= n0        # so every member 2^e >= n0
                  and all(b <= a for a, b in zip(exps, exps[1:])))
L.check("displayed sufficiency beyond the committed instances: "
        "s_1 >= H/(1-c)^r keeps all r validity points and the endpoint "
        "at exponents >= H = max(m, ceil(log2 n0), 1), for c in "
        "{1/4, 3/4, 5/7}, n0 in {2, 10^9, 2^60}, r in {7, 25} "
        "(non-increasing; strict decrease is not the card's claim — a "
        "stall at floor(ce) = 0 stays >= H and kills by itself)", ok)

# -- d. exponent-recurrence termination, rational + quadratic irrational ---
def run_down(s, floor_c):
    steps = 0
    while floor_c(s) >= 1:
        s = s - floor_c(s)
        steps += 1
        assert s >= 1 and steps < 10 ** 6
    return s


ok = True
for (p, q) in ((1, 10), (9, 10), (999, 1000), (1, 2)):
    for s0 in (10 ** 3, 10 ** 6, 10 ** 12):
        e = run_down(s0, lambda s: (p * s) // q)
        ok = ok and e >= 1 and (p * e) // q == 0
        ok = ok and k_sched(1 << e, p, q) == 0      # hop_c fixes 2^e
# c = 1/sqrt(2): floor(c*s) = isqrt(s^2 // 2)  (floor(sqrt(floor(x))) =
# floor(sqrt(x)); floor(x/n) = floor(floor(x)/n) — exact identities).
fl_inv_sqrt2 = lambda s: isqrt(s * s // 2)
# c = (sqrt(5)-1)/2: floor(c*s) = (isqrt(5*s*s) - s) // 2.
fl_golden = lambda s: (isqrt(5 * s * s) - s) // 2
for fl in (fl_inv_sqrt2, fl_golden):
    for s0 in (10 ** 3, 10 ** 6, 10 ** 12):
        e = run_down(s0, fl)
        ok = ok and e >= 1 and fl(e) == 0
L.check("exponent recurrence s -> s - floor(cs) reaches a positive e "
        "with floor(ce) = 0 from s0 up to 10^12: rational c in "
        "{1/10, 9/10, 999/1000, 1/2} AND exact quadratic irrationals "
        "1/sqrt(2), (sqrt(5)-1)/2 (isqrt floors — the recurrence needs "
        "no rationality)", ok)

# unscoped reading-A failure: once hop fixes 2^e, R(hop_1^r x) - R(x) is a
# CONSTANT D0 in r, while -r*delta + C -> -infinity: explicit crossover.
delta, Cc, D0 = Fraction(1, 10), Fraction(1000), Fraction(-7)
r_star = (Cc - D0) / delta
r_wit = r_star.numerator // r_star.denominator + 1
L.check("unscoped reading A fails explicitly: with hop fixed past the "
        f"sink, constant drop D0 = {D0} violates D0 <= -r*delta + C at "
        f"the exact witness r = {r_wit} (delta = 1/10, C = 1000)",
        D0 > -r_wit * delta + Cc)

# -- e. the c = 1 scoping exhibit -------------------------------------------
y, word = hop_direct(1 << 200, k_sched(1 << 200, 1, 1))
domain_edge = False
try:
    reads5(1)
except AssertionError:
    domain_edge = True
L.check("scoping exhibit: hop_1(2^200) = 1 by direct iteration (word "
        "all-even), 1 < every n0, k(1) = 0 so hop_1 fixes 1, and the "
        "x - 1 read at 1 is nu2(0) — outside the read domain "
        "(reads5(1) rejects)",
        y == 1 and word == "0" * 200 and k_sched(1, 1, 1) == 0
        and domain_edge)

# -- f. reads on powers of two; the gamma difference is exactly 0 ----------
ok = all(reads5(1 << s) == (s, 0, 0, 0, 0) for s in range(1, 301))
L.check("reads5(2^s) = (s, 0, 0, 0, 0) for s in [1, 300]: nu2(x) grows "
        "(forced B0 = 0 is LOAD-BEARING), B1's read is 0 anyway, the "
        "three unnamed beta reads vanish on both ends", ok)
ok = True
for m in (0, 2, 4, 8):
    mod = 1 << m
    for (sa, sb) in ((61, 63963136), (61, 741617593002472656861)):
        ok = ok and (1 << sa) % mod == 0 and pow(2, sb, mod) == 0
L.check("both ends == 0 mod 2^m once exponents >= m (m in {0, 2, 4, 8}): "
        "same gamma class, difference EXACTLY 0 for EVERY table — "
        "r*delta <= C with r unbounded; at C = 0 no delta > 0 exists; "
        "general m keeps r*delta <= osc(gamma) + C a fortiori", ok)

sys.exit(L.finish())
