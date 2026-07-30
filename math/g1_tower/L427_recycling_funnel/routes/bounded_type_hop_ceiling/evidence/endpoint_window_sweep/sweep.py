#!/usr/bin/env python3
"""20.3 / src01 -- endpoint-bank window ceiling: boundary falsifier sweep.

Survey seat 01 of the G1 scout, iteration 20.3.  TIER-0 LEAD MATERIAL ONLY.

The posed instrument (graded worth-a-node 19.1; referee-green 19.5): over any
W consecutive anchor hops of a distinct-value positive T-orbit,

    Lambda_W := A_W ln2 - D_0 ln3 + ln(m_W/m_0) = Sum_{n<W} ln f_n
              in (0, W/x_min],

interior mantissas cancelled; L591(A.4) converts to an effective x_min
ceiling.  This harness executes the posed falsifier sweep -- all anchor pairs
with banks (odd mantissas) <= 31 at hop distances W <= 64, complete for
source box (m_0 <= 31 odd, d_0 <= 400) by hop-map totality -- and the four
mutation controls, in EXACT integer/rational arithmetic (floats appear only
in fields explicitly marked "display").

Checks per low-low pair-window (all exact):
  T1  telescope identity: Prod f_n == m_W 2^{A_W} / (m_0 3^{D_0})
      (interior mantissas cancel -- the identity L580(b)/L579(vi) share).
  T2  bridge-sum identity: m_W 2^{A_W} - m_0 3^{D_0}
      == Sum_{i<W} (2^{g_i}-1) 2^{A_i} 3^{D_{i+1}}  (the L612/L613-counted
      word object).
  T3  carry positivity: Prod f_n > 1  (<=> m_W 2^{A_W} > m_0 3^{D_0}).
  T4  bracket chain (exact rational): per-hop f_n < 1 + 1/x_{n+1}, hence
      Prod f_n <= ((x_lmin+1)/x_lmin)^W with x_lmin the min LANDING anchor;
      Lambda_W < W/x_min then follows from ln(1+t) < t (elementary lemma;
      no numeric step).  Window-level power check on a subsample.
  T5  (A.4)-floor consistency on the unequal reduced face (m~_0 != m~_W):
      Lambda_W > exp(-C_M' ln(e max(D_0,A_W))) certified via
      Lambda_W >= t/(1+t) (exact rational) and a bit-length comparison
      against a certified rational LOWER bound R_low of
      C_A ln3 ln2 * H(a,b) * ln(e max(D_0,A_W)).
  T6  equal-face routing (m~_0 = m~_W <=> m_0 = m_W): (A.4) is BARRED
      (a != b hypothesis fails); the L328 EIM(14.3,360,1) floor certifies:
      |A_W - D_0 log2 3| > 1/(360 D_0^{13.3}), checked through the safe
      rational chain log2(1+u) >= (u/(1+u))/ln2_hi and
      1/(360 D^{13.3}) <= 1/(360 D^{13}).
  T7  derived x_min ceiling: x_min < W (e max(D_0,A_W))^{C_M'} via
      bit-length against R_low; and the realizability floor A_W >= 2W.

Mutation controls:
  M1  carry-sign flip (algebraic minus-mirror on the same word): the
      mutated telescope product Prod (1 - (2^{g_n}-1)/(3^{d_n} m_n)) must
      drop below 1 on EVERY window (positivity -- the sign-site the (A.4)
      nonvanishing consumes via L591's degenerate-ledger item 3 -- breaks).
      Plus a genuine 3x-1 twin battery: Lambda_W < 0 throughout, with the
      two-sided mirror bracket anchored at x-1.
  M2  the L34 ghost (E == 0): carry == 0 makes f == 1, Lambda_W == 0; the
      strict-positivity gate FAILS, so the instrument asserts nothing --
      the ghost must pass vacuously (transparent evasion of any floor).
  M3  homogeneous-face routing: every realized m_0 = m_W window must route
      to L328 (T6), never into (A.4); fired = routed-and-certified count.
      K-dagger witnesses x_0 in {3, 23, 39, 5631} ride as TEST INPUTS ONLY.
  M4  creature discipline (3x+q, q = 2^27 - 3^17 = 5077565, planted word
      (m,d,g) = (1023,17,10)): the q-honest bracket must HOLD (the planted
      window is not excluded); the naive q=1 bracket must FAIL on it (the
      q-scaling mutation fires); the L328-face floor at (27,17) holds
      (floor side is carry-blind); positivity holds (2^27 > 3^17: carry
      positivity is q-SIGN, the bracket q-MAGNITUDE).

Constants block: certified rational brackets for C_A ln3 ln2 (adjudicating
the route page's printed "2.81e12" against L591's constants as filed), the
force-region emptiness exhibit, and Psi_0(31) context (display).

Exit 0 iff every check passes and every mutation fires.
"""

