#!/usr/bin/env python3
"""Independent reviewer checks for L330 (third refutation review).

Standalone: plain Python 3, no repository imports, exact integer and
Fraction arithmetic in every verdict path. Deterministic. Exit 0 iff
every leg passes. Each leg names the input that would make it fail.

Legs
----
A. Run-mass bracket (a) over every seed 1..N_SEEDS (orbits stopped at
   their first 1), with runs taken over every block j >= 0, and the
   witness that the bracket's right side fails if B_0, B_1 are left
   out of the runs (the j >= 2 reading of L329's setting).
B. Up-entry lemma (b) by BACKWARD enumeration: for every odd x_1 in
   B_j, j <= J_BACK, every odd Syracuse predecessor
   x_0 = (2^v x_1 - 1)/3 below 2^j has v = 1, lies in the source band
   and x_1 lies in the landing band; the set of landings from below
   equals {n == 5 (mod 6) : 2^j <= n <= 3 2^(j-1)}.
C. Supply cap (b) by closed-form residue counts for j = 0..J_CAP:
   coprime-3 odd count of the landing band <= (2^j+1)/6 + 2, the
   total with the +1 exceptional <= 2^(j-1)/3 + 4, the block capacity
   within 2/3 of 2^j/3, and the "half" comparisons.
D. Crossing calculus (c) over every seed 1..N_SEEDS at EVERY threshold
   the orbit can cross (j = 0..max bit length): up - down =
   [start below] - [end below], never-skip, upward crossings are
   exactly the entries-from-below of the run decomposition,
   up = excursions - [end below], and U_j <= 2^(j-1)/3 + 4.
E. Landing parity (d): the predicate depends on (x_1 mod 3, v mod 2)
   only, so the 3 x 2 table is a proof; tally of impossible pairs;
   every realised drop v >= 2 on every orbit obeys the rule.
F. Descents skip blocks: (4^k - 1)/3 -> 1 in one odd step.
G. Hover-kill certificates (e): 7/25 + 7/10 = 49/50, the boundary
   18/25, 2 79^50 > 80^50, the geometric tail constant, and a failing
   control for the certificate form.
H. Information only (no verdict): which thresholds 2^j the author's
   crossing leg (evidence/main.py section 4) visits on its reference
   orbits, against the thresholds those orbits actually cross.

Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/checks.py
(about 5 s; plain `python3 <path>` works as well).
"""

import sys
from fractions import Fraction

N_SEEDS = 30000
J_BACK = 18
J_CAP = 200

failures = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def v2(n):
    return (n & -n).bit_length() - 1


def odd_orbit(n):
    """Odd points of the T-orbit of n, stopped at the first 1."""
    while n % 2 == 0:
        n //= 2
    pts = [n]
    while pts[-1] != 1:
        m = 3 * pts[-1] + 1
        pts.append(m >> v2(m))
    return pts


def blk(x):
    return x.bit_length() - 1


def runs(pts):
    """List of (j, dwell, entry index) over every block j >= 0."""
    out = []
    for i, x in enumerate(pts):
        if out and out[-1][0] == blk(x) and out[-1][2] + out[-1][1] == i:
            out[-1] = (out[-1][0], out[-1][1] + 1, out[-1][2])
        else:
            out.append((blk(x), 1, i))
    return out


orbits = {s: odd_orbit(s) for s in range(1, N_SEEDS + 1)}

# --- A. run-mass bracket ---------------------------------------------
# Fails if some odd point had 1/x outside (2^-(j+1), 2^-j] or a point
# were dropped or double-counted by the run decomposition.
okA = True
for s, pts in orbits.items():
    recip = sum(Fraction(1, x) for x in pts)
    mass = sum(Fraction(d, 2**j) for j, d, _ in runs(pts))
    okA &= Fraction(1, 2) * mass < recip <= mass
    okA &= sum(d for _, d, _ in runs(pts)) == len(pts)
check(f"A1 bracket (1/2)M < Sigma <= M, all seeds <= {N_SEEDS}, j >= 0", okA)
pts5 = orbits[5]  # 5 -> 1
restricted = sum(Fraction(d, 2**j) for j, d, _ in runs(pts5) if j >= 2)
check(
    "A2 witness: with runs only for j >= 2 the right side fails on 5 -> 1 "
    f"(Sigma = {sum(Fraction(1, x) for x in pts5)} > M = {restricted})",
    sum(Fraction(1, x) for x in pts5) > restricted,
)

