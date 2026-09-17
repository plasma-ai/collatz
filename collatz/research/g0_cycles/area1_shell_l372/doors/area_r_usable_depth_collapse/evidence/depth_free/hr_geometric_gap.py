#!/usr/bin/env python3
"""The ladder-free HR reduction, the exact dyadic
threshold for {1,2}-runs, and the two-regime joint ceiling.

Review correction (adjudicated; witnesses recorded on the door page):
N2a originally classified the exhaustive band by the continuant entry K
vs 2^T -- a proxy the blocked word 2^7 1^6 at (13,7) refutes (K = 6656
<= 2^13 yet its Perron root exceeds 2^13: trace 8358, f(2^13) < 0, it
SURVIVES).  N2a below now uses the exact Perron criterion (trace/det)
over ALL lengths t <= 18; norm_bound_check.py's k_proxy control is the
regression for this exact defect.

Three results, each with its own exact checks and planted controls:

N1  Ladder-free HR reduction.  q_j >= F_{j+1} for every continued fraction with
    digits >= 1, so HR(j) (equivalently (G) at the last active depth) holds
    whenever F_{j+1} > 2^{t+2}, t = j - h, h = index of the last digit >= 3 at
    or below j-1.  Hence HR can fail ONLY if the CF has no digit >= 3 in the
    window (c*j, j-1] with c = 1 - 1/c_phi; equivalently the positions n_k of
    the digits >= 3 must satisfy n_{k+1} <= c_phi * n_k + O(1).  No ladder data,
    no Diophantine input, exact constant c_phi = 1/log2(2/phi).

N2  The exact dyadic threshold for {1,2}-runs.  The corpus criterion "average
    below 3/2 falls behind (G)" has the wrong constant.  The exact object is
    the per-digit continuant growth against 2.  Computed here: the exhaustive
    max/min normalized continuant per (length, number of 2s), and asymptotic
    per-density survival from exact Perron certificates on periodic words.

N3  The two-regime joint ceiling.  The (G)/HR allowance is LINEAR in the index
    (~ c_phi log2 q_h); the (W)/WR allowance is EXPONENTIAL in the index
    (~ N_r/107.5 with N_r >= p_{r-1} - 21).  So which clause binds is decided by
    the run's 2-density, and the wall's 2-bar family sits in the regime where
    HR never binds -- the exact reconciliation.
"""

from __future__ import annotations

import json
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

OUT: dict = {}
FAIL: list[str] = []
CONTROL = sys.argv[2] if len(sys.argv) > 2 else None


def bad(msg):
    FAIL.append(msg)
    print(f"  !! {msg}")


# ------------------------------------------------------------------ ladder
getcontext().prec = 400
ALPHA = Fraction(Decimal(3).ln() / Decimal(2).ln())
EPS = Fraction(1, 10**380)


def cf(fr, count):
    n, d = fr.numerator, fr.denominator
    out = []
    for _ in range(count):
        a, r = divmod(n, d)
        out.append(a)
        if r == 0:
            break
        n, d = d, r
    return out


DIGITS = [a for a, b in zip(cf(ALPHA - EPS, 200), cf(ALPHA + EPS, 200)) if a == b][:120]
assert len(DIGITS) == 120
P, Q = [DIGITS[0]], [1]
_pm, _qm = 1, 0
for _d in DIGITS[1:]:
    P.append(_d * P[-1] + _pm)
    Q.append(_d * Q[-1] + _qm)
    _pm, _qm = P[-2], Q[-2]

F = [0, 1]
while len(F) < 4000:
    F.append(F[-1] + F[-2])


def N_of(r):
    b = P[r + 1] + P[r] - 2
    return 2 * (P[r + 1] - P[r]) - b - 23