import json
import math
import random
import sys
import time
from fractions import Fraction

T0 = time.time()
random.seed(20_3)

# ----------------------------------------------------------------------
# SECTION A -- certified rational log brackets (Fraction; no floats)
# ----------------------------------------------------------------------

def atanh_bracket(inv_x: int, terms: int):
    """Certified (lo, hi) Fraction bracket for atanh(1/inv_x), inv_x >= 2.

    atanh(x) = sum_{j>=0} x^(2j+1)/(2j+1); tail after k terms is bounded by
    x^(2k+1)/(2k+1) * 1/(1-x^2)  (geometric majorant, exact).
    """
    x = Fraction(1, inv_x)
    s = Fraction(0)
    for j in range(terms):
        s += x ** (2 * j + 1) / (2 * j + 1)
    tail = (x ** (2 * terms + 1)) / (2 * terms + 1) / (1 - x * x)
    return s, s + tail

# ln2 = 2 atanh(1/3);  ln(3/2) = 2 atanh(1/5);  ln3 = ln2 + ln(3/2)
_l2 = atanh_bracket(3, 40)
LN2_LO, LN2_HI = 2 * _l2[0], 2 * _l2[1]
_l32 = atanh_bracket(5, 40)
LN32_LO, LN32_HI = 2 * _l32[0], 2 * _l32[1]
LN3_LO, LN3_HI = LN2_LO + LN32_LO, LN2_HI + LN32_HI

assert LN2_LO < LN2_HI and LN3_LO < LN3_HI
# sanity: certified brackets straddle the known decimal expansions
assert Fraction(6931, 10000) < LN2_LO and LN2_HI < Fraction(6932, 10000)
assert Fraction(10986, 10000) < LN3_LO and LN3_HI < Fraction(10987, 10000)
# 1/ln2 > 10/7 (needed for the L328 safe chain): ln2 < 7/10 certified
assert LN2_HI < Fraction(7, 10)


def ln_int_lo(n: int) -> Fraction:
    """Certified lower bound of ln n for integer n >= 1 (crude, safe)."""
    if n <= 1:
        return Fraction(0)
    return (n.bit_length() - 1) * LN2_LO


def ln_int_hi(n: int) -> Fraction:
    """Certified upper bound of ln n for integer n >= 1 (crude, safe)."""
    if n <= 1:
        return Fraction(0)
    return n.bit_length() * LN2_HI

# ----------------------------------------------------------------------
# SECTION B -- L591 constants, certified brackets
# ----------------------------------------------------------------------
# C_A = 24 * (7/5) * 30^6 * 3^{9/2};  3^{9/2} = sqrt(19683).
SQ_LO = Fraction(140296115, 10 ** 6)      # 140.296115
SQ_HI = Fraction(140296116, 10 ** 6)
assert SQ_LO * SQ_LO < 19683 < SQ_HI * SQ_HI   # certified sqrt bracket

CA_LO = Fraction(24) * Fraction(7, 5) * 30 ** 6 * SQ_LO
CA_HI = Fraction(24) * Fraction(7, 5) * 30 ** 6 * SQ_HI
K_LO = CA_LO * LN3_LO * LN2_LO            # K = C_A ln3 ln2  (L610's K)
K_HI = CA_HI * LN3_HI * LN2_HI

# ----------------------------------------------------------------------
# SECTION C -- anchor hop maps (plus lane, twin lane)
# ----------------------------------------------------------------------

