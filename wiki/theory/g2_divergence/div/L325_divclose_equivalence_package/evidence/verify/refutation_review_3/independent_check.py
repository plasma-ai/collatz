#!/usr/bin/env python3
"""Independent computational legs for the L325 refutation review.

Every leg is computed from the mathematics, with no import from the
subject's ``tools`` package and no reading of subject files. The routes
differ from the author's ``evidence/main.py`` on purpose:

- odd points and valuations come from iterating the T map itself and
  reading valuations off T-clock time differences, never from a Syracuse
  step helper;
- identities (I1), (I2) and the window ledger are checked in
  cross-multiplied integer form, not as Fraction equalities;
- the constant bracket 3 ln P_p <= S_p <= (18/5) ln P_p is tested on
  actual orbit prefixes with certified logarithm enclosures (the author
  checks only a polynomial on a grid);
- W-tameness is tested as a two-sided equivalence, so the leg can fail
  on either side of the boundary.

Legs
----
A. Mod-3 lemma (b): complete finite case analysis over Z/3 x Z/2 (a full
   proof, since 2^v mod 3 has period 2), plus a T-clock sweep over every
   start n <= 6*10^4, even starts included, to the first arrival at 1.
B. (I1) and (I2) in integer form, with e_p = (T-time of x_p) - (T-time
   of x_0), on full orbits and on long prefixes of large seeds.
C. Constant bracket of (c) on every prefix of the sampled orbits, with
   certified enclosures of ln P_p and S_p; the extremal ratio S_p/ln P_p
   is located and compared with 18/5 and 3 in the claim's own units.
D. Dyadic bracket of (c)(5) on every prefix, block index by doubling.
E. Window ledger of (e) on every window [s_0, k) of full trajectories of
   every start n <= 400, and the equivalence
   "k is W-tame  <=>  x_k <= x_{s_0} 2^W P_win" for W in
   {-1, 0, 1, 2, 5, 1/2}.
F. Reading hazard in (e): an explicit finite window where the bound
   fails when x_{s_0} is read as the s_0-th odd point instead of the
   T-clock value.
G. Context caps quoted in the Conventions paragraph, on the extremal
   packings: ln C(k) <= 1/2 + (1/6) ln k and the sieved
   ln P <= ln(10/9) + 1/3 + (1/9) ln(3p-2), for 1 <= k, p <= 1500.

Exact integer/Fraction arithmetic in every verdict path. Logarithms are
certified fixed-point enclosures whose series routine raises on cap
exhaustion. Deterministic. Exit 0 iff every check passes.

Rerun (from any directory, at nice 10; the standard library suffices):

    nice -n 10 python3 -B independent_check.py

Runtime: about 3 s.
"""

import sys
from fractions import Fraction

FAILURES = []
COUNT = [0]


def check(name, ok, detail=''):
    """Record and print one named check."""
    COUNT[0] += 1
    if not ok:
        FAILURES.append(name)
    tag = 'ok' if ok else 'FAIL'
    suffix = f' -- {detail}' if detail else ''
    print(f'  [{tag}] {name}{suffix}')


# ---------------------------------------------------------------------
# primitives (own implementations)
# ---------------------------------------------------------------------


