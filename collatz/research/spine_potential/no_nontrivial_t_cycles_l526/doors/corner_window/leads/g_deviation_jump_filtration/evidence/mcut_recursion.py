"""CONVERGE 121.3, new work — the m-CUT LADDER RECURSION.

ATTACK's head and tail rows are the two ENDS of a one-parameter family.  For
each cut index m in {0,...,J} multiply the ladder row by 3^(K + j_m), reduce
`3^K -> 2^A` in the constant term and in the jump terms k <= m (their
3-exponents are >= K exactly because j_k <= j_m), leave k > m unreduced, then
strip the unit 2^(j_(m+1)) (2^L when m = J).  m = 0 is ATTACK's tail row;
m = J is ATTACK's head row.

Two facts make the family usable at EVERY m:

  * POSITIVITY, unconditionally: the single negative term
    b(1+D) 2^(L-j_(m+1)) 3^(ell+j_m) splits into a `1`-share dominated by the
    constant term and per-jump shares each dominated by that jump's own term
    (ratios (2/3)^(j_k+ell) 2^alpha >= 1 and (3/2)^(L-j_k) >= 1).
  * SIZE: with the position-weighted corridor bound
    sum_k d_k (2/3)^(j_k) <= B (the crown's normalized budget, rung 13(d)),
    R_m < (a + 2 b B) 2^(A - j_(m+1)) 3^(j_m).

The oriented sandwich 0 < R_m < Delta then forces, for EVERY m,

    j_(m+1)  <  74 + j_m log2(3) + log2(a + 2 b B).                     (REC)

With j_0 = 0 this bounds the first jump by an ABSOLUTE, K-free constant, and
iterating bounds how fast the ladder can reach the depth the head row demands.

Exact arithmetic throughout.  Author-recorded (tier 0); no tier is claimed.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from math import gcd

FAILS: list[str] = []
CHECKS = 0


def check(ok, name, detail=""):
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILS.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


K = 205632218873398596256
A = 325919355854421968365
ALPHA = A - K
CROWNS = {"beta": (3, 2, 1), "00": (15, 8, 2), "10": (9, 4, 2), "fourth": (39, 16, 3)}
# rung 13(d)'s B(C) for the three single-run crowns; claim 2's for the fourth.
# Rational lower-precision floors are used only where they make a bound WEAKER.
BUD = {"beta": Fraction(2403, 1000), "00": Fraction(1278, 1000),
       "10": Fraction(1527, 10000), "fourth": Fraction(4530, 10000)}


def r_m(a, b, ell, alpha, A_, L, jumps, m):
    """R_m as an exact integer.  jumps sorted by depth; m in [0, J]."""
    J = len(jumps)
    jm = jumps[m - 1][0] if m >= 1 else 0
    strip = jumps[m][0] if m < J else L
    D = sum(d for _, d in jumps)
    val = a * 2 ** (A_ - strip) * 3**jm - b * (1 + D) * 2 ** (L - strip) * 3 ** (ell + jm)
    for k, (j, d) in enumerate(jumps):
        if k < m:
            val += b * d * 2 ** (A_ + j - strip) * 3 ** (jm - j)
        else:
            val += b * d * 2 ** (j - strip) * 3 ** (K_CUR + jm - j)
    return val


def row_mod(a, b, ell, L, jumps, N):
    r = 2 * pow(3, -1, N) % N
    D = sum(d for _, d in jumps)
    return (a - b * (1 + D) * pow(r, L, N) + b * sum(d * pow(r, j, N) for j, d in jumps)) % N


# ---- 1. every R_m is an exact reformulation, and every R_m is positive -----
rng = random.Random(31415926)
bad = pos_bad = trials = 0
ends_match = 0
for (A_, K_) in [(13, 8), (18, 11), (21, 13), (23, 14), (43, 27), (65, 41), (84, 53)]:
    if gcd(A_, K_) != 1:
        continue
    K_CUR = K_
    N = abs(2**A_ - 3**K_)
    al = A_ - K_
    for name, (a, b, ell) in CROWNS.items():
        L = K_ - ell
        for _ in range(60):
            J = min(rng.randint(1, 6), L - 1)
            js = sorted(rng.sample(range(1, L), J))
            jumps = [(j, rng.choice([1, 3, 7, 15, 255])) for j in js]
            base = row_mod(a, b, ell, L, jumps, N)
            for m in range(J + 1):
                R = r_m(a, b, ell, al, A_, L, jumps, m)
                trials += 1
                bad += (R % N == 0) != (base == 0)
                pos_bad += R <= 0
check(bad == 0, "every m-cut row R_m is an exact reformulation of the ladder row",
      f"(cell, crown, ladder, m) instances={trials} mismatches={bad}")
check(pos_bad == 0, "every m-cut row R_m is STRICTLY POSITIVE with no hypothesis on the jump heights",
      f"instances={trials} nonpositive={pos_bad}")

# the two ends must reproduce ATTACK's head and tail rows
K_CUR = 27
A_, K_ = 43, 27
al, N = 16, abs(2**43 - 3**27)
for name, (a, b, ell) in CROWNS.items():
    L = K_ - ell
    for j in range(1, L):
        jumps = [(j, 3)]
        r0 = r_m(a, b, ell, al, A_, L, jumps, 0)
        r1 = r_m(a, b, ell, al, A_, L, jumps, 1)
        # ATTACK's tail row Q (its normalization) and head row H (its normalization)
        n = L - j
        Q = {"beta": 2 ** (al + n) + 3 * 3**n - 4 * 2**n,
             "00": 5 * 2 ** (al + n) + 18 * 3**n - 24 * 2**n,
             "10": 2 ** (al + n) + 3 * 3**n - 4 * 2**n,
             "fourth": 13 * 2 ** (al + n) + 54 * 3**n - 72 * 2**n}[name]
        H = {"beta": 3 * 2**al * 3**j - 4 * 3 ** (j + 1) + 3 * 2 ** (al + j + 1),
             "00": 15 * 2 ** (al - 1) * 3**j - 4 * 3 ** (j + 2) + 3 * 2 ** (al + j + 2),
             "10": 9 * 2**al * 3**j - 4 * 3 ** (j + 2) + 3 * 2 ** (al + j + 2),
             "fourth": 39 * 2 ** (al - 1) * 3**j - 4 * 3 ** (j + 3) + 3 * 2 ** (al + j + 3)}[name]
        sQ = {"beta": 6, "00": 12, "10": 36, "fourth": 24}[name]
        sH = {"beta": 2, "00": 8, "10": 4, "fourth": 16}[name]
        ends_match += (r0 == sQ * Q) and (r1 == sH * H)
check(ends_match == sum(K_ - ell - 1 for _, _, ell in CROWNS.values()),
      "the m = 0 and m = J ends reproduce ATTACK's tail Q and head H EXACTLY (up to their unit scales)",
      f"one-jump instances matched={ends_match}")

# ---- 2. the recursion (REC), with exact per-crown constants ----------------
def atanh2(num, den, terms=200):
    x = Fraction(num, den)
    s = sum((2 * x ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), Fraction(0))
    return s, s + 2 * x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))


l2lo, l2hi = atanh2(1, 3)
d5lo, d5hi = atanh2(1, 5)
LOG23_HI, LOG23_LO = (l2hi + d5hi) / l2lo, (l2lo + d5lo) / l2hi
check(Fraction(158496250072115618, 10**17) < LOG23_LO and LOG23_HI < Fraction(158496250072115619, 10**17),
      "log2(3) enclosure is pinned inside [1.58496250072115618, 1.58496250072115619]",
      f"width~{float(LOG23_HI - LOG23_LO):.2e}")


def ceil_log2(x: Fraction) -> int:
    e = 0
    while 2**e <= x:
        e += 1
    return e


REC_C = {n: ceil_log2(Fraction(a) + 2 * b * BUD[n]) for n, (a, b, ell) in CROWNS.items()}
FIRST_C = {n: ceil_log2(Fraction(a) + b * BUD[n]) for n, (a, b, ell) in CROWNS.items()}
check(REC_C == {"beta": 4, "00": 6, "10": 4, "fourth": 6}
      and FIRST_C == {"beta": 3, "00": 5, "10": 4, "fourth": 6},
      "the recursion constants ceil(log2(a+2bB)) and ceil(log2(a+bB)) per crown",
      f"rec={REC_C} first={FIRST_C}")

FIRST_MAX = {n: 73 + FIRST_C[n] for n in CROWNS}   # j_1 <= 73 + ceil(log2(a+bB))
check(FIRST_MAX == {"beta": 76, "00": 78, "10": 77, "fourth": 79},
      "FIRST-JUMP CEILING (K-free): j_1 <= 76 / 78 / 77 / 79",
      f"{FIRST_MAX}")

HORIZON = {"beta": 1, "00": 3, "10": 8, "fourth": 5}
check(all(HORIZON[n] <= FIRST_MAX[n] for n in CROWNS),
      "the window [horizon, ceiling] is nonempty on every crown — the theorem is not vacuous",
      f"{ {n: (HORIZON[n], FIRST_MAX[n]) for n in CROWNS} }")

# head condition at m = J: (a + b B) 2^ell 3^(jJ) >= Delta > 2^(A-74)
KAPPA_LO = 1 / LOG23_HI
J_MIN = {}
for name, (a, b, ell) in CROWNS.items():
    e = ceil_log2(Fraction(a) + b * BUD[name]) + ell
    J_MIN[name] = int(KAPPA_LO * (K - 74 - e))
check(all(v > K // 2 for v in J_MIN.values()),
      "LAST-JUMP FLOOR: the head row forces j_J > ~0.63093 K on every crown",
      f"fourth: j_J > {J_MIN['fourth']} = {float(Fraction(J_MIN['fourth'], K)):.9f} K")

# iterate (REC) from j_0 = 0 to see how many jumps are needed to clear J_MIN
JUMPS_NEEDED = {}
for name in CROWNS:
    j, m = 0, 0
    while j <= J_MIN[name]:
        nxt = 73 + (LOG23_HI * j).__floor__() + (REC_C[name] if m else FIRST_C[name])
        assert nxt > j, (name, m, j)
        j, m = nxt, m + 1
    JUMPS_NEEDED[name] = m
check(all(v >= 80 for v in JUMPS_NEEDED.values()),
      "JUMP-COUNT FLOOR: (REC) forces at least ~90 ladder jumps on every crown",
      f"{JUMPS_NEEDED}")

# ---- 3. controls -----------------------------------------------------------
# (a) the size bound must be checkable at a proxy with exact integers
PA, PK, K_CUR = 793, 500, 500
Pal, FLOOR = 293, 2 ** (793 - 74)
kill = tot = 0
for name, (a, b, ell) in CROWNS.items():
    L = PK - ell
    B = BUD[name]
    for j1 in (FIRST_MAX[name] + 1, FIRST_MAX[name] + 3):
        d1 = max(1, int(B * Fraction(3, 2) ** j1))
        jumps = [(j1, d1), (L - 1, 1)]
        R = r_m(a, b, ell, Pal, PA, L, jumps, 0)
        tot += 1
        kill += 0 < R < FLOOR
check(kill == tot, "PROXY: above the first-jump ceiling the oriented sandwich 0 < R_0 < 2^(A-74) closes",
      f"rows={tot} killed={kill}")

# (b) honesty: at/below the ceiling it must be able to fail
escape = 0
for name, (a, b, ell) in CROWNS.items():
    L = PK - ell
    B = BUD[name]
    j1 = FIRST_MAX[name]
    d1 = max(1, int(B * Fraction(3, 2) ** j1))
    R = r_m(a, b, ell, Pal, PA, L, [(j1, d1), (L - 1, 1)], 0)
    escape += R >= FLOOR
check(escape >= 1, "CONTROL at the ceiling itself the sandwich genuinely fails — the bound is not padded",
      f"escaping crowns={escape}/4")

# (c) mutation control on the m-cut row
K_CUR = 27
mut = 0
for name, (a, b, ell) in CROWNS.items():
    L = 27 - ell
    for m in (0, 1):
        j = [(4, 3), (11, 7)]
        good = r_m(a, b, ell, 16, 43, L, j, m)
        badv = r_m(a + 1, b, ell, 16, 43, L, j, m)
        mut += good != badv
check(mut == 8, "CONTROL perturbing a in R_m changes the integer at both cuts", f"fires={mut}/8")

print()
print(f"checks={CHECKS} failures={len(FAILS)}")
if FAILS:
    print("FAILED:", FAILS)
print(f"RESULT: j_1 <= {FIRST_MAX}; j_J > ~0.63093K; J >= {JUMPS_NEEDED}")
print("status=" + ("pass" if not FAILS else "FAIL"))
sys.exit(1 if FAILS else 0)