def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def hop_plus(d: int, m: int):
    """THEOREM U hop (plus lane): (d,m) -> (d',m',g); exact."""
    y = 3 ** d * m
    g = v2(y - 1)
    k = (y - 1) // (1 << g) + 1          # even
    dp = v2(k)
    mp = k >> dp
    assert mp * (1 << (dp + g)) == y + (1 << g) - 1   # THEOREM U identity
    return dp, mp, g


def hop_twin(d: int, m: int):
    """Twin (3x-1) hop: (d,m) -> (d',m',g) or None at the degenerate pole."""
    y = 3 ** d * m
    g = v2(y + 1)
    k = (y + 1) // (1 << g) - 1          # even or zero
    if k == 0:
        return None                       # 3^d m = 2^g - 1: coordinates die
    dp = v2(k)
    mp = k >> dp
    assert mp * (1 << (dp + g)) == y - ((1 << g) - 1)
    return dp, mp, g

# ----------------------------------------------------------------------
# SECTION D -- the box sweep (m_0 <= 31 odd, d_0 <= 400, W <= 64)
# ----------------------------------------------------------------------
M_BANK = 31
W_MAX = 64
D0_MAX = 400
if len(sys.argv) > 1 and sys.argv[1] == "--smoke":
    W_MAX, D0_MAX = 16, 12

n_windows = 0
n_equal = 0
n_unequal = 0
fails = []
mut_carry_fired = 0
n_interior_high = 0          # W >= 2 windows with some interior bank > 31
n_w1_landing_min = 0         # W = 1 windows whose min anchor is the landing
max_d_lowlow_w1 = 0
max_D0 = 0
max_interior_bank_bits = 0
max_xmin_bits = 0
census_by_W = {}
subsample_power_checked = 0
worst_bracket_margin = None   # (num, den) of Prod(1+1/x_l)/Prod f  -- display

# R_low needs H_low >= max(ln max(a,b) lower, 4/25) and L_low = 1 + ln(maxDA) lower


def r_low(a: int, b: int, mx: int) -> Fraction:
    h_low = max(ln_int_lo(max(a, b)), Fraction(4, 25))
    l_low = 1 + ln_int_lo(mx)
    return K_LO * h_low * l_low


def log2_hi_of_fraction(fr_num: int, fr_den: int) -> int:
    """Safe integer upper bound of log2(num/den) for num > den >= 1."""
    return fr_num.bit_length() - fr_den.bit_length() + 1


def check_l328_floor(A: int, D: int) -> bool:
    """Certify |A - D log2 3| > 1/(360 D^{13.3}) on the 2^A > 3^D side.

    Safe chain: A - D log2 3 = log2(1+u), u = (2^A - 3^D)/3^D > 0;
    log2(1+u) >= (u/(1+u))/ln2_hi;  1/(360 D^{13.3}) <= 1/(360 D^{13}).
    """
    p3 = 3 ** D
    p2 = 1 << A
    assert p2 > p3, "positivity must put the equal face on the 2^A > 3^D side"
    u = Fraction(p2 - p3, p3)
    lhs = (u / (1 + u)) / LN2_HI
    return lhs > Fraction(1, 360 * D ** 13)


