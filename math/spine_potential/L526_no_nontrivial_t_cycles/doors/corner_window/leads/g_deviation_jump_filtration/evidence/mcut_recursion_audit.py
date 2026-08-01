"""RESOLVE 121.3 — independent verification of the rung-15 m-cut recursion.

A fresh code path, written from the derivation (not from mcut.py): terms are
(coef, e2, e3) integer triples; the cut reduction is performed symbolically
with every legality condition asserted; positivity is probed at ADVERSARIAL
heights (up to 2^200 - 1) and boundary depths; the log2(3) enclosure is
proved by direct big-integer power comparison (2^p vs 3^q at q = 10^6), not
by a series; and the ceiling arithmetic is done twice — with the SHARP
constant (a + bB) and with the record's slack display constant (a + 2bB) —
to pin defect R1: the slack constant does NOT reproduce the filed table.

Exact integer/Fraction arithmetic on every load-bearing path.  Tier 0.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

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
# Upper bounds on 2^theta * B(C): rung 13(d)'s 2.402626/1.277626/0.152626 and
# rung 14(b)'s 0.45295, padded by 1e-4 >> (2^theta - 1)*B ~ 2.1e-22 (theta =
# 1.2841079e-22, rung 8, re-certified via independent_check.py this session).
BUP = {"beta": Fraction(24027, 10**4), "00": Fraction(12777, 10**4),
       "10": Fraction(1527, 10**4), "fourth": Fraction(4530, 10**4)}


# ---- 0. my own log2(3) enclosure, by integer power comparison --------------
Q6 = 10**6
P_LO, P_HI = 1584962, 1584963          # candidate: p/10^6 < log2 3 < (p+1)/10^6
ok_lo = 2**P_LO < 3**Q6                # p/q < log2 3  iff  2^p < 3^q
ok_hi = 2**P_HI > 3**Q6
L23_LO, L23_HI = Fraction(P_LO, Q6), Fraction(P_HI, Q6)
check(ok_lo and ok_hi, "log2(3) in (1.584962, 1.584963) by DIRECT integer power comparison at q=10^6")

# ---- 1. the m-cut reduction, symbolically, with legality asserted ----------
def mcut_terms(a, b, ell, K_, A_, jumps, m):
    """Terms of 3^(K+j_m) * row, substituted at k<=m, stripped by 2^s.
    Returns list of (coef, e2, e3) with every legality condition asserted."""
    J = len(jumps)
    L = K_ - ell
    jm = jumps[m - 1][0] if m >= 1 else 0
    s = jumps[m][0] if m < J else L
    D = sum(d for _, d in jumps)
    t = [(a, A_, jm)]                                # constant, substituted (K+jm >= K)
    t.append((-b * (1 + D), L, ell + jm))            # the negative term, unreduced
    for k, (j, d) in enumerate(jumps):
        if k < m:
            assert K_ + jm - j >= K_, "substitution legality"
            t.append((b * d, A_ + j, jm - j))
            assert jm - j >= 0
        else:
            t.append((b * d, j, K_ + jm - j))
    for _c, e2, _e3 in t:                            # the strip must be exact
        assert e2 >= s, "2-power strip legality"
    return [(c, e2 - s, e3) for c, e2, e3 in t]


def val(terms):
    return sum(c * 2**e2 * 3**e3 for c, e2, e3 in terms)


def row_residue(a, b, ell, K_, N, jumps):
    r = 2 * pow(3, -1, N) % N
    L = K_ - ell
    D = sum(d for _, d in jumps)
    return (a - b * (1 + D) * pow(r, L, N) + b * sum(d * pow(r, j, N) for j, d in jumps)) % N


rng = random.Random(271828)
mism = nonpos = inst = 0
for (A_, K_) in [(18, 11), (43, 27), (84, 53)]:
    N = 2**A_ - 3**K_
    if N < 0:
        N = -N
    for name, (a, b, ell) in CROWNS.items():
        L = K_ - ell
        for _ in range(40):
            J = min(rng.randint(1, 7), L - 1)
            js = sorted(rng.sample(range(1, L), J))
            jumps = [(j, rng.choice([1, 2, 7, 63, 2**60 - 1, 2**200 - 1])) for j in js]
            base0 = row_residue(a, b, ell, K_, N, jumps) == 0
            for m in range(J + 1):
                R = val(mcut_terms(a, b, ell, K_, A_, jumps, m))
                inst += 1
                mism += (R % N == 0) != base0
                nonpos += R <= 0
check(mism == 0, "R_m == 0 (mod N) iff the ladder row closes, on a FRESH implementation",
      f"instances={inst} (heights up to 2^200-1) mismatches={mism}")
check(nonpos == 0, "R_m > 0 at every cut, including heights 2^200-1 and boundary depths",
      f"nonpositive={nonpos}")

# boundary-depth adversarial probes: j_1 = 1, j_J = L-1, all heights huge
edge_bad = 0
for (A_, K_) in [(43, 27), (84, 53)]:
    N = abs(2**A_ - 3**K_)
    for name, (a, b, ell) in CROWNS.items():
        L = K_ - ell
        jumps = [(1, 2**200 - 1), (L - 1, 2**200 - 1)]
        for m in range(3):
            R = val(mcut_terms(a, b, ell, K_, A_, jumps, m))
            edge_bad += (R <= 0) or ((R % N == 0) != (row_residue(a, b, ell, K_, N, jumps) == 0))
check(edge_bad == 0, "boundary probes (j_1=1, j_J=L-1, both heights 2^200-1) positive and exact", f"bad={edge_bad}")

# ---- 2. the ends against MY OWN hand-derived H and Q -----------------------
A_, K_ = 43, 27
al = A_ - K_
ends_bad = 0
for name, (a, b, ell) in CROWNS.items():
    L = K_ - ell
    v2b = (b & -b).bit_length() - 1
    ap, bp = {"beta": (1, 1), "00": (5, 6), "10": (1, 1), "fourth": (13, 18)}[name]
    sQ = {"beta": 6, "00": 12, "10": 36, "fourth": 24}[name]
    for j in range(1, L):
        for d in (1, 3, 100):
            n = L - j
            # my hand-derived head: strip 2^(L+v2(b)) from 3^(K+j) x row
            H = a * 2 ** (al + ell - v2b) * 3**j - (1 + d) * 3 ** (j + ell) + d * 2 ** (al + j + ell)
            Q = 2**n * (ap * 2**al - bp) + bp * d * (3**n - 2**n)
            R0 = val(mcut_terms(a, b, ell, K_, A_, [(j, d)], 0))
            RJ = val(mcut_terms(a, b, ell, K_, A_, [(j, d)], 1))
            ends_bad += (RJ != b * H) or (R0 != sQ * Q)
check(ends_bad == 0, "R_J = b*H and R_0 = (6/12/36/24)*Q against MY hand-derived H, Q",
      f"alpha' = alpha + ell - v2(b) confirmed on all four crowns; bad={ends_bad}")

# ---- 3. ceilings: the sharp constant reproduces the table; the slack one
#         does NOT (defect R1) ------------------------------------------------
def ceiling(c: Fraction) -> int:
    e = 0
    while 2**e <= c:
        e += 1
    return 73 + e                       # max s with 2^(s-74) < c


sharp = {n: ceiling(Fraction(a) + b * BUP[n]) for n, (a, b, ell) in CROWNS.items()}
slack = {n: ceiling(Fraction(a) + 2 * b * BUP[n]) for n, (a, b, ell) in CROWNS.items()}
check(sharp == {"beta": 76, "00": 78, "10": 77, "fourth": 79},
      "FIRST-JUMP CEILINGS from the SHARP constant (a + bB) match the filed table", f"{sharp}")
check(slack == {"beta": 77, "00": 79, "10": 77, "fourth": 79}
      and slack["beta"] != sharp["beta"] and slack["00"] != sharp["00"],
      "DEFECT R1 pinned: the drafted display constant (a + 2bB) gives 77/79/77/79 — "
      "contradicting the filed table on {beta} and {0,beta}(0,0)",
      f"{slack}")

# ---- 4. last-jump floor and the J >= 90 iteration with the SHARP constant --
floors = {}
for name, (a, b, ell) in CROWNS.items():
    e = sharp[name] - 73 + ell          # 2^(e) > (a+bB)*2^ell
    # 3^(j_J) (a+bB) 2^ell > 2^(K-74)  =>  j_J > (K-74-e)/log2(3)
    floors[name] = int(Fraction(K - 74 - e) / L23_HI)
check(all(f > Fraction(63, 100) * K for f in floors.values()),
      "LAST-JUMP FLOOR > 0.63 K on every crown (my enclosure)",
      f"fourth: j_J > {floors['fourth']}")

jneed = {}
for name in CROWNS:
    j, m = 0, 0
    e = sharp[name] - 73
    while j <= floors[name]:
        j = 74 + e + (L23_HI * j).__ceil__()   # a valid upper bound on the next jump
        m += 1
    jneed[name] = m
check(all(v >= 90 for v in jneed.values()),
      "JUMP-COUNT FLOOR J >= 90 survives the CORRECTED (sharp) constant", f"{jneed}")

# ---- 5. control: the ceiling must respond to its input ---------------------
fat = ceiling(Fraction(3) + 2 * BUP["beta"] * 10**9)
check(fat > sharp["beta"] + 20, "control: inflating B by 1e9 moves the ceiling far up (the bound is live)",
      f"{fat} vs {sharp['beta']}")

# ---- 6. the sliver composition, with the baseline case NAMED ---------------
# stratum (rung 13(e)) = {baseline word} U {ladders with j_1 >= 238 (>=123 boundary)}
# (a) baseline: V1 kill needs 0 < 2^alpha - 1 < 2^(A-74) <= Delta: exponent arithmetic
check(0 < ALPHA < A - 74, "sliver baseline case: V1's sandwich 0 < 2^alpha - 1 < 2^(A-74) (exponents)",
      f"alpha = {ALPHA} < A - 74 = {A - 74}; kill also carried at tier 1 by L371(iii)/(iv)")
# (b) ladder case: floors exceed the {beta} ceiling (sliver closures are {beta}-crown)
check(123 > sharp["beta"] and 238 > sharp["beta"],
      "sliver ladder case: 13(e) floors 238/123 both exceed the rung-15 {beta} ceiling",
      f"ceiling = {sharp['beta']}")

# ---- 7. twin orientation control -------------------------------------------
check(2**11 - 3**7 < 0, "orientation premise FAILS at the inhabited twin (7,11): Delta = -139 < 0",
      "the machinery abstains exactly where genuine closures live")
tw = row_residue(3, 2, 1, 7, abs(2**11 - 3**7), [(3, 1)])
check(tw == 0, "the genuine {beta}-crown one-jump twin closure (j,delta)=(3,1) satisfies its row at (7,11)",
      f"residue={tw}")

print()
print(f"checks={CHECKS} failures={len(FAILS)}")
if FAILS:
    print("FAILED:", FAILS)
print(f"RESULT: sharp ceilings {sharp}; slack-display ceilings {slack}; J >= {jneed}")
print("status=" + ("pass" if not FAILS else "FAIL"))
sys.exit(1 if FAILS else 0)