def t_map(n):
    """The T map on positive integers."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def t_trajectory(n, max_len=None):
    """T-clock values n_0 = n, n_1, ... up to the first value 1 (inclusive)."""
    out = [n]
    while out[-1] != 1 and (max_len is None or len(out) < max_len):
        out.append(t_map(out[-1]))
    return out


def odd_points_tclock(n, max_points=None, max_len=None):
    """Odd points of the T-orbit of n with their T-clock times.

    Stops at the first odd point equal to 1 (inclusive) or at the caps.
    """
    traj = t_trajectory(n, max_len)
    pts = [(t, x) for t, x in enumerate(traj) if x & 1]
    if max_points is not None:
        pts = pts[:max_points]
    return pts, traj


def v2_loop(m):
    """2-adic valuation by repeated halving (independent of bit tricks)."""
    v = 0
    while m % 2 == 0:
        m //= 2
        v += 1
    return v


class SeriesCapExhausted(RuntimeError):
    """A certified series did not reach its tolerance within the cap."""


def _atanh_fixed(num, den, guard_bits, cap):
    """Enclose atanh(num/den) for 0 <= num/den <= 1/3 in fixed point.

    Returns integers (lo, hi) with lo/2^G <= atanh(num/den) <= hi/2^G,
    G = guard_bits. Raises SeriesCapExhausted if the tail bound is not
    below 2^-G within ``cap`` terms.
    """
    g = guard_bits
    one = 1 << g
    if num == 0:
        return 0, 0
    # outward-rounded u
    u_lo = (num << g) // den
    u_hi = -((-num << g) // den)
    pow_lo, pow_hi = u_lo, u_hi
    u2_lo = (u_lo * u_lo) >> g
    u2_hi = -((-(u_hi * u_hi)) >> g)
    s_lo, s_hi = 0, 0
    for i in range(cap):
        d = 2 * i + 1
        s_lo += pow_lo // d
        s_hi += -((-pow_hi) // d)
        nxt_hi = -((-(pow_hi * u2_hi)) >> g)
        # tail after this term: sum_{m>i} u^{2m+1}/(2m+1)
        #   <= u^{2i+3} / ((2i+3) (1 - u^2))
        tail_den = (2 * i + 3) * (one - u2_hi)
        tail_hi = -((-(nxt_hi << g)) // tail_den)
        if tail_hi <= 1:
            return s_lo, s_hi + tail_hi + 1
        pow_lo = (pow_lo * u2_lo) >> g
        pow_hi = nxt_hi
    raise SeriesCapExhausted(f'atanh({num}/{den}) not certified in {cap} terms')


_LN2_CACHE = {}


def _ln2_fixed(g):
    if g not in _LN2_CACHE:
        lo, hi = _atanh_fixed(1, 3, g, cap=4 * g + 16)
        _LN2_CACHE[g] = (2 * lo, 2 * hi)
    return _LN2_CACHE[g]


def ln_enclosure(num, den, bits):
    """Certified enclosure of ln(num/den) for num >= den > 0.

    Returns Fractions (lo, hi), each with denominator dividing 2^bits,
    lo <= ln(num/den) <= hi.
    """
    if not (num >= den > 0):
        raise ValueError('ln_enclosure needs num >= den > 0')
    g = bits + 40
    # reduce: num/den = 2^m * (a/b) with 1 <= a/b < 2 and m >= 0
    m = num.bit_length() - den.bit_length()
    if num < (den << m):
        m -= 1
    a, b = num, den << m
    if not (m >= 0 and b <= a < 2 * b):
        raise AssertionError('argument reduction failed')
    # ln q = 2 atanh((q-1)/(q+1)), (q-1)/(q+1) in [0, 1/3)
    at_lo, at_hi = _atanh_fixed(a - b, a + b, g, cap=4 * g + 16)
    l2_lo, l2_hi = _ln2_fixed(g)
    lo = m * l2_lo + 2 * at_lo
    hi = m * l2_hi + 2 * at_hi
    # round outward to 'bits' bits
    shift = g - bits
    return Fraction(lo >> shift, 1 << bits), Fraction(-((-hi) >> shift), 1 << bits)


# ---------------------------------------------------------------------
# hand-derived anchors: refuse to believe the code until they agree
# ---------------------------------------------------------------------
print('Anchors (hand-derived instances)')
# Known constants to 30 places (ln 2 = 0.693147180559945309417232121458...,
# ln 3 = 1.098612288668109691395245236922..., ln(4/3) = 2 ln 2 - ln 3,
# ln 10^6 = 6 ln 10, ln 10 = 2.302585092994045684017991454684...). A
# 30-place truncation d satisfies d <= true < d + 10^-30, so a correct
# enclosure of width < 2^-70 must overlap [d, d + 10^-30].


def anchor(num, den, digits, name):
    d = Fraction(int(digits.replace('.', '')), 10 ** len(digits.split('.')[1]))
    lo, hi = ln_enclosure(num, den, 80)
    check(f'anchor {name} enclosure meets [{digits}, +1e-30], width < 2^-70',
          lo <= d + Fraction(1, 10**30) and d <= hi and hi - lo < Fraction(1, 2**70))


anchor(2, 1, '0.693147180559945309417232121458', 'ln 2')
anchor(3, 1, '1.098612288668109691395245236922', 'ln 3')
anchor(4, 3, '0.287682072451780927439219005993', 'ln(4/3)')
anchor(10**6, 1, '13.815510557964274104107948728106', 'ln 10^6')
try:
    _atanh_fixed(1, 3, 200, cap=3)
    check('series cap exhaustion raises', False)
except SeriesCapExhausted:
    check('series cap exhaustion raises', True)
# window ledger by hand: 7 -> 11 -> 17 -> 26 -> 13; N = 4, O = 3,
# P_win = (22/21)(34/33)(52/51); 13 * 16 = 208 = 7 * 27 * 38896/35343
check('hand ledger 7..13: 13*2^4 == 7*3^3*(22*34*52)/(21*33*51)',
      Fraction(13 * 16) == 7 * 27 * Fraction(22 * 34 * 52, 21 * 33 * 51)
      and t_trajectory(7, 5) == [7, 11, 17, 26, 13])

# ---------------------------------------------------------------------
# A. mod-3 lemma
# ---------------------------------------------------------------------
print('A. mod-3 lemma (b)')
# A1: 3x + 1 == 1 (mod 3) for every residue of x; 2^v mod 3 depends only on
# v mod 2 (4 == 1); so x_j * 2^v == 1 (mod 3) and the claim x_j == (-1)^v
# is decided by the finite table r in Z/3, w = v mod 2.
ok = all((3 * r + 1) % 3 == 1 for r in range(3))
ok &= all(pow(2, v, 3) == pow(2, v % 2, 3) for v in range(0, 64))
for r in range(3):
    for w in range(2):
        if (r * pow(2, w, 3)) % 3 == 1:
            ok &= (r == (1 if w == 0 else 2)) and r != 0
check('A1 complete case analysis over Z/3 x Z/2 (proof of (b))', ok)

# A2: T-clock sweep over all starts, even starts included
SWEEP = 60000
ok_cong, ok_first, ok_zero_after, n_pts = True, True, True, 0
for n in range(1, SWEEP + 1):
    pts, traj = odd_points_tclock(n)
    for j in range(1, len(pts)):
        v = pts[j][0] - pts[j - 1][0]  # T-steps between odd points = v_{j-1}
        x = pts[j][1]
        n_pts += 1
        if x % 3 != (1 if v % 2 == 0 else 2):
            ok_cong = False
    # at most one odd point divisible by 3, and only the first
    div3 = [j for j, (_, x) in enumerate(pts) if x % 3 == 0]
    if div3 not in ([], [0]):
        ok_first = False
    # stronger invariant: no T-value after the first odd time is 0 mod 3
    t0 = pts[0][0]
    if any(x % 3 == 0 for x in traj[t0 + 1:]):
        ok_zero_after = False
check(f'A2 x_j == (-1)^(v_(j-1)) mod 3 via T-clock, all n <= {SWEEP} '
      f'({n_pts} odd points)', ok_cong)
check('A2 only the first odd point can be divisible by 3 (even starts too)', ok_first)
check('A2 no T-value after the first odd time is divisible by 3', ok_zero_after)
# T-clock gap equals v_2(3x+1) (the Syracuse valuation), checked separately
ok = True
for n in range(1, 4001, 2):
    pts, _ = odd_points_tclock(n)
    for j in range(1, len(pts)):
        if pts[j][0] - pts[j - 1][0] != v2_loop(3 * pts[j - 1][1] + 1):
            ok = False
check('A3 T-clock gap between odd points equals v_2(3x+1), odd n <= 4000', ok)

# ---------------------------------------------------------------------
# reference sample for B, C, D
# ---------------------------------------------------------------------
SAMPLE = []
for n in list(range(1, 2001, 2)) + [2**k * 27 for k in (1, 5, 40)]:
    SAMPLE.append(odd_points_tclock(n)[0])
for k in (64, 96, 128):
    SAMPLE.append(odd_points_tclock(2**k - 1, max_points=260)[0])
for i in range(12):  # deterministic large seeds from a fixed LCG
    seed = (6364136223846793005 * (i + 1) + 1442695040888963407) % 2**80
    SAMPLE.append(odd_points_tclock(seed | 1, max_points=260)[0])

# ---------------------------------------------------------------------
# B. identities (I1), (I2) in integer form
# ---------------------------------------------------------------------
print('B. identities (I1), (I2)')
ok_i1, ok_i2, ok_mono, n_pref = True, True, True, 0
for pts in SAMPLE:
    t0, x0 = pts[0]
    prod_3x, prod_3x1 = 1, 1
    affine = 0  # sum_{j<p} 3^{p-1-j} 2^{e_j}
    for p in range(1, len(pts)):
        tj, xj = pts[p - 1]
        prod_3x *= 3 * xj
        prod_3x1 *= 3 * xj + 1
        affine = 3 * affine + 2 ** (tj - t0)
        tp, xp = pts[p]
        e_p = tp - t0
        n_pref += 1
        # (I1) 2^{e_p} x_p = 3^p x_0 P_p, cross-multiplied
        if xp * 2**e_p * prod_3x != 3**p * x0 * prod_3x1:
            ok_i1 = False
        # (I2) times 3^{p-1}: x_p 2^{e_p} = 3^p x_0 + sum 3^{p-1-j} 2^{e_j}
        if xp * 2**e_p != 3**p * x0 + affine:
            ok_i2 = False
        # y_p > y_{p-1}  <=>  x_p 2^{e_p} > 3 x_{p-1} 2^{e_{p-1}}
        if not xp * 2**e_p > 3 * xj * 2 ** (tj - t0):
            ok_mono = False
check(f'B1 (I1) integer form on {n_pref} prefixes, e_p from T-clock times', ok_i1)
check('B2 (I2) integer form x_p 2^e_p = 3^p x_0 + sum 3^(p-1-j) 2^(e_j)', ok_i2)
check('B3 y_p strictly increasing', ok_mono)

# ---------------------------------------------------------------------
# C. constant bracket 3 ln P_p <= S_p <= (18/5) ln P_p, certified
# ---------------------------------------------------------------------
print('C. constant bracket of (c), certified logs')
ok_lo, ok_hi, n_pref = True, True, 0
breaks_17_5, breaks_31_10 = False, False
ratio_max, ratio_max_at = None, None
ratio_min, ratio_min_at = None, None
for idx, pts in enumerate(SAMPLE):
    xs = [x for _, x in pts]
    bits = 2 * max(x.bit_length() for x in xs) + 48
    one = 1 << bits
    s_lo, s_hi = 0, 0
    num, den = 1, 1
    for p in range(1, len(xs) + 1):
        x = xs[p - 1]
        s_lo += one // x
        s_hi += -((-one) // x)
        num *= 3 * x + 1
        den *= 3 * x
        l_lo, l_hi = ln_enclosure(num, den, bits)
        S_lo, S_hi = Fraction(s_lo, one), Fraction(s_hi, one)
        n_pref += 1
        if not 3 * l_hi <= S_lo:
            ok_lo = False
        if not 5 * S_hi <= 18 * l_lo:
            ok_hi = False
        # discrimination: a smaller upper constant or a larger lower
        # constant must fail somewhere, certified
        if 5 * S_lo > 17 * l_hi:
            breaks_17_5 = True
        if 10 * S_hi < 31 * l_lo:
            breaks_31_10 = True
        r_up, r_dn = S_hi / l_lo, S_lo / l_hi
        if ratio_max is None or r_up > ratio_max:
            ratio_max, ratio_max_at = r_up, (xs[0], p)
        if ratio_min is None or r_dn < ratio_min:
            ratio_min, ratio_min_at = r_dn, (xs[0], p)
check(f'C1 3 ln P_p <= S_p on {n_pref} orbit prefixes (certified)', ok_lo)
check(f'C2 S_p <= (18/5) ln P_p on {n_pref} orbit prefixes (certified)', ok_hi)
# extremal audit in the claim's own units. Mediant bound: S/lnP is at most
# max_j 3t_j/ln(1+t_j), increasing in t, so the supremum over all positive
# odd inputs is 1/ln(4/3), at the one-term prefix (1). Certify 1/ln(4/3) <
# 18/5, i.e. 18 ln(4/3) > 5.
l43_lo, l43_hi = ln_enclosure(4, 3, 120)
check('C3 sup S/lnP = 1/ln(4/3) < 18/5 (18 ln(4/3) > 5, certified)', 18 * l43_lo > 5)
check('C4 sample maximum ratio sits at the one-term prefix (1) and is < 18/5',
      ratio_max_at == (1, 1) and ratio_max < Fraction(18, 5),
      f'upper enclosure {float(ratio_max):.6f} at {ratio_max_at}')
check('C5 sample minimum ratio > 3 (inf 3 approached, not attained)',
      ratio_min > 3, f'lower enclosure {float(ratio_min):.6f}')
check('C6 leg C can fail: S_p > (17/5) ln P_p on some sampled prefix (certified)',
      breaks_17_5)
check('C7 leg C can fail: S_p < (31/10) ln P_p on some sampled prefix (certified)',
      breaks_31_10)

# ---------------------------------------------------------------------
# D. dyadic bracket
# ---------------------------------------------------------------------
print('D. dyadic occupancy bracket of (c)(5)')


def block_index(x):
    j, b = 0, 1
    while 2 * b <= x:
        b *= 2
        j += 1
    return j


ok, ok_strict, n_pref = True, True, 0
for pts in SAMPLE[:1003]:
    xs = [x for _, x in pts]
    if len(set(xs)) != len(xs):
        ok = False
    blocks = {}
    mid = Fraction(0)
    for p, x in enumerate(xs, start=1):
        j = block_index(x)
        if not (2**j <= x < 2 ** (j + 1)):
            ok = False
        blocks[j] = blocks.get(j, 0) + 1
        mid += Fraction(1, x)
        lower = sum(Fraction(c, 2 ** (b + 1)) for b, c in blocks.items())
        upper = sum(Fraction(c, 2**b) for b, c in blocks.items())
        n_pref += 1
        if not lower <= mid <= upper:
            ok = False
        if not lower < mid:
            ok_strict = False
check(f'D1 sum V_j 2^-(j+1) <= sum 1/x <= sum V_j 2^-j on {n_pref} prefixes', ok)
check('D2 left inequality strict on every finite prefix', ok_strict)

# ---------------------------------------------------------------------
# E. window ledger and tameness equivalence
# ---------------------------------------------------------------------
print('E. window ledger and W-tameness of (e)')
ok_ledger, ok_equiv, n_win, n_tame, n_wild = True, True, 0, 0, 0
W_INT = (-1, 0, 1, 2, 5)
for n in range(1, 401):
    traj = t_trajectory(n)
    for s0 in range(len(traj) - 1):
        num, den, odd = 1, 1, 0
        for k in range(s0 + 1, len(traj)):
            x = traj[k - 1]
            if x & 1:
                odd += 1
                num *= 3 * x + 1
                den *= 3 * x
            big_n = k - s0
            n_win += 1
            # ledger: x_k 2^N den = x_{s0} 3^O num
            if traj[k] * 2**big_n * den != traj[s0] * 3**odd * num:
                ok_ledger = False
            for w in W_INT:
                tame = (3**odd * 2 ** max(0, -w)) <= 2 ** (big_n + max(0, w))
                # bound x_k <= x_{s0} 2^w num/den, integer form
                bound = (traj[k] * den * 2 ** max(0, -w)
                         <= traj[s0] * num * 2 ** max(0, w))
                if tame != bound:
                    ok_equiv = False
                n_tame += tame
                n_wild += not tame
            # W = 1/2: tame iff 3^{2O} <= 2^{2N+1}; bound squared
            tame = 3 ** (2 * odd) <= 2 ** (2 * big_n + 1)
            bound = (traj[k] * den) ** 2 <= 2 * (traj[s0] * num) ** 2
            if tame != bound:
                ok_equiv = False
check(f'E1 ledger x_k 2^N = x_(s0) 3^O P_win on all {n_win} windows, n <= 400', ok_ledger)
check(f'E2 W-tame <=> x_k <= x_(s0) 2^W P_win, W in {{-1,0,1,2,5,1/2}} '
      f'({n_tame} tame, {n_wild} non-tame cases)', ok_equiv and n_tame > 0 and n_wild > 0)

# ---------------------------------------------------------------------
# F. reading hazard: x_{s_0} as the s_0-th odd point
# ---------------------------------------------------------------------
print('F. reading of x_(s0) in (e)')
traj = t_trajectory(12)
pts, _ = odd_points_tclock(12)
s0, k, w = 0, 1, 0
odd_in_window = [x for x in traj[s0:k] if x & 1]
p_win = Fraction(1)
for x in odd_in_window:
    p_win *= 1 + Fraction(1, 3 * x)
tame = 3 ** len(odd_in_window) <= 2 ** (k - s0 + w)
tclock_bound = traj[s0] * 2**w * p_win
oddpoint_bound = pts[s0][1] * 2**w * p_win
check('F1 n_0 = 12, s_0 = 0, k = 1, W = 0: k tame; T-clock bound holds (6 <= 12); '
      'odd-point reading fails (6 > 3)',
      tame and traj[k] <= tclock_bound and traj[k] > oddpoint_bound,
      f'x_k={traj[k]}, T-clock bound={tclock_bound}, odd-point bound={oddpoint_bound}')

# ---------------------------------------------------------------------
# G. context caps quoted in the Conventions paragraph
# ---------------------------------------------------------------------
print('G. context caps (Conventions paragraph)')
KMAX = 1500
BITS = 64
ok_l63, ok_l326 = True, True
# extremal unsieved packing: 1, 3, 5, ..., 2k-1
num, den = 1, 1
for kk in range(1, KMAX + 1):
    x = 2 * kk - 1
    num *= 3 * x + 1
    den *= 3 * x
    l_lo, l_hi = ln_enclosure(num, den, BITS)
    lk_lo, lk_hi = ln_enclosure(kk, 1, BITS)
    if not l_hi <= Fraction(1, 2) + lk_lo / 6:
        ok_l63 = False
check(f'G1 ln C(k) <= 1/2 + (1/6) ln k, 1 <= k <= {KMAX} (extremal packing)', ok_l63)
# extremal sieved packing: 1, 3, 5, 7, 11, 13, 17, 19, ... (one multiple of 3)
seq = [1, 3]
c = 5
while len(seq) < KMAX:
    if c % 3 != 0:
        seq.append(c)
    c += 2
num, den = 1, 1
l109_lo, _ = ln_enclosure(10, 9, BITS)
for p in range(1, KMAX + 1):
    x = seq[p - 1]
    num *= 3 * x + 1
    den *= 3 * x
    l_lo, l_hi = ln_enclosure(num, den, BITS)
    lp_lo, _ = ln_enclosure(3 * p - 2, 1, BITS)
    if not l_hi <= l109_lo + Fraction(1, 3) + lp_lo / 9:
        ok_l326 = False
check(f'G2 sieved ln P_p <= ln(10/9) + 1/3 + (1/9) ln(3p-2), 1 <= p <= {KMAX}', ok_l326)

# ---------------------------------------------------------------------
print()
if FAILURES:
    print(f'FAILURES ({len(FAILURES)} of {COUNT[0]}): ' + ', '.join(FAILURES))
    sys.exit(1)
print(f'ALL CHECKS PASS ({COUNT[0]} checks)')
sys.exit(0)