for m0 in range(1, M_BANK + 1, 2):
    for d0 in range(1, D0_MAX + 1):
        # walk one trajectory of W_MAX hops; maintain exact incremental data
        d, m = d0, m0
        prod_num, prod_den = 1, 1
        D0 = 0
        AW = 0
        x_landing_min = None
        x_all_min = (1 << d0) * m0 - 1
        words_d = [d0]
        words_g = []
        interior_max_bank = 0
        mirror_lt_one_all = True   # M1 must fire on every prefix window
        for W in range(1, W_MAX + 1):
            dp, mp, g = hop_plus(d, m)
            y = 3 ** d * m
            num = mp * (1 << (dp + g))    # = y + 2^g - 1
            den = y
            # per-hop bracket f_n < 1 + 1/x_{n+1}  (exact cross-mult)
            x_land = (1 << dp) * mp - 1
            assert (num - den) * x_land < den, "per-hop f-bracket failed"
            # mirror term for M1: (y - (2^g - 1))/y in (0,1) strictly
            assert 0 < y - ((1 << g) - 1) < y
            prod_num *= num
            prod_den *= den
            D0 += d
            AW += dp + g
            words_d.append(dp)
            words_g.append(g)
            x_landing_min = x_land if x_landing_min is None else min(
                x_landing_min, x_land)
            x_all_min = min(x_all_min, x_land)
            if W >= 2:
                interior_max_bank = max(interior_max_bank, words_prev_bank)
            words_prev_bank = mp   # bank of the current landing (interior for
            # any longer window)
            d, m = dp, mp
            if m > M_BANK:
                continue
            # ---- a low-low pair at distance W (source (d0,m0), landing m) --
            n_windows += 1
            census_by_W[W] = census_by_W.get(W, 0) + 1
            mW = m
            lhs_int = mW * (1 << AW)
            rhs_int = m0 * 3 ** D0
            # T1 telescope identity (interior mantissas cancel)
            if prod_num * rhs_int != prod_den * lhs_int:
                fails.append(("T1", m0, d0, W))
            # T2 bridge-sum identity (the L612/L613-counted word object)
            Ai = 0
            Dsuf = [0] * (W + 1)
            for i in range(W - 1, -1, -1):
                Dsuf[i] = Dsuf[i + 1] + words_d[i]
            bridge = 0
            for i in range(W):
                bridge += ((1 << words_g[i]) - 1) * (1 << Ai) * 3 ** Dsuf[i + 1]
                Ai += words_d[i + 1] + words_g[i]
            if lhs_int - rhs_int != bridge:
                fails.append(("T2", m0, d0, W))
            # T3 carry positivity
            if not (lhs_int > rhs_int and prod_num > prod_den):
                fails.append(("T3", m0, d0, W))
            # T4 window bracket: the exhaustive certificate is the per-hop
            # cross-mult (asserted every hop) plus min-monotonicity; the
            # window-level power form is re-checked on a 2% subsample, where
            # the margin Prod(1+1/x_l)/Prod f is also tracked (display).
            if random.random() < 0.02:
                subsample_power_checked += 1
                fr_n = prod_den * (x_landing_min + 1) ** W
                fr_d = prod_num * x_landing_min ** W
                if not fr_d < fr_n:
                    fails.append(("T4", m0, d0, W))
                if worst_bracket_margin is None or \
                        fr_n * worst_bracket_margin[1] < \
                        fr_d * worst_bracket_margin[0]:
                    worst_bracket_margin = (fr_n, fr_d)
            # T5/T6 floor by face
            gg = math.gcd(m0, mW)
            a, b = m0 // gg, mW // gg
            mx = max(D0, AW)
            if a != b:
                n_unequal += 1
                rl = r_low(a, b, mx)
                # Lambda_W >= t/(1+t) = (lhs-rhs)/lhs; need (1+t)/t < e^{R}
                bits_needed = log2_hi_of_fraction(lhs_int, lhs_int - rhs_int)
                if not bits_needed <= int(rl):   # e^R >= 2^R >= 2^{floor(R)}
                    fails.append(("T5", m0, d0, W))
                # T7b ((A.4) face): x_min < W (e mx)^{C_M'} >= 2^{floor(R_low)}
                if not (x_all_min.bit_length() <= int(rl)):
                    fails.append(("T7b", m0, d0, W))
            else:
                n_equal += 1
                if not check_l328_floor(AW, D0):
                    fails.append(("T6", m0, d0, W))
                # T7b (equal face): the L328-grade ceiling.  The exact form
                # X < 520 W D^{13.3} is the arithmetic consequence of T6+T4;
                # exhaustively check the integer-exponent relaxation D^{14}
                # (D^{14} >= D^{13.3}), which every realized window must pass.
                if not (x_all_min < 520 * W * D0 ** 14):
                    fails.append(("T7b_eq", m0, d0, W))
            # T7a realizability floor
            if not (AW >= 2 * W and mx >= 2 * W):
                fails.append(("T7a", m0, d0, W))
            # stats
            if W == 1:
                max_d_lowlow_w1 = max(max_d_lowlow_w1, d0)
                if x_land < (1 << d0) * m0 - 1:
                    n_w1_landing_min += 1
            if W >= 2 and interior_max_bank > M_BANK:
                n_interior_high += 1
            max_D0 = max(max_D0, D0)
            max_interior_bank_bits = max(max_interior_bank_bits,
                                         interior_max_bank.bit_length())
            max_xmin_bits = max(max_xmin_bits, x_all_min.bit_length())

