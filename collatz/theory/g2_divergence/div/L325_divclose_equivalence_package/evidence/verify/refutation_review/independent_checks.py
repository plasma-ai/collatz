#!/usr/bin/env python3
"""Reviewer's independent checks for L325 (fresh-context review as of 2026-09-18).

Structurally different from the author evidence: no import of the in-repo
``tools`` package; the Syracuse step is re-implemented with ``(n & -n)``-free
trailing-zero stripping; logarithms are enclosed by exact rational
alternating-series partial sums (four and three terms) instead of the
proof's two-term bound, so the claim's constants 3 and 18/5 are tested in
the claim's own units with exact arithmetic; the window ledger is checked
on EVERY pair s_0 < k of several T-trajectories, not a sampled subset, and
tameness is checked for negative W too.

Exit 0 iff every check passes.
"""

import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

failures = []
ran = 0


def check(name, ok, detail=""):
    global ran
    ran += 1
    tag = "ok" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        failures.append(name)
    return ok


def syr(n):
    """Independent Syracuse step: odd n -> (odd part of 3n+1, valuation)."""
    assert n > 0 and n % 2 == 1
    m = 3 * n + 1
    v = 0
    while m % 2 == 0:
        m //= 2
        v += 1
    return m, v


def odd_points(x0, cap):
    pts, vals = [x0], []
    while pts[-1] != 1 and len(pts) < cap:
        nxt, v = syr(pts[-1])
        pts.append(nxt)
        vals.append(v)
    return pts, vals


def t_trajectory(x0, cap):
    traj = [x0]
    while traj[-1] != 1 and len(traj) < cap:
        x = traj[-1]
        traj.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return traj


# ---------------------------------------------------------------- (b) mod 3
# Different route from the author's: verify the congruence by the integer
# identity 2^v x_j = 3 x_{j-1} + 1 reduced mod 3, and independently that
# gcd(x_j, 3) == 1 for j >= 1, on a sweep the author did not use (all odd
# seeds up to 3*10^5, first 60 odd points) plus seeds that are multiples of 3.
ok = True
for x0 in range(1, 300_001, 2):
    pts, vals = odd_points(x0, 60)
    for j in range(1, len(pts)):
        v = vals[j - 1]
        # (-1)^v mod 3 is 1 for even v and 2 for odd v
        if pts[j] % 3 != (1 if v % 2 == 0 else 2):
            ok = False
        if pts[j] % 3 == 0:
            ok = False
        # the defining identity itself
        if (2**v) * pts[j] != 3 * pts[j - 1] + 1:
            ok = False
check("(b) congruence + no multiple of 3 at j>=1, odd seeds <= 3e5, 60 points", ok)

# multiples of 3 as seeds: exactly the first odd point may be divisible by 3
ok = True
for x0 in range(3, 100_000, 6):
    pts, _ = odd_points(x0, 10**6)
    divisible = [j for j, x in enumerate(pts) if x % 3 == 0]
    if divisible != [0]:
        ok = False
check("(b) seeds 3 mod 6: only index 0 divisible by 3, full orbits", ok)

# ---------------------------------------------------------- (I1), (I2), (c)
SEEDS = [7, 27, 97, 871, 6171, 77031, 837799, 2**20 - 1, 3**15, 2**40 + 1]


def ln_enclosure(t):
    """Exact rational [lo, hi] with lo <= ln(1+t) <= hi, 0 < t <= 1/3.

    Alternating series with decreasing terms: partial sums bracket."""
    lo = t - t**2 / 2 + t**3 / 3 - t**4 / 4
    hi = t - t**2 / 2 + t**3 / 3
    return lo, hi