# --- B. up-entry lemma, backward --------------------------------------
# Fails if some predecessor below 2^j had v >= 2, sat outside the
# source band, or its image left the landing band.
okB = True
for j in range(1, J_BACK + 1):
    lo, hi = 2**j, 2 ** (j + 1)
    landings = set()
    for x1 in range(lo + 1, hi, 2):
        for v in range(1, j + 4):
            num = 2**v * x1 - 1
            if num % 3:
                continue
            x0 = num // 3
            okB &= x0 % 2 == 1 and v2(3 * x0 + 1) == v
            if x0 < lo:
                okB &= v == 1
                okB &= 3 * x0 >= 2 ** (j + 1) - 1
                okB &= 2 * x1 < 3 * 2**j + 1
                landings.add(x1)
        # every v >= 2 predecessor is >= 2^j: (4 x1 - 1)/3 > x1 >= 2^j
    expected = {n for n in range(lo, 3 * 2 ** (j - 1) + 1) if n % 6 == 5}
    okB &= landings == expected
check(f"B backward up-entry lemma + landing set == 5 mod 6 band, j <= {J_BACK}", okB)


# --- C. supply cap, closed form ---------------------------------------
def count_res(a, b, residues, mod=6):
    """#{n in [a, b] : n mod `mod` in residues}, exact."""
    return sum((b - r) // mod - (a - 1 - r) // mod for r in residues)


okC1 = okC2 = okC3 = True
half_bound_fails = []
half_true_fails = []
ratio_rows = []
for j in range(0, J_CAP + 1):
    a, b = 2**j, (3 * 2**j + 1 + 1) // 2 - 1  # last integer < (3 2^j+1)/2
    if b < a:
        continue
    cop = count_res(a, b, (1, 5))
    five = count_res(a, b, (5,))
    cap = count_res(2**j, 2 ** (j + 1) - 1, (1, 5))
    okC1 &= cop <= Fraction(2**j + 1, 6) + 2
    okC2 &= cop + 1 <= Fraction(2**j, 2) / 3 + 4
    okC3 &= abs(cap - Fraction(2**j, 3)) <= Fraction(2, 3)
    if Fraction(2**j, 2) / 3 + 4 > Fraction(cap, 2):
        half_bound_fails.append(j)
    if Fraction(five) > Fraction(cap, 2):
        half_true_fails.append(j)
    if j in (10, 50, 200):
        ratio_rows.append((j, Fraction(five, cap)))
check(f"C1 band coprime-3 odds <= (2^j+1)/6 + 2, j = 0..{J_CAP}", okC1)
check(f"C2 band coprime-3 odds + 1 <= 2^(j-1)/3 + 4, j = 0..{J_CAP}", okC2)
check(f"C3 |block coprime-3 odd capacity - 2^j/3| <= 2/3, j = 0..{J_CAP}", okC3)
check(
    "C4 true landing count (5 mod 6) <= half the block capacity, "
    f"j = 0..{J_CAP}",
    not half_true_fails,
)
print(
    "      the stated BOUND exceeds half the capacity for j in "
    f"{half_bound_fails[:12]}{' ...' if len(half_bound_fails) > 12 else ''}"
    f" (last {half_bound_fails[-1] if half_bound_fails else None})"
)
for j, r in ratio_rows:
    print(f"      j = {j}: (landing set)/(capacity) = {float(r):.6f}")

# --- D. crossing calculus at every threshold ---------------------------
# Fails on a skipping ascent, an alternation miscount, an upward
# crossing that is not a run entry from below, or U_j over the cap.
okD = True
thresholds_checked = 0
for s, pts in orbits.items():
    top = max(pts).bit_length() + 1
    rr = runs(pts)
    entries_below = {}
    for j, d, i in rr:
        if i > 0 and pts[i - 1] < 2**j:
            entries_below[j] = entries_below.get(j, 0) + 1
    for j in range(0, top + 1):
        t = 2**j
        ups = downs = 0
        start_below = int(pts[0] < t)
        end_below = int(pts[-1] < t)
        exc = start_below
        for p, q in zip(pts, pts[1:]):
            if p < t <= q:
                ups += 1
                okD &= q < 2 * t
            elif q < t <= p:
                downs += 1
                exc += 1
        okD &= ups - downs == start_below - end_below
        okD &= ups == exc - end_below
        okD &= ups == entries_below.get(j, 0)
        okD &= ups <= Fraction(2**j, 2) / 3 + 4
        thresholds_checked += 1
check(
    f"D crossing calculus, all seeds <= {N_SEEDS}, every threshold "
    f"({thresholds_checked} orbit-thresholds)",
    okD,
)

# --- E. landing parity ---------------------------------------------------
# The integrality of (2^v x1 - 1)/3 depends on (x1 mod 3, v mod 2) only.
table = {}
for r in range(3):
    for p in range(2):
        v = 2 + p  # representative v >= 2 of parity p
        x1 = 3 + r  # representative of residue r
        table[(r, p)] = (2**v * x1 - 1) % 3 == 0
okE1 = all(
    ((2**v * x1 - 1) % 3 == 0) == table[(x1 % 3, v % 2)]
    for x1 in range(1, 200)
    for v in range(2, 40)
)
check("E1 integrality is a function of (x1 mod 3, v mod 2)", okE1)
check(
    "E2 table: (1, even) and (2, odd) possible; (0, *), (1, odd), "
    "(2, even) impossible",
    table == {(0, 0): False, (0, 1): False, (1, 0): True, (1, 1): False,
              (2, 0): False, (2, 1): True},
)
impossible_all = sum(1 for k, ok in table.items() if not ok)
impossible_nonzero = sum(1 for k, ok in table.items() if k[0] and not ok)
print(
    f"      impossible pairs: {impossible_all} of 6 over residues 0,1,2; "
    f"{impossible_nonzero} of 4 over the landing residues 1,2"
)
okE3 = True
for pts in orbits.values():
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        v = v2(3 * p + 1)
        okE3 &= q % 3 != 0
        if v >= 2:
            okE3 &= (q % 3 == 1) == (v % 2 == 0)
    okE3 &= all(x % 3 for x in pts[1:])
check("E3 realised drops obey the rule; no landing divisible by 3", okE3)

# --- F. descents skip blocks ---------------------------------------------
okF = True
for k in range(2, 40):
    x = (4**k - 1) // 3
    okF &= odd_orbit(x)[:2] == [x, 1] and blk(x) - blk(1) == 2 * k - 2
check("F (4^k-1)/3 -> 1 in one odd step drops 2k-2 blocks, k = 2..39", okF)

# --- G. hover-kill certificates -----------------------------------------
check("G1 7/25 + 7/10 = 49/50 < 1", Fraction(7, 25) + Fraction(7, 10) == Fraction(49, 50))
check("G2 7/25 + 18/25 = 1 (ratio 1 at the boundary)", Fraction(7, 25) + Fraction(18, 25) == 1)
check("G3 2 * 79^50 > 80^50, i.e. 2^(-1/50) < 79/80", 2 * 79**50 > 80**50)
check("G4 1/(1 - 79/80) = 80", 1 / (1 - Fraction(79, 80)) == 80)
# G5 is the failing control of G3's certificate form: 71/72 is NOT an
# upper bound for 2^(-1/50) (2 71^50 < 72^50), so the integer test
# 2 n^50 > (n+1)^50 does separate valid from invalid ratio bounds.
check("G5 control: 2 * 71^50 < 72^50 (71/72 is not a ratio bound)",
      2 * 71**50 < 72**50)

# --- H. coverage of the author's crossing leg (information) ---------------
for seed in (27, 26623, 82411, 2**20 - 1):
    pts = odd_orbit(seed)
    crossed = sorted({j for j in range(0, max(pts).bit_length() + 1)
                      for p, q in zip(pts, pts[1:]) if p < 2**j <= q})
    author = set(range(2, pts[0].bit_length() + 1))
    missed = [j for j in crossed if j not in author]
    print(f"      H seed {seed}: upward-crossed j = {crossed[0]}..{crossed[-1]}; "
          f"author visits 2..{pts[0].bit_length()}; not visited {missed}")

print("ALL CHECKS PASS" if not failures else f"FAILED: {failures}")
sys.exit(1 if failures else 0)