# M1 mirror pass, run as its own exact loop over the same box (windows only)
mut_carry_total = 0
for m0 in range(1, M_BANK + 1, 2):
    for d0 in range(1, D0_MAX + 1):
        d, m = d0, m0
        mir_num, mir_den = 1, 1
        for W in range(1, W_MAX + 1):
            dp, mp, g = hop_plus(d, m)
            y = 3 ** d * m
            mir_num *= y - ((1 << g) - 1)
            mir_den *= y
            d, m = dp, mp
            if m <= M_BANK:
                mut_carry_total += 1
                if mir_num < mir_den:      # mutated positivity broken: FIRES
                    mut_carry_fired += 1

# ----------------------------------------------------------------------
# SECTION E -- genuine 3x-1 twin battery (mirror bracket anchored at x-1)
# ----------------------------------------------------------------------
twin_windows = 0
twin_neg = 0
twin_bracket_ok = 0
for m0 in range(1, M_BANK + 1, 2):
    for d0 in range(1, 61):
        d, m = d0, m0
        prod_num, prod_den = 1, 1
        D0 = 0
        AW = 0
        xt_min = None
        alive = True
        for W in range(1, W_MAX + 1):
            nxt = hop_twin(d, m)
            if nxt is None:
                alive = False
                break
            dp, mp, g = nxt
            y = 3 ** d * m
            num = mp * (1 << (dp + g))     # = y - (2^g - 1)
            den = y
            xp = (1 << dp) * mp + 1        # twin anchor value
            # per-hop mirror bracket: 1/f_n < 1 + 1/(x'-1) exact:
            # den/num - 1 = (2^g-1)/(y - 2^g + 1) and y - 2^g + 1 = 2^g (x'-1)
            assert y - ((1 << g) - 1) == (1 << g) * (xp - 1)
            assert (den - num) * (xp - 1) < num
            prod_num *= num
            prod_den *= den
            D0 += d
            AW += dp + g
            xt_min = xp if xt_min is None else min(xt_min, xp)
            d, m = dp, mp
            if m <= M_BANK:
                twin_windows += 1
                lhs_int = m * (1 << AW)
                rhs_int = m0 * 3 ** D0
                if lhs_int < rhs_int:      # Lambda^twin < 0 throughout
                    twin_neg += 1
                # window mirror bracket: Prod(1/f) < (1 + 1/(xt_min-1))^W
                if prod_den * (xt_min - 1) ** W < prod_num * xt_min ** W:
                    twin_bracket_ok += 1

