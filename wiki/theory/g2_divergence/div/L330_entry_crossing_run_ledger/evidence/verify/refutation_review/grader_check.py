#!/usr/bin/env python3
"""Grader's third-route spot-check for L330 as of 2026-09-18.

Routes differ from both author (evidence/main.py) and reviewer
(reviewer_checks.py):
  * odd points computed by iterating the charter map C (3x+1, x/2) and
    keeping odd values, not by syr_step or by v_2 shifts;
  * (b) U_j counted directly as "number of j-runs whose first point has an
    odd predecessor < 2^j" on a random family of 48..60-bit odd seeds (the
    reviewer used all odd seeds below 20000; the author four reference
    orbits), and checked against 2^{j-1}/3 + 4 and the sharper 2^j/12 + 2;
  * (b) the exact coprime-3 odd count of the bottom band and of the whole
    block by closed forms, compared to brute force, j = 2..40;
  * (c) telescoping identity #up - #down = [start below] - [end below] and
    the excursion identity on the same random family;
  * (d) reverse construction: for every odd x_1 in B_j (j <= 12) and
    v = 1..12, x_0 = (2^v x_1 - 1)/3 is an integer iff (-1)^v x_1 == 1 mod 3,
    and when it is, the forward step from x_0 returns x_1 with valuation v;
  * (e) exact sizing of Finding 6: the j at which the displayed term
    6 2^{(7/25)(j+1)} 2^{-j/50} (beta = 7/10) drops below 1/2 and 1/3, and
    the j_1 from which the all-j display is no longer implied by the
    trivial per-block cap 1/2, in exact integer arithmetic.
Standard library only; exact integers and Fractions in every verdict.
"""
import random
import sys
from fractions import Fraction

fails = []


def chk(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)


def odd_points_charter(seed):
    """Odd values of the charter orbit C(x) = 3x+1 (odd), x/2 (even), until 1."""
    pts = []
    x = seed
    while True:
        if x % 2 == 1:
            pts.append(x)
            if x == 1:
                return pts
            x = 3 * x + 1
        else:
            x //= 2


def block(x):
    return x.bit_length() - 1


random.seed(20260918)
SEEDS = [random.getrandbits(random.randint(48, 60)) | 1 for _ in range(150)]
SEEDS += [2**k - 1 for k in range(20, 41)] + [2**k + 1 for k in range(20, 41)]

# ---------- (b) corollary: U_j on random orbits ----------
ok_cap = True
ok_sharp = True
ok_v1 = True
max_ratio = Fraction(0)
pairs = 0
for seed in SEEDS:
    pts = odd_points_charter(seed)
    top = max(pts).bit_length() + 1
    for j in range(2, top + 1):
        th = 2**j
        U = 0
        for i in range(1, len(pts)):
            if block(pts[i]) == j and block(pts[i - 1]) != j and pts[i - 1] < th:
                U += 1
                # entry from below: v = 1 and landing in the bottom band, == 2 mod 3
                ok_v1 &= 2 * pts[i] == 3 * pts[i - 1] + 1
                ok_v1 &= 2 * pts[i] < 3 * th + 1 and pts[i] % 3 == 2
        ok_cap &= U <= Fraction(2 ** (j - 1), 3) + 4
        ok_sharp &= U <= Fraction(2**j, 12) + 2
        if U:
            max_ratio = max(max_ratio, Fraction(U) / (Fraction(2 ** (j - 1), 3) + 4))
        pairs += 1
chk(f"(b) U_j <= 2^{{j-1}}/3 + 4 on {len(SEEDS)} orbits, all j to orbit max ({pairs} pairs)", ok_cap)
chk("(b) every entry-from-below has v = 1, lands in the bottom band, and is == 2 (mod 3)", ok_v1)
chk("(b) sharper U_j <= 2^j/12 + 2 also holds (not claimed)", ok_sharp)
print(f"      max U_j / (2^{{j-1}}/3 + 4) observed: {float(max_ratio):.4f}")