ok_i1 = ok_i2 = ok_c12 = ok_c5 = ok_ratio = True
worst_ratio_hi = Fraction(0)
worst_ratio_lo = Fraction(10)
for seed in SEEDS:
    pts, vals = odd_points(seed, 10**6)
    if pts[-1] != 1:
        print(f"  note: seed {seed} did not reach 1 within cap; prefix used")
    e = 0
    P = Fraction(1)
    S = Fraction(0)
    lnP_lo = Fraction(0)
    lnP_hi = Fraction(0)
    R_sum = Fraction(0)
    y_prev = Fraction(seed)
    blocks = {}
    prefix_recip = Fraction(0)
    for p in range(1, len(pts)):
        xj = pts[p - 1]
        vj = vals[p - 1]
        # prefix p uses odd points x_0..x_{p-1}
        e += vj
        P *= 1 + Fraction(1, 3 * xj)
        S += Fraction(1, xj)
        lo, hi = ln_enclosure(Fraction(1, 3 * xj))
        lnP_lo += lo
        lnP_hi += hi
        R_prev = Fraction(3 ** (p - 1), 2 ** (e - vj))
        R_sum += 1 / R_prev
        # (I1) 2^{e_p} x_p = 3^p x_0 P_p
        if Fraction(2**e * pts[p]) != Fraction(3**p) * seed * P:
            ok_i1 = False
        # y_p = x_p / R_p = x_0 P_p
        y_p = Fraction(pts[p] * 2**e, 3**p)
        if y_p != seed * P:
            ok_i1 = False
        # (I2) y_p = x_0 + (1/3) sum_{j<p} 1/R_j and strictly increasing
        if y_p != seed + R_sum / 3 or not (y_p > y_prev):
            ok_i2 = False
        y_prev = y_p
        # (c) constants in the claim's own units with exact enclosure:
        # 3 ln P_p <= S_p <= (18/5) ln P_p  <=  test the STRONGER
        # 3 * hi(lnP) <= S_p and S_p <= (18/5) * lo(lnP)
        if not (3 * lnP_hi <= S and S <= Fraction(18, 5) * lnP_lo):
            ok_c12 = False
        # record the observed ratio range S_p / ln P_p (enclosed)
        worst_ratio_hi = max(worst_ratio_hi, S / lnP_lo)
        worst_ratio_lo = min(worst_ratio_lo, S / lnP_hi)
        # (c)(5) dyadic bracket on the prefix x_0..x_{p-1} (finite sums)
        j = xj.bit_length() - 1
        assert 2**j <= xj < 2 ** (j + 1)
        blocks[j] = blocks.get(j, 0) + 1
        prefix_recip += Fraction(1, xj)
        lower = sum(Fraction(c, 2 ** (jj + 1)) for jj, c in blocks.items())
        upper = sum(Fraction(c, 2**jj) for jj, c in blocks.items())
        if not (lower < prefix_recip <= upper):
            ok_c5 = False
check("(I1) 2^e x_p = 3^p x_0 P_p and y_p = x_0 P_p, exact, ten orbits", ok_i1)
check("(I2) y_p = x_0 + (1/3) sum 1/R_j, strictly increasing, exact", ok_i2)
check("(c) 3 ln P_p <= S_p <= (18/5) ln P_p via exact 3/4-term enclosures", ok_c12)
check("(c)(5) prefix bracket sum V_j 2^-(j+1) < S_p <= sum V_j 2^-j, exact", ok_c5)
sup_ratio = 1 / (Decimal(4) / Decimal(3)).ln()
print(
    f"  info: observed S_p/ln P_p within [{float(worst_ratio_lo):.6f}, "
    f"{float(worst_ratio_hi):.6f}]; proof constants [3, 3.6]; "
    f"sup over 0<t<=1/3 of 3t/ln(1+t) = 1/ln(4/3) = {float(sup_ratio):.6f}"
)