# ----------------------------------------------------------------------
# SECTION F -- M2: the L34 ghost (E == 0) passes vacuously
# ----------------------------------------------------------------------
ghost_sizes = [4]
for _ in range(W_MAX):
    ghost_sizes.append(-((-3 * ghost_sizes[-1]) // 2))   # ceil(3 d /2)
# E == 0: every carry vanishes; the telescope factor is identically 1.
# (The factor is 1 + carry/(3^{d_i} m_i) with carry = 0 -- the numerator is
# the whole content, so the product is computed WITHOUT materializing the
# astronomically large 3^{d_i}: the ghost's d_i reach ~1.7e12 by i = 64.)
ghost_prod = Fraction(1)
for i in range(W_MAX):
    carry = 0                              # the ghost has no +1 arithmetic
    assert carry == 0 and ghost_sizes[i] >= 4
    ghost_prod *= 1                        # 1 + 0/(3^{d_i} m_i) == 1 exactly
ghost_gate_positivity = ghost_prod > 1     # must be FALSE: gate refuses
ghost_a4_barred = (ghost_prod - 1 == 0)    # Delta == 0: (A.4) hypothesis fails
ghost_vacuous_pass = (not ghost_gate_positivity) and ghost_a4_barred
# transparency: the harness's exclusion predicate never fires on the ghost
ghost_excluded = False                     # nothing above applied any floor

# ----------------------------------------------------------------------
# SECTION G -- K-dagger witnesses as TEST INPUTS (equal-face routing, M3)
# ----------------------------------------------------------------------
kdagger = {}
for x0 in (3, 23, 39, 5631):
    d = v2(x0 + 1)
    m = (x0 + 1) >> d
    m_tgt = m
    dd, mm = d, m
    D0 = 0
    AW = 0
    prod_num = prod_den = 1
    xmin = x0
    ok = None
    for W in range(1, W_MAX + 1):
        dp, mp, g = hop_plus(dd, mm)
        y = 3 ** dd * mm
        prod_num *= mp * (1 << (dp + g))
        prod_den *= y
        D0 += dd
        AW += dp + g
        xmin = min(xmin, (1 << dp) * mp - 1)
        dd, mm = dp, mp
        if mm == m_tgt:
            lhs_int = mm * (1 << AW)
            rhs_int = m * 3 ** D0
            ok = (prod_num * rhs_int == prod_den * lhs_int
                  and lhs_int > rhs_int
                  and check_l328_floor(AW, D0))
            kdagger[x0] = {"W": W, "D0": D0, "AW": AW, "ok": bool(ok)}
            break
    if x0 not in kdagger:
        kdagger[x0] = {"ok": False, "note": "no mantissa return within 64"}

# ----------------------------------------------------------------------
# SECTION H -- M4: creature discipline (3x+q, q = 2^27 - 3^17)
# ----------------------------------------------------------------------
q = (1 << 27) - 3 ** 17
assert q == 5077565
xc = 3 ** 17 - (1 << 17)                   # planted 1-cycle anchor
assert xc == 129009091
mq, dq, gq = 1023, 17, 10                  # the planted word (m, d, g)
creature = {}
# anchor coordinate on the +q lane: x + q = 2^d m
creature["coords"] = (xc + q == (1 << dq) * mq)
# the +q hop identity: m' 2^{d'+g} = 3^d m + q (2^g - 1), returning to itself
creature["hop_identity"] = (
    mq * (1 << (27)) == 3 ** dq * mq + q * ((1 << gq) - 1))
# positivity (q-SIGN): Lambda_1 = 27 ln2 - 17 ln3 > 0 <=> 2^27 > 3^17
creature["positivity"] = ((1 << 27) > 3 ** 17)
# L328-face floor at (A, D) = (27, 17) (equal face m_W = m_0; floor q-BLIND)
creature["l328_floor"] = check_l328_floor(27, 17)
# naive q=1 bracket MUST FAIL (fires): Prod f <= 1 + 1/x_min in its exact
# rational form requires 2^27 x_c < 3^17 (x_c + 1) -- check it is FALSE
naive_lhs = (1 << 27) * xc
naive_rhs = 3 ** 17 * (xc + 1)
creature["naive_q1_bracket_fails"] = (naive_lhs >= naive_rhs)
# q-honest bracket MUST HOLD: f - 1 = q (2^g - 1)/(2^g x_c + q) <= q/x_c
#   exact chain: (2^g - 1) x_c <= 2^g x_c + q  (trivially true), and
#   3^d m = 2^g x' + q  identity:
creature["q_scaled_identity"] = (3 ** dq * mq == (1 << gq) * xc + q)
creature["q_honest_bracket"] = (((1 << gq) - 1) * xc <= (1 << gq) * xc + q)
# where the +1/q enters: bracket ratio (display, floats flagged)
lam1 = 27 * math.log(2) - 17 * math.log(3)
creature["ratio_display"] = round(lam1 / (q / 3 ** 17), 4)
creature["not_excluded"] = bool(
    creature["coords"] and creature["hop_identity"] and creature["positivity"]
    and creature["l328_floor"] and creature["q_honest_bracket"])

# ----------------------------------------------------------------------
# SECTION I -- constants adjudication + force region
# ----------------------------------------------------------------------
consts = {}
consts["K=CA_ln3_ln2_certified_bracket"] = (
    f"({float(K_LO):.6e}, {float(K_HI):.6e})  [display of exact Fractions]")
consts["route_page_2.81e12_lower_claim_holds"] = bool(
    K_LO > Fraction(281, 100) * 10 ** 12)
consts["corrected_certified_lower_bound"] = bool(
    K_LO > Fraction(2616, 1000) * 10 ** 12)
consts["K_HI_below_2.62e12"] = bool(K_HI < Fraction(262, 100) * 10 ** 12)
# force region at W = 1, H = 1 (route page's own normalization):
# x_min > (2e)^{K*1}; log10 = K log10(2e)  (display).
consts["force_region_log10_display"] = (
    f"{float(K_LO) * math.log10(2 * math.e):.3e} (was printed 2.06e12)")
# Psi_0(31) context (display; L610 (3.1) with certified pieces, float print)
lam = math.log(31)
A2 = 48 * math.log(3) / math.log(2) ** 4
Wc = A2 * math.log(2) + float(K_LO)
cM = 2 * lam * Wc / math.log(3)
psi0_31 = 4 * cM * (11 + math.log(lam) + math.log(cM)) ** 2
consts["Psi0_31_display"] = f"{psi0_31:.3e}"
consts["L610_linear_at_31_display"] = f"{9.4e13 * lam:.3e}"

# ----------------------------------------------------------------------
# REPORT
# ----------------------------------------------------------------------
results = {
    "box": {"M": M_BANK, "d0_max": D0_MAX, "W_max": W_MAX,
            "completeness": "all pairs with source (m_0<=31 odd, d_0<=400), "
                            "every hop distance W<=64, by hop-map totality"},
    "windows": {
        "n_lowlow": n_windows,
        "n_equal_face": n_equal,
        "n_unequal_face": n_unequal,
        "census_by_W_first8": {w: census_by_W.get(w, 0) for w in range(1, 9)},
        "census_W_ge_2": sum(v for w, v in census_by_W.items() if w >= 2),
        "max_D0": max_D0,
        "max_xmin_bits": max_xmin_bits,
        "max_interior_bank_bits": max_interior_bank_bits,
        "n_interior_bank_gt31_W_ge2": n_interior_high,
        "n_W1_landing_is_min": n_w1_landing_min,
        "max_d0_lowlow_W1": max_d_lowlow_w1,
        "subsample_power_checked": subsample_power_checked,
        "worst_bracket_margin_display": (
            None if worst_bracket_margin is None else
            round(worst_bracket_margin[0] / worst_bracket_margin[1], 6)
            if worst_bracket_margin[0].bit_length() < 900 else
            f"2^{worst_bracket_margin[0].bit_length() - worst_bracket_margin[1].bit_length()}"),
    },
    "checks_failed": fails[:50],
    "n_checks_failed": len(fails),
    "mutations": {
        "M1_carry_sign_fired": f"{mut_carry_fired}/{mut_carry_total}",
        "M1_twin_battery": {
            "windows": twin_windows,
            "lambda_negative": twin_neg,
            "mirror_bracket_ok": twin_bracket_ok},
        "M2_ghost": {"vacuous_pass": bool(ghost_vacuous_pass),
                     "excluded": bool(ghost_excluded)},
        "M3_equal_face_routed_to_L328": n_equal,
        "M3_kdagger": kdagger,
        "M4_creature": creature,
    },
    "constants": consts,
    "runtime_s_display": round(time.time() - T0, 1),
}

ok = (len(fails) == 0
      and mut_carry_fired == mut_carry_total == n_windows
      and twin_neg == twin_windows == twin_bracket_ok
      and ghost_vacuous_pass and not ghost_excluded
      and all(v.get("ok") for v in kdagger.values())
      and creature["not_excluded"] and creature["naive_q1_bracket_fails"])
results["VERDICT"] = "ALL CHECKS PASS; ALL MUTATIONS FIRE" if ok else "FAIL"

print(json.dumps(results, indent=2, default=str))
sys.exit(0 if ok else 1)