# ---------- (b) counts by closed form vs brute force ----------
ok = True
for j in range(2, 41):
    lo, hi = 2**j, 3 * 2 ** (j - 1)  # integers of the bottom band [2^j, (3 2^j+1)/2)
    n_int = hi - lo + 1
    ok &= n_int == 2 ** (j - 1) + 1
    n_odd = 2 ** (j - 2)  # odd integers 2^j+1 .. 3 2^{j-1}-1
    # multiples of 3 among odd integers in [lo, hi]: odd multiples of 3 are 3(2k+1)
    m3 = sum(1 for n in range(lo + 1, hi, 2) if n % 3 == 0) if j <= 22 else None
    if m3 is not None:
        cop = n_odd - m3
        ok &= cop <= Fraction(2 ** (j - 1), 3) + Fraction(2, 3)
        ok &= cop <= Fraction(2**j + 1, 6) + 2  # the proof's intermediate
        ok &= cop + 1 <= Fraction(2 ** (j - 1), 3) + 4
        # whole block capacity (L327(b) gloss): odd coprime-3 in B_j
        capb = sum(1 for n in range(2**j + 1, 2 ** (j + 1), 2) if n % 3 != 0)
        ok &= abs(capb - Fraction(2**j, 3)) <= Fraction(2, 3)
        ok &= capb <= Fraction(2**j, 3) + 2
chk("(b) bottom band: 2^{j-1}+1 integers, 2^{j-2} odds, coprime-3 count <= 2^{j-1}/3 + 2/3 <= proof's (2^j+1)/6 + 2; block capacity within 2/3 of 2^j/3, j = 2..22 (integer count to 40)", ok)