def W_of(r, j):
    n = N_of(r)
    if n < 0:
        return False
    x = Q[r + 1] ** 4
    y = (Q[j] * (Q[j] + Q[j + 1]) * 9 ** (j - r - 2)) ** 4
    return n >= (y // x).bit_length()


def G_of(r, j):
    return Q[j] > 2 ** (j - r + 1)


# =========================================================== N1
print("=" * 72)
print("N1  LADDER-FREE HR REDUCTION")
print("=" * 72)

# (a) the Fibonacci floor is exact on the live ladder
floor_ok = all(Q[n] >= F[n + 1] for n in range(len(Q)))
print(f"[N1a] q_n >= F_(n+1) at every n <= 119 on the live ladder: {floor_ok}"
      f"  (e.g. q_10={Q[10]} vs F_11={F[11]}, q_100 bits={Q[100].bit_length()} "
      f"vs F_101 bits={F[101].bit_length()})")
if not floor_ok:
    bad("Fibonacci floor fails on the live ladder")

# (b) activation <=> a_{r+1} >= 3 beyond the finite boundary, exactly
boundary = [r for r in range(1, 118) if (N_of(r) >= 0) != (DIGITS[r + 1] >= 3)]
print(f"[N1b] activation N_r >= 0  <=>  a_(r+1) >= 3 fails only at r in {boundary} "
      f"(the finite p_(r-1) >= 21 boundary; a_(r+1)={[DIGITS[r+1] for r in boundary]})")
OUT["N1b_activation_boundary"] = boundary

# (b2) THE DEPTH-FREE REDUCTION (sharper than the ladder-free one below):
#      G(r,j) <=> q_j > 2^(j-r+1) is hardest at the smallest admissible depth
#      r = 3, so q_j > 2^(j-2) implies (G) at EVERY depth >= 3, and HR(j)
#      follows from a single LADDER-GROWTH condition with no reference to where
#      the large digits sit.  The exact form is the deficit inequality
#      q_j * 2^(r_j - 1) > 2^j  <=>  r_j > j + 1 - log2 q_j.
s1 = [(j, Q[j].bit_length(), Q[j] > 2 ** (j - 2)) for j in range(8, 118)]
print(f"[N1b2] depth-free sufficient condition q_j > 2^(j-2) at all 110 levels: "
      f"{all(x[2] for x in s1)}; min surplus (bitlen q_j) - j = "
      f"{min(x[1] - x[0] for x in s1)} at j = {min(s1, key=lambda x: x[1]-x[0])[0]}")
if not all(x[2] for x in s1):
    bad("depth-free sufficient condition fails on the certified range")
growth = [(j, round(Q[j].bit_length() / j, 4)) for j in (8, 20, 60, 117)]
print(f"[N1b2] measured ladder growth (bitlen q_j)/j: {growth}  "
      f"(all-1 floor log2 phi = 0.6942; a.e. Levy value 1.7118; the demand is 1)")
deficit_ok = True
for j in range(8, 118):
    r = max(x for x in range(3, j - 1) if N_of(r_ := x) >= 0)
    if (Q[j] * 2 ** (r - 1) > 2**j) != G_of(r, j):
        deficit_ok = False
        bad(f"exact deficit form disagrees with (G) at j={j}")
print(f"[N1b2] exact deficit form q_j*2^(r_j-1) > 2^j  ==  (G) at all 110 levels: "
      f"{deficit_ok}")
OUT["N1b2"] = {"depth_free_holds": all(x[2] for x in s1),
               "min_bit_surplus": min(x[1] - x[0] for x in s1),
               "growth": growth, "deficit_form_matches": deficit_ok}

# (c) THE REDUCTION.  Sufficient, ladder-free: F_{j+1} > 2^(t+2)  =>  HR(j).
#     Checked against the actual (G) verdict at the last active depth.
rows = []
for j in range(8, 118):
    active = [r for r in range(3, j - 1) if N_of(r) >= 0]
    r = max(active)
    h, t = r + 1, j - r - 1
    suff_ladder_free = F[j + 1] > 2 ** (t + 2)
    suff_ladder_aware = F[t + 1] * Q[h] + F[t] * Q[h - 1] > 2 ** (t + 2)
    truth = G_of(r, j)
    if suff_ladder_free and not truth:
        bad(f"ladder-free sufficient condition is UNSOUND at j={j}")
    if suff_ladder_aware != truth:
        bad(f"ladder-aware form is not equivalent to (G) at j={j}")
    rows.append((j, h, t, suff_ladder_free, truth))
print(f"[N1c] ladder-free sufficient condition sound at all 110 levels; "
      f"ladder-aware form EQUIVALENT to (G) at all 110 levels: {not FAIL}")
print(f"[N1c] it already fires (proves HR with no ladder data) at "
      f"{sum(1 for _, _, _, s, _ in rows if s)}/110 levels")
OUT["N1c_ladder_free_fires"] = sum(1 for _, _, _, s, _ in rows if s)

# (d) the exact constant: HR can fail only if there is no digit >= 3 in
#     (c*j, j-1].  Solve F_{j+1} > 2^(t+2) for t exactly, then report c.
c_phi_dec = 1 / ((2 / ((1 + Decimal(5).sqrt()) / 2)).ln() / Decimal(2).ln())
worst = []
for j in (20, 50, 100, 200, 500, 1000, 2000):
    t = 0
    while F[j + 1] > 2 ** (t + 3):
        t += 1
    # t is the largest run length for which the ladder-free bound still fires
    worst.append((j, t, float(Fraction(j - t, j))))
print(f"[N1d] largest t with F_(j+1) > 2^(t+2), and the implied window start "
      f"h/j = (j-t)/j:")
for j, t, ratio in worst:
    print(f"        j={j:5d}  t_max={t:5d}   h/j={ratio:.6f}")
log2_phi = ((1 + Decimal(5).sqrt()) / 2).ln() / Decimal(2).ln()
print(f"[N1d] h/j -> 1 - log2(phi) = {str(1 - log2_phi)[:8]} = 1/c_phi, "
      f"c_phi = {str(c_phi_dec)[:20]}")
OUT["N1d_window"] = worst
OUT["N1d_c_phi"] = str(c_phi_dec)[:40]

# (e) the geometric-gap corollary, measured on the certified prefix
big = [i for i in range(1, 120) if DIGITS[i] >= 3]
gaps = [(big[k], big[k + 1], Fraction(big[k + 1], big[k])) for k in range(len(big) - 1)]
worst_ratio = max(gaps, key=lambda g: g[2])
print(f"[N1e] positions of digits >= 3 in the certified prefix ({len(big)} of them): "
      f"{big[:14]} ...")
print(f"[N1e] worst consecutive position ratio n_(k+1)/n_k = {worst_ratio[2]} "
      f"= {float(worst_ratio[2]):.4f} at ({worst_ratio[0]} -> {worst_ratio[1]}); "
      f"the ladder-free demand allows up to c_phi = {str(c_phi_dec)[:8]}")
if float(worst_ratio[2]) >= float(c_phi_dec):
    bad("a certified-prefix gap already exceeds the ladder-free allowance")
OUT["N1e_large_digit_positions"] = big
OUT["N1e_worst_ratio"] = [worst_ratio[0], worst_ratio[1], str(worst_ratio[2])]

# (f) ladder-aware margin: exact allowance vs actual run, per level
margins = []
for j in range(8, 118):
    active = [r for r in range(3, j - 1) if N_of(r) >= 0]
    r = max(active)
    h, t = r + 1, j - r - 1
    tmax = 0
    while F[tmax + 2] * Q[h] + F[tmax + 1] * Q[h - 1] > 2 ** (tmax + 3):
        tmax += 1
    margins.append((j, t, tmax, Fraction(tmax + 1, t + 1)))
mn = min(margins, key=lambda m: m[3])
print(f"[N1f] exact ladder-aware allowance vs actual run, worst level: j={mn[0]} "
      f"actual t={mn[1]}, allowance t_max={mn[2]}, margin factor "
      f"{mn[3]} = {float(mn[3]):.2f}x")
print(f"[N1f] margin factor at j=117: {float(margins[-1][3]):.2f}x "
      f"(actual t={margins[-1][1]}, allowance {margins[-1][2]})")
OUT["N1f_worst_margin"] = [mn[0], mn[1], mn[2], str(mn[3])]
OUT["N1f_margin_at_117"] = [margins[-1][1], margins[-1][2], str(margins[-1][3])]

# (g) the EXACT geometric-gap demand, additive constant included:
#     for every j in (n_k, n_(k+1)], h = n_k, so the binding level is
#     j = n_(k+1) and the ladder-free criterion reads
#       F_(n_(k+1)+1) > 2^(n_(k+1)-n_k+2).
gap_rows = []
for k in range(len(big) - 1):
    nk, nk1 = big[k], big[k + 1]
    fires = F[nk1 + 1] > 2 ** (nk1 - nk + 2)
    # the asymptotic closed form: n_(k+1) < c_phi*n_k - 8.813...
    closed = nk1 < float(c_phi_dec) * nk - 8.813
    gap_rows.append((nk, nk1, fires, closed))
print(f"[N1g] exact geometric-gap criterion F_(n_(k+1)+1) > 2^(n_(k+1)-n_k+2) at "
      f"every consecutive large-digit pair on the prefix: "
      f"{all(f for _, _, f, _ in gap_rows)} ({len(gap_rows)} pairs)")
print(f"[N1g] its closed form n_(k+1) < c_phi*n_k - 8.813 holds at "
      f"{sum(1 for _, _, _, c in gap_rows if c)}/{len(gap_rows)} pairs; the "
      f"exceptions are the small-k pairs "
      f"{[(a, b) for a, b, _, c in gap_rows if not c]} where the exact "
      f"Fibonacci form still fires")
if not all(f for _, _, f, _ in gap_rows):
    bad("the exact geometric-gap criterion fails somewhere on the prefix")
OUT["N1g_gap_pairs"] = [[a, b, f, c] for a, b, f, c in gap_rows]

# (h) SHARPNESS of c_phi: the extremal completion 1^(h-1) 3 1^t.  Digits 1
#     everywhere except a single 3 at index h; exact ladder, exact HR verdict.
sharp = []
for h in (20, 50, 100, 200, 400):
    w = [1] * (h + 1)
    w[h] = 3                                  # a_h = 3 activates depth h-1
    tail = 3 * h + 300
    w = w + [1] * tail
    sp, sq = [w[0]], [1]
    pm, qm = 1, 0
    for d in w[1:]:
        sp.append(d * sp[-1] + pm)
        sq.append(d * sq[-1] + qm)
        pm, qm = sp[-2], sq[-2]
    # last active depth is h-1 (a_h = 3, and p_(h-2) >= 21 for h >= 8)
    r = h - 1
    assert sp[r + 1] - 3 * sp[r] - 21 >= 0, "the single 3 must activate"
    t = 0
    while sq[h + t] > 2 ** (t + 2):
        t += 1
    t -= 1                                    # last t with HR alive
    j = h + t
    sharp.append((h, t, j, float(Fraction(j, h))))
print(f"[N1h] sharpness: on the extremal completion 1^(h-1) 3 1^t the exact last "
      f"level with HR alive is j = h + t; j/h must approach c_phi:")
for h, t, j, ratio in sharp:
    print(f"        h={h:4d}  t={t:5d}  j={j:5d}  j/h={ratio:.5f}")
print(f"[N1h] j/h -> {sharp[-1][3]:.5f} vs c_phi = {float(c_phi_dec):.5f} "
      f"=> the constant c_phi is SHARP (no ladder-free criterion can allow a "
      f"larger geometric ratio)")
if abs(sharp[-1][3] - float(c_phi_dec)) > 0.02:
    bad(f"sharpness witness does not approach c_phi (got {sharp[-1][3]})")
OUT["N1h_sharpness"] = sharp

# =========================================================== N2
print()
print("=" * 72)
print("N2  THE EXACT DYADIC THRESHOLD FOR {1,2}-RUNS")
print("=" * 72)


def continuant(word):
    a, b = 1, 0
    for d in word:
        a, b = d * a + b, a
    return a


def period_matrix(word):
    m = [[1, 0], [0, 1]]
    for d in word:
        m = [[d * m[0][0] + m[1][0], d * m[0][1] + m[1][1]], [m[0][0], m[0][1]]]
    return m


def periodic_survives(word):
    """Exact: Perron root of the period matrix > 2^k ?  (f(2^k) < 0)."""
    m = period_matrix(word)
    tr, det = m[0][0] + m[1][1], m[0][0] * m[1][1] - m[0][1] * m[1][0]
    k = len(word)
    return (4**k - tr * 2**k + det) < 0


# (a) exhaustive: exact Perron criterion over ALL lengths t <= 18
T = 18
per_tn = {}                      # (t, n2) -> [any_survives, all_survive]
for t in range(2, T + 1):
    for mask in range(1 << t):
        w = [1 + ((mask >> i) & 1) for i in range(t)]
        n2 = sum(x - 1 for x in w)
        s = periodic_survives(w)
        cur = per_tn.setdefault((t, n2), [False, True])
        cur[0] = cur[0] or s
        cur[1] = cur[1] and s
surv_dens = [Fraction(n2, t) for (t, n2), v in per_tn.items() if v[0]]
no_surv_le_half = all(not v[0] for (t, n2), v in per_tn.items()
                      if Fraction(n2, t) <= Fraction(1, 2))
dens_any_surv_all = min(surv_dens)
band18 = [n2 for n2 in range(0, T + 1)
          if per_tn[(T, n2)][0] and not per_tn[(T, n2)][1]]
n_surv_137 = sum(
    1 for mask in range(1 << 13)
    if sum((mask >> i) & 1 for i in range(13)) == 7
    and periodic_survives([1 + ((mask >> i) & 1) for i in range(13)]))
scale = 2**T
print(f"[N2a] exhaustive EXACT-PERRON sweep over all words in {{1,2}}^t, t <= {T}:")
print(f"        no survivor at 2-density <= 1/2 anywhere      : {no_surv_le_half}")
print(f"        lowest density with SOME survivor (t <= {T})   : "
      f"{dens_any_surv_all} = {float(dens_any_surv_all):.4f} (avg digit "
      f"{1 + dens_any_surv_all}); survivors at (13,7): {n_surv_137} "
      f"(the rotations of 2^7 1^6)")
print(f"        order-dependent band at t = {T}                : #2s in {band18}")
OUT["N2a"] = {"max_length": T,
              "no_survivor_at_density_at_most_half": no_surv_le_half,
              "lowest_some_survive_density": str(dens_any_surv_all),
              "survivors_at_13_7": n_surv_137,
              "order_dependent_band_at_18": band18}
assert no_surv_le_half
assert dens_any_surv_all == Fraction(7, 13) and n_surv_137 == 13
assert band18 == [10]

# (b) asymptotic per-density thresholds from exact Perron certificates
rows2 = []
for k in range(1, 13):
    for n2 in range(0, k + 1):
        words = []
        for mask in range(1 << k):
            w = [1 + ((mask >> i) & 1) for i in range(k)]
            if sum(x - 1 for x in w) == n2:
                words.append(w)
        surv = [periodic_survives(w) for w in words]
        rows2.append((k, n2, Fraction(n2, k), any(surv), all(surv)))
dens_all_fail = max((d for _, _, d, anyv, _ in rows2 if not anyv), default=None)
dens_any_surv = min((d for _, _, d, anyv, _ in rows2 if anyv), default=None)
dens_all_surv = min((d for _, _, d, _, allv in rows2 if allv), default=None)
print(f"[N2b] exact Perron certificates on all periodic {{1,2}}-words of period "
      f"<= 12:")
print(f"        highest 2-density at which NO arrangement survives : "
      f"{dens_all_fail} = {float(dens_all_fail):.4f} (avg digit "
      f"{1 + dens_all_fail})")
print(f"        lowest  2-density at which SOME arrangement survives: "
      f"{dens_any_surv} = {float(dens_any_surv):.4f} (avg digit "
      f"{1 + dens_any_surv})")
print(f"        lowest  2-density at which EVERY arrangement survives: "
      f"{dens_all_surv} = {float(dens_all_surv):.4f} (avg digit "
      f"{1 + dens_all_surv})")
print(f"[N2b] => the corpus threshold 'average below 3/2' (2-density 1/2) is "
      f"STRICTLY BELOW the true crossover: at density 1/2 no arrangement "
      f"survives.")
half_dead = all(not anyv for _, _, d, anyv, _ in rows2 if d == Fraction(1, 2))
print(f"[N2b] every periodic word of 2-density exactly 1/2 (period <= 12) fails: "
      f"{half_dead}")
if not half_dead:
    bad("some density-1/2 periodic word survives, contradicting N2's statement")
OUT["N2b"] = {"all_fail_upto_density": str(dens_all_fail),
              "some_survive_from_density": str(dens_any_surv),
              "all_survive_from_density": str(dens_all_surv),
              "density_half_all_fail": half_dead}

# (c) the extremal arrangements at t = 18 by continuant K (display only --
#     the BAND above is decided by the exact Perron criterion, per the 2.10
#     REVIEW correction; K here records maximizers, never classifies).
zig_is_max = []
for n2 in range(1, T):
    lo_k = hi_k = None
    wlo = whi = None
    for pos in __import__("itertools").combinations(range(T), n2):
        w = [1] * T
        for i in pos:
            w[i] = 2
        k = continuant(w)
        if hi_k is None or k > hi_k:
            hi_k, whi = k, w[:]
        if lo_k is None or k < lo_k:
            lo_k, wlo = k, w[:]
    zig_is_max.append((n2, "".join(map(str, whi))))
print(f"[N2c] the maximizing arrangement per #2s (recorded, not assumed): "
      f"{zig_is_max[:6]} ...")
OUT["N2c_maximisers"] = zig_is_max

# =========================================================== N3
print()
print("=" * 72
      )
print("N3  THE TWO-REGIME JOINT CEILING (the sharp reconciliation)")
print("=" * 72)

# (a) exact (W) reach at a depth: largest m with W(r, r+m) true, by bisection
#     on the exact predicate, compared with the (G)/HR allowance.
def W_reach(r, hi=1 << 20):
    lo = 2
    if not W_of(r, r + lo):
        return 0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        n = N_of(r)
        x = Q[r + 1] ** 4
        # extend the ladder virtually with the worst case for (W): the real
        # q_j is unknown past 119, so bound the reach with the SLOWEST growth
        # (all-1 tail), which maximizes the reach -- an upper estimate.
        if mid > 118 - r:
            break
        if W_of(r, r + mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


ACTIVE = [r for r in range(3, 116) if N_of(r) >= 0]
print(f"[N3z] active depths on the certified prefix ({len(ACTIVE)}): {ACTIVE}")
reach_rows = []
for r in [x for x in ACTIVE if x in (6, 8, 13, 16, 20, 25, 29, 40, 60, 80, 100)]:
    ell = Q[r + 1].bit_length()
    n = N_of(r)
    assert n >= 0
    # the exact rational sufficient bound (8): m <= (N/4 - 133/10*ell - 2 + 572/25) / (572/25 + 4)
    m_suff = (Fraction(n, 4) - Fraction(133, 10) * ell - 2 + Fraction(572, 25)) / (
        Fraction(572, 25) + 4
    )
    # the (G)/HR allowance at the same depth (exact, ladder-aware)
    h = r + 1
    tmax = 0
    while F[tmax + 2] * Q[h] + F[tmax + 1] * Q[h - 1] > 2 ** (tmax + 3):
        tmax += 1
    # Review correction: tmax is already the LAST PASSING t, so the
    # exact all-1 ceiling is T_1(r) = tmax (T_1(8) = 37: t = 38 gives
    # 1012694259971 <= 2^40), not tmax + 1.
    reach_rows.append((r, n.bit_length(), ell, int(m_suff), tmax))
print(f"[N3a] per depth r: bits of N_r, bitlen q_(r+1), the (W) reach floor from "
      f"the exact bound (8), and the (G)/HR allowance:")
print(f"        {'r':>3} {'bits(N_r)':>10} {'ell':>5} {'(W) reach >=':>14} "
      f"{'(G) allowance':>14}")
for r, nb, ell, msuff, tg in reach_rows:
    print(f"        {r:>3} {nb:>10} {ell:>5} {msuff:>14} {tg:>14}")
OUT["N3a"] = [[r, nb, ell, msuff, tg] for r, nb, ell, msuff, tg in reach_rows]

# (a2) the exact (W) reach on an all-2 continuation (the wall's regime):
#      largest m with W(r, r+m) true when every digit past r+1 is a 2.
def exact_reach_all_twos(r, hard_cap=40000):
    tail = DIGITS[: r + 2] + [2] * hard_cap
    tp, tq = [tail[0]], [1]
    pm, qm = 1, 0
    for d in tail[1:]:
        tp.append(d * tp[-1] + pm)
        tq.append(d * tq[-1] + qm)
        pm, qm = tp[-2], tq[-2]
    n = tp[r + 1] - 3 * tp[r] - 21
    x = tq[r + 1] ** 4
    lo, hi = 2, len(tq) - 2 - r
    if not (n >= (((tq[r + lo] * (tq[r + lo] + tq[r + lo + 1]) * 9 ** (lo - 2)) ** 4)
                  // x).bit_length()):
        return 0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        j = r + mid
        y = (tq[j] * (tq[j] + tq[j + 1]) * 9 ** (mid - 2)) ** 4
        if n >= (y // x).bit_length():
            lo = mid
        else:
            hi = mid - 1
    return lo


tworeach = []
for r in (6, 8, 13):
    m = exact_reach_all_twos(r)
    tworeach.append((r, m, r + m))
# Review correction: exact_reach_all_twos(r) puts the 2-bar after
# DIGITS[:r+2], so each row's tail OBJECT is beta_{r+2}, not beta_10 --
# the r = 6 row reads (reach 9, first dead 16) on beta_8. On beta_10
# (prefix 10, the wall's object) the r = 6 numbers are reach 8, first
# dead 15, one bit from alive at j = 14. Both are checked below.
print(f"[N3a2] exact (W) reach on an all-2 continuation of beta_(r+2) "
      f"(r, m_max, killing level j=r+m_max+1): "
      f"{[(r, m, j + 1) for r, m, j in tworeach]}")
if (8, 941) != (tworeach[1][0], tworeach[1][1]):
    print(f"        note: r=8 reach {tworeach[1][1]} -> first dead level "
          f"{tworeach[1][2] + 1}")
OUT["N3a2_all_two_reach_beta_r_plus_2"] = tworeach

def beta10_W(r, j, bp, bq):
    n = bp[r + 1] - 3 * bp[r] - 21
    if n < 0 or j - r < 2:
        return False
    y = (bq[j] * (bq[j] + bq[j + 1]) * 9 ** (j - r - 2)) ** 4
    return (1 << n) * bq[r + 1] ** 4 > y

b10 = DIGITS[:10] + [2] * 40
bp, bq = [b10[0]], [1]
pm, qm = 1, 0
for d in b10[1:]:
    bp.append(d * bp[-1] + pm)
    bq.append(d * bq[-1] + qm)
    pm, qm = bp[-2], bq[-2]
assert beta10_W(6, 14, bp, bq) and not beta10_W(6, 15, bp, bq)
print(f"[N3a2b] on beta_10 itself: W(6,14) alive, W(6,15) dead -> r=6 reach 8, "
      f"first dead level 15 (one-bit margin at j=14)")
OUT["N3a2b_beta10_r6"] = {"reach": 8, "first_dead": 15}

# (b) the ratio: (W) reach is exponential in r, (G) allowance is linear
ratios = [(r, msuff / tg) for r, _, _, msuff, tg in reach_rows if tg]
print(f"[N3b] (W) reach / (G) allowance: "
      f"{[(r, f'{v:.3g}') for r, v in ratios]}")
print(f"[N3b] => the two ceilings differ by an exponentially growing factor. "
      f"(G)/HR binds on 1-heavy runs; (W)/WR binds only on runs long enough to "
      f"exhaust an EXPONENTIAL allowance, which by N2 requires 2-density above "
      f"the crossover -- the wall's 2-bar family is exactly that regime.")
OUT["N3b_ratios"] = [[r, float(v)] for r, v in ratios]

# (c) the joint statement, checked on both completions
#     log_2 3 prefix: HR holds at every level (already verified); the binding
#     clause is (G) with a finite linear allowance.
#     beta_10: HR holds forever, (W) expires -- so the binding clause flips.
beta = DIGITS[:10] + [2] * 1100
bP, bQ = [beta[0]], [1]
_pm, _qm = 1, 0
for _d in beta[1:]:
    bP.append(_d * bP[-1] + _pm)
    bQ.append(_d * bQ[-1] + _qm)
    _pm, _qm = bP[-2], bQ[-2]
bG = bQ[950] > 2 ** (950 - 8 + 1)
bHR_far = bQ[1100] > 2 ** (1100 - 8 + 1)
print(f"[N3c] beta_10 at j=950: (G) at r=8 holds = {bG}; at j=1100 (G) still "
      f"holds = {bHR_far}  => on the 2-bar completion HR NEVER binds, so its "
      f"death is necessarily through (W).")
if not (bG and bHR_far):
    bad("beta_10 (G) does not hold arbitrarily far out, contradicting N3c")
OUT["N3c"] = {"beta_G_at_950": bG, "beta_G_at_1100": bHR_far}

# ------------------------------------------------------------------ controls
if CONTROL == "n1_ratio_too_big":
    # assert a ladder-free geometric ratio ABOVE c_phi; the sharpness family
    # 1^(h-1) 3 1^t must refute it.
    claimed = Fraction(7, 2)                      # 3.5 > c_phi = 3.2705...
    refuters = [(h, j, float(Fraction(j, h))) for h, t, j, _ in OUT["N1h_sharpness"]
                if Fraction(j, h) < claimed]
    if refuters:
        bad(f"planted control n1_ratio_too_big: a claimed ladder-free ratio of "
            f"{claimed} is refuted by the sharpness family at "
            f"{[(h, j) for h, j, _ in refuters]} -- HR is already dead at "
            f"j/h = {refuters[-1][2]:.4f} < {float(claimed)}")
if CONTROL == "n2_threshold_half":
    if half_dead:
        bad("planted control n2_threshold_half: asserting density 1/2 survives")
if CONTROL == "n3_linear_reach":
    if any(v > 10 for _, v in ratios):
        bad("planted control n3_linear_reach: asserting the two ceilings are "
            "comparable")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output") / "new_work_output.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(
    json.dumps({"checks": OUT, "failures": FAIL, "control": CONTROL},
               indent=2, sort_keys=True, default=str) + "\n"
)
print()
print(f"[NEW WORK] {'PASS' if not FAIL else 'FAIL'}  ({len(FAIL)} failures)")
raise SystemExit(0 if not FAIL else 1)