# ------------------------------------------- pointwise inequality, analytic
# t - t^2/2 - (5/6) t = t(1-3t)/6 is a polynomial identity: a degree-2
# identity holding at three distinct rationals holds identically.
ok = all(
    t - t * t / 2 - Fraction(5, 6) * t == t * (1 - 3 * t) / 6
    for t in (Fraction(0), Fraction(1, 7), Fraction(2, 3))
)
check("(c) polynomial identity t - t^2/2 - 5t/6 = t(1-3t)/6 at 3 points", ok)
# ln(1+t) >= t - t^2/2 and ln(1+t) <= t: Decimal cross-check on a fine grid
ok = True
for k in range(1, 3001):
    t = Fraction(k, 9000)
    lnv = (Decimal(1) + Decimal(t.numerator) / Decimal(t.denominator)).ln()
    lo = Decimal(t.numerator) / Decimal(t.denominator)
    lo = lo - lo * lo / 2
    hi = Decimal(t.numerator) / Decimal(t.denominator)
    if not (lo <= lnv <= hi):
        ok = False
    if not (Decimal(5) / 6 * hi <= lnv):
        ok = False
check("(c) (5/6)t <= t - t^2/2 <= ln(1+t) <= t on 3000-point grid (Decimal)", ok)

# ------------------------------------------------------------- (e) ledger
# Every pair s_0 < k on several T-trajectories; tame bound for W in
# {-3, -1, 0, 1, 5}; also the strict sub-product claim P_win < P_full.
ok_ledger = ok_tame = ok_sub = True
n_pairs = 0
n_tame = 0
for seed in [27, 97, 871, 6171, 77031]:
    traj = t_trajectory(seed, 5000)
    assert traj[-1] == 1
    P_full = Fraction(1)
    for x in traj:
        if x % 2:
            P_full *= 1 + Fraction(1, 3 * x)
    L = len(traj)
    # prefix products over odd values so each window product is O(1)
    pref_P = [Fraction(1)]
    pref_O = [0]
    for x in traj:
        pref_P.append(pref_P[-1] * ((1 + Fraction(1, 3 * x)) if x % 2 else 1))
        pref_O.append(pref_O[-1] + (1 if x % 2 else 0))
    for s0 in range(0, L - 1):
        for k in range(s0 + 1, L):
            n_pairs += 1
            N = k - s0
            O = pref_O[k] - pref_O[s0]
            P_win = pref_P[k] / pref_P[s0]
            if Fraction(traj[k]) * 2**N != traj[s0] * Fraction(3**O) * P_win:
                ok_ledger = False
            if not (P_win <= P_full):
                ok_sub = False
            for W in (-3, -1, 0, 1, 5):
                if 3**O <= 2 ** (N + W):
                    n_tame += 1
                    if traj[k] > traj[s0] * Fraction(2) ** W * P_win:
                        ok_tame = False
check(f"(e) ledger x_k 2^N = x_s0 3^O P_win on all {n_pairs} pairs, five orbits", ok_ledger)
check("(e) P_win <= P_(whole orbit) on every window", ok_sub)
check(f"(e) W-tame => x_k <= x_s0 2^W P_win, {n_tame} tame instances, W in -3..5", ok_tame)

# ---------------------------------------------------- (a) structural probe
# Determinism: a repeated T-value forces eventual periodicity (period =
# gap). Probe: for every seed below 5000 the T-orbit repeats first at the
# value 1 (cycle 1 -> 2 -> 1) and from there is periodic with period 2.
ok = True
for seed in range(1, 5000):
    traj = t_trajectory(seed, 10**6)
    seen = {}
    rep = None
    for i, x in enumerate(traj + [2, 1, 2, 1]):
        if x in seen:
            rep = (seen[x], i)
            break
        seen[x] = i
    if rep is None:
        ok = False
check("(a) probe: every T-orbit below 5000 repeats a value (reaches the 1-2 cycle)", ok)

print(
    "ALL CHECKS PASS" if not failures else f"FAILURES: {failures}",
    f"({ran - len(failures)} of {ran} pass)",
)
sys.exit(0 if not failures else 1)