# ---------- (c) telescoping and excursion identities on random orbits ----------
ok = True
skip_seen = False
for seed in SEEDS:
    pts = odd_points_charter(seed)
    top = max(pts).bit_length() + 1
    for j in range(0, top + 1):
        th = 2**j
        s = [1 if x >= th else 0 for x in pts]
        ups = sum(1 for a, b in zip(s, s[1:]) if a == 0 and b == 1)
        downs = sum(1 for a, b in zip(s, s[1:]) if a == 1 and b == 0)
        ok &= ups - downs == s[-1] - s[0]  # telescoping (finite form)
        # never-skip: an upward crossing lands in B_j
        ok &= all(block(b) == j for a, b in zip(pts, pts[1:]) if a < th <= b)
        # excursions = maximal zero-segments of s
        exc = sum(1 for i, z in enumerate(s) if z == 0 and (i == 0 or s[i - 1] == 1))
        ok &= ups == exc - (1 - s[-1])
        # descents skip: some downward crossing lands below 2^{j-1}
        skip_seen |= any(b < th // 2 for a, b in zip(pts, pts[1:]) if b < th <= a and j >= 2)
chk("(c) #up - #down = [end above] - [start above] form, never-skip, #up = #excursions - [end below], all thresholds, random 48..60-bit family", ok)
chk("(c) descents can skip blocks (a downward crossing landing below 2^{j-1} observed)", skip_seen)

# ---------- (d) reverse construction ----------
ok = True
for j in range(2, 13):
    for x1 in range(2**j + 1, 2 ** (j + 1), 2):
        for v in range(1, 13):
            num = 2**v * x1 - 1
            integral = num % 3 == 0
            ok &= integral == ((((-1) ** v) * x1) % 3 == 1)
            if x1 % 3 == 0:
                ok &= not integral
            if integral:
                x0 = num // 3
                ok &= x0 % 2 == 1
                y = 3 * x0 + 1
                val = (y & -y).bit_length() - 1
                ok &= val == v and y >> v == x1
chk("(d) reverse construction: x_0 = (2^v x_1 - 1)/3 integral iff (-1)^v x_1 == 1 (mod 3); never for 3 | x_1; forward step returns x_1 with valuation exactly v; j = 2..12, v = 1..12", ok)

# ---------- (e) exact arithmetic and the sizing of Finding 6 ----------
chk("(e) 7/25 + 18/25 = 1; 7/25 + 7/10 - 1 = -1/50", Fraction(7, 25) + Fraction(18, 25) == 1 and Fraction(7, 25) + Fraction(7, 10) - 1 == Fraction(-1, 50))
chk("(e) 2 79^50 > 80^50 and 2 78^50 <= 80^50", 2 * 79**50 > 80**50 and not 2 * 78**50 > 80**50)


def term_below(j, bound):
    """Exact test: the beta = 7/10 block term 6 2^{(7/25)(j+1)} 2^{(7/10) j} 2^{-j} = 6 2^{7/25} 2^{-j/50} < bound,
    i.e. 6^50 2^{14} 2^{-j} < bound^50 (Fractions)."""
    lhs = Fraction(6**50 * 2**14, 2**j)
    return lhs < Fraction(bound) ** 50


first_half = next(j for j in range(0, 2000) if term_below(j, Fraction(1, 2)))
first_third = next(j for j in range(0, 2000) if term_below(j, Fraction(1, 3)))
print(f"      (e) beta = 7/10: displayed block term first < 1/2 at j = {first_half}, first < 1/3 at j = {first_third}")
# The all-j display (from j = 2) is implied by L330's own premises for blocks
# j < j_1 only through the trivial per-block mass cap (at most 2^{j-1} odd
# points in B_j on a distinct-values orbit, mass <= 1/2); it is implied for a
# given j_1 exactly while sum_{j=2}^{j_1-1} (term_j - 1/2) >= 0. Scaled-integer
# lower bounds: r = 2^{-1/50} and a = 2^{7/25} = (2^14)^{1/50} are rounded down
# to K-bit integers by bisection on the exact 50th-power test; powers and sums
# use floor division, so every value below is a lower bound.
K = 96
one = 2**K


def floor_root50_scaled(n_num, n_den):
    """Largest m with (m / 2^K)^50 < n_num / n_den."""
    lo, hi = 0, 4 * one
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**50 * n_den < n_num * one**50:
            lo = mid
        else:
            hi = mid
    return lo


r_s = floor_root50_scaled(1, 2)  # 2^{-1/50}, scaled, rounded down
a_s = floor_root50_scaled(2**14, 1)  # 2^{7/25}, scaled, rounded down
power = (r_s * r_s) >> K  # r^2, scaled lower bound
running = 0  # sum_{j=2}^{j1-1} 6 a r^j, scaled lower bound
j1_fail = None
for j1 in range(3, 5000):
    running += (6 * a_s * power) >> K  # adds block j = j1 - 1
    power = (power * r_s) >> K
    if running < ((j1 - 2) * one) // 2:  # sum over j = 2..j1-1 of 1/2 is (j1 - 2)/2
        j1_fail = j1
        break
print(f"      (e) all-j display (from j = 2) implied by the trivial per-block mass cap 1/2 for every j_1 < {j1_fail}; not implied by L330's premises alone from j_1 = {j1_fail} on (scaled-integer lower bounds, K = {K})")
a_u, r_u = a_s + 1, r_s + 1  # rounded up by one unit
rhs_all = Fraction(6 * a_u * r_u * r_u, one**3) / Fraction(one - r_u, one)
print(f"      (e) statement's all-j RHS (from j = 2) for beta = 7/10 is at most {float(rhs_all):.1f}")

# ---------- (a) Finding 1 witness ----------
pts = odd_points_charter(27)
chk("(a) finite prefix bracket strict-left on the orbit of 27 (charter route)", all(
    Fraction(1, 2) * sum(Fraction(1, 2**block(x)) for x in pts[:k]) < sum(Fraction(1, x) for x in pts[:k]) <= sum(Fraction(1, 2**block(x)) for x in pts[:k])
    for k in range(1, len(pts) + 1)))
print("      (a) Finding 1: the odd points of every orbit reaching 1 are eventually 1, 1, 1, ...; both sums are +infinity and '(1/2) inf < inf' is false; the iff is unaffected.")

print("FAILURES:" if fails else "ALL GRADER CHECKS PASS", fails if fails else "")
sys.exit(1 if fails else 0)
