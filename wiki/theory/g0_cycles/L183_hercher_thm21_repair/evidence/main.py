#!/usr/bin/env python3
"""Evidence for L183 (the Hercher Theorem 21 gap and its two repairs).

Notation ([H] = Hercher arXiv:2201.00406v3 = JIS 26 (2023) art. 23.3.5):
C(n) = n/2 (n even), (3n+1)/2 (n odd); an m-cycle has local minima
n_1..n_m, k_i >= 1 odd steps after n_i, K = sum k_i, delta = log2 3,
X0 = the verified floor. Theorem 21's premise for a window length m2:
S(m2) * log2((162/97) X0) <= (m2/m) K with S(j) = (delta^j-1)/(delta-1).
Printed width: W = (97(m-m2)+73)/(54 X0) + 3/(2^v-1) + 3(m2-1)/(2^v-1)^delta
with v = (m2/m) K / S(m2). Repaired width (Theorem 21'):
W_rep = (97(m-m2)+73)/(54 X0) + sum_{l=1}^{m2} 3/(2^{v_l}-1) with
v_l = (l/m) K / S(l) (so v_{m2} = v). Vertex width (part C, the
corrigendum's bound before its two final relaxations):
W_vtx = (97(m-m2)+73)/(54 X0) + sum_{j=0}^{m2-1} 3/(2^{delta^j v}-1).
Window bound in every mode: delta < (K+L)/K < delta + W/(3 K ln 2).

What this checks
----------------
1. Constants: delta = log2 3 enclosure (tools exactlog) cross-checked
   against integer-power anchors via sign_log2_form; ln 2 enclosed by
   two INDEPENDENT series routes (2 atanh(1/3) and atanh(3/5)) whose
   enclosures must overlap; the 2^x fractional-power enclosure is
   spot-checked on exact dyadic cases.
2. Lemma C (exponent-ladder monotonicity): v_l strictly decreasing in
   l, certified as l S(l+1) > (l+1) S(l) for every l on the grid
   1..1999 (--quick: 1..299), covering every window length any consumer
   uses (m <= 276).
3. Part A (the gap), at Hercher's own first calibration round
   (m = 91, K = 7e11, m2 = 47, X0 = 704 2^60): (a) the printed step's
   middle inequality n^{delta^l} <= n^delta is false for l >= 2
   (delta^l > delta certified, l = 2..12); (b) the whole-cycle
   witness: minima n_t = 2^{e_t} - 1 for t = 1..49 (e_1 from the
   floor, e_{t+1} = floor(delta_lo e_t) - 1) and n_t = X0 + 1 for
   t = 50..91, with k_t = 1 except at t = 47, 48, 49, satisfies the
   floor, Lemma 8 at every minimum, Lemma 20 on all 91 cyclic pairs
   (n_92 := n_1) and sum k = K exactly; the window n_45..n_91 has
   k-sum >= (m2/m)K and is k-maximal among the 91 cyclic windows, yet
   x_44 > x_91 (x = log2(n+1)), and its exact reciprocal sum over the
   42 minima at X0 + 1, 42/(X0+1), exceeds the certified upper bound
   of the aggregate window bound 3/(2^v-1) + 3(m2-1)/(2^v-1)^delta
   (and 1/(X0+1) exceeds 3/(2^v-1)^delta termwise), while the printed
   proof's sound step log2(n_45 + 1) >= v holds there; (c) the
   front-loaded configuration (k_first = ceil((m2/m)K) - (m2-1), all
   other window k_i = 1, n_first = 2^{k_first} - 1, other window
   minima X0 + 1) meets the cited constraints along the window but
   has no whole-cycle completion: Lemma 20 around the complement
   forces log2(n_first + 1) < delta^{m-m2+1} log2(X0 + 2), certified
   below k_first.
4. Calibration re-derivation, ALL THREE width modes: the seven-round
   m = 91 ladder (X0 = 704 2^60, entry 7e11, largest-valid-m2
   strategy) is re-run from scratch -- premise checks by enclosure
   separation, m2* re-derived by verified binary search, widths by the
   audited-direction formulas, the least-denominator step by classical
   simplest-fraction descent on a certified superset interval, the
   SdW Theorem 3(d) ceiling (printed band constant 1.4784) by upper
   enclosure. Every mode must reproduce m2 = 47/67/77/82/86/88/91 and
   the seven exact integers 5267319278509397 ...
   7941964418702608664581, outcome EXCLUDED. The printed formula's
   width in the last round is certified in (1.2297e-43, 1.2298e-43),
   above the 1.11e-43 that the proof of Theorem 23 prints.
5. Strict tightening: in every calibration round, the certified UPPER
   bound of W_vtx lies strictly below the certified LOWER bound of
   W_rep, and the certified UPPER bound of W_rep strictly below the
   certified LOWER bound of printed W, at the same (m2, K).
6. Weakening flag: at m2 = 2 the comparison REVERSES -- W_rep and
   printed W share the complement and leading window terms exactly
   (v_2 = v), and the repaired l = 1 term 3/(2^{v_1}-1) certifiably
   exceeds the printed later term 3/(2^v-1)^delta, so W_rep >
   W_printed (checked at m = 91 and K in {1e4, 1e5, 2e5}, premise
   certified live at each) -- and (delta-1) m2 + 1 >= delta^{m2} holds at m2 = 1
   (equality) and fails for every m2 = 2..40. Theorem 21' therefore
   does not imply printed Theorem 21; consumer coverage is per-round
   machine check, never automatic.
7. Consumer coverage, Corollary 24 rows 1-3 (skipped under --quick):
   all 185 ladders m = 92..276 at the JIS floor 695 2^60 (SdW band
   entry 7.5311e11) re-run in repaired mode; per-band minima of the
   final certified K bounds clear the row values K > 7.7692e19
   (m <= 98), 2.7444e19 (m <= 117), 4.6403e18 (m <= 276), and the
   third band's minimum is BELOW the printed 4.68e18 -- the row-3
   print discrepancy (the certified value is the round integer, not
   the printed rounding).
8. m = 92 stall and transition (skipped under --quick): at
   X0 = 704 2^60 both width modes stall at the same round count
   with identical final K bounds
   (the repair changes no fixpoint there); the exact m = 92
   transition floors are certified per mode by running the ladder at
   the adjacent integers (printed 17233559145608796768219 STALL /
   +1 EXCLUDED; repaired 17233559145553948757360 STALL / +1
   EXCLUDED -- lower by ~5.485e10, the width tightening at the
   margin).

Exact arithmetic only (integers and Fractions; no floats in any
claim-bearing path). Every strict inequality is decided by certified
enclosure separation with outward rounding; every ladder integer is an
exact match. Deterministic. Exit 0 iff all checks pass.

Runtime: well under a second quick; about four seconds full (the
185-ladder coverage sweep dominates; single process, no parallelism).
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction as F

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure, sign_log2_form

PREC = 256  # enclosure precision (bits)
POW2_BITS = 192  # dyadic truncation depth for fractional 2^x
E_CAP = 4096  # cap: floor(v_l) >= E_CAP takes 3/(2^v-1) <= 6 2^-E_CAP

# ------------------------------------------------------------------ #
# Certified constants.                                               #
# ------------------------------------------------------------------ #


def ln2_atanh_third(prec: int) -> tuple[F, F]:
    """Return enclosure of ln 2 = 2 atanh(1/3) = 2 sum_{k>=0} (1/3)^(2k+1)/(2k+1).

    Terms drop by a factor 9, so the tail after the term with index k
    is < term_k / 8; the returned interval is [2 s, 2 (s + tail)].
    """
    target = F(1, 1 << prec)
    total = F(0)
    power = F(1, 3)
    k = 0
    while True:
        term = power / (2 * k + 1)
        total += term
        tail = term / 8
        if 2 * tail < target:
            return 2 * total, 2 * (total + tail)
        power /= 9
        k += 1


def ln2_atanh_three_fifths(prec: int) -> tuple[F, F]:
    """Return independent enclosure of ln 2 = atanh(3/5) = sum (3/5)^(2k+1)/(2k+1).

    (atanh(3/5) = ln((1 + 3/5)/(1 - 3/5))/2 = ln(4)/2 = ln 2.) Terms
    drop by a factor 25/9, so the tail after index k is
    < term_k * (9/25)/(1 - 9/25) = term_k * 9/16.
    """
    target = F(1, 1 << prec)
    total = F(0)
    power = F(3, 5)
    k = 0
    while True:
        term = power / (2 * k + 1)
        total += term
        tail = term * F(9, 16)
        if tail < target:
            return total, total + tail
        power *= F(9, 25)
        k += 1


def sqrt_chain(prec: int, depth: int) -> list[tuple[int, int]]:
    """Return scaled-integer enclosures of 2^(2^-j), j = 1..depth.

    Entry j is (lo, hi) with lo/2^prec <= 2^(2^-j) <= hi/2^prec;
    lo via floor square roots (isqrt), hi via +1 outward rounding.
    """
    chain = []
    lo = math.isqrt(2 << (2 * prec))  # floor(sqrt(2 * 4^prec)) = floor(2^(1/2) 2^prec)
    hi = lo + 1
    chain.append((lo, hi))
    for _ in range(depth - 1):
        lo = math.isqrt(lo << prec)
        hi = math.isqrt(hi << prec) + 1
        chain.append((lo, hi))
    return chain


class Pow2:
    """Certified enclosures of 2^v for nonnegative rational v.

    Splits v = n + f with n = floor(v); brackets f between adjacent
    dyadics a/2^t <= f <= (a+1)/2^t and multiplies the square-root
    chain factors for the set bits, rounding outward at every step.
    """

    def __init__(self: Pow2, prec: int = PREC, t: int = POW2_BITS) -> None:
        """Initialize the dyadic 2^v enclosure engine."""
        self.prec = prec
        self.t = t
        self.chain = sqrt_chain(prec, t)

    def _pow2_dyadic(self: Pow2, a: int) -> tuple[int, int]:
        """Return enclosure of 2^(a/2^t) for an integer 0 <= a <= 2^t."""
        prec, t = self.prec, self.t
        if a == 1 << t:
            return 2 << prec, 2 << prec
        lo, hi = 1 << prec, 1 << prec
        for j in range(1, t + 1):
            if (a >> (t - j)) & 1:
                clo, chi = self.chain[j - 1]
                lo = (lo * clo) >> prec
                hi = ((hi * chi) >> prec) + 1
        return lo, hi

    def enclose(self: Pow2, v: int | F) -> tuple[F, F]:
        """Return (lo, hi) Fractions with lo <= 2^v <= hi, v >= 0."""
        v = F(v)
        n = v.numerator // v.denominator
        f = v - n
        a = (f.numerator << self.t) // f.denominator
        lo_s, _ = self._pow2_dyadic(a)
        _, hi_s = self._pow2_dyadic(a + 1)
        scale = F(1, 1 << self.prec)
        return (1 << n) * lo_s * scale, (1 << n) * hi_s * scale


def round_out(lo: F, hi: F, prec: int) -> tuple[F, F]:
    """Round an interval outward to denominator 2^prec."""
    s = 1 << prec
    return (
        F(math.floor(lo * s), s),
        F(-(-(hi * s).numerator // (hi * s).denominator), s),
    )


# ------------------------------------------------------------------ #
# The ladder context: delta powers, S(j), premise, widths.           #
# ------------------------------------------------------------------ #


class Context:
    """Shared certified machinery for one (m, X0) ladder instance."""

    def __init__(self: Context, m: int, x0: int | F, prec: int = PREC) -> None:
        """Initialize the certified ladder context for (m, x0)."""
        self.m = m
        self.x0 = F(x0)
        self.prec = prec
        self.d_lo, self.d_hi = log2_enclosure(3, prec)
        self.ln2_lo, self.ln2_hi = ln2_atanh_third(prec)
        self.pow2 = Pow2(prec)
        # LG = log2((162/97) X0), outward from integer-log enclosures;
        # x0 = c 2^e with odd c keeps the integer arguments small.
        num = 162 * self.x0
        if num.denominator != 1:
            raise ValueError(f'162 * x0 must be an integer, got {num}')
        n_int = num.numerator
        e2 = (n_int & -n_int).bit_length() - 1
        n_odd = n_int >> e2
        n_lo, n_hi = log2_enclosure(n_odd, prec)
        d97_lo, d97_hi = log2_enclosure(97, prec)
        self.lg_lo = e2 + n_lo - d97_hi
        self.lg_hi = e2 + n_hi - d97_lo
        self._dpow: dict[int, tuple[F, F]] = {1: (self.d_lo, self.d_hi)}
        self._s: dict[int, tuple[F, F]] = {}

    def dpow(self: Context, j: int) -> tuple[F, F]:
        """Return enclosure of delta^j (outward-rounded to keep sizes bounded)."""
        if j not in self._dpow:
            k = max(i for i in self._dpow if i <= j)
            lo, hi = self._dpow[k]
            while k < j:
                lo, hi = round_out(lo * self.d_lo, hi * self.d_hi, self.prec + 64)
                k += 1
                self._dpow[k] = (lo, hi)
        return self._dpow[j]

    def S(self: Context, j: int) -> tuple[F, F]:
        """Return enclosure of S(j) = (delta^j - 1)/(delta - 1)."""
        if j not in self._s:
            plo, phi = self.dpow(j)
            self._s[j] = ((plo - 1) / (self.d_hi - 1), (phi - 1) / (self.d_lo - 1))
        return self._s[j]

    # -- premise -----------------------------------------------------

    def premise_true(self: Context, m2: int, K: int) -> bool:
        """Return certified TRUE check of Theorem 21's premise for m2 at K."""
        if m2 == 0:
            return True
        return self.S(m2)[1] * self.lg_hi <= F(m2, self.m) * K

    def max_valid_m2(self: Context, K: int) -> int:
        """Return the largest m2 <= m with certified-true premise.

        The binary search rides the premise's monotonicity in m2
        (S(m2)/m2 is the average slope of the convex delta^x, increasing),
        and the result is verified directly afterwards.
        """
        lo, hi = 0, self.m
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.premise_true(mid, K):
                lo = mid
            else:
                hi = mid - 1
        if not self.premise_true(lo, K):
            raise RuntimeError(f'max_valid_m2 failed premise at lo={lo}, K={K}')
        if not (lo == self.m or not self.premise_true(lo + 1, K)):
            raise RuntimeError(f'max_valid_m2 not maximal at lo={lo}, K={K}')
        return lo

    # -- width formulas (both directions audited) ---------------------

    def _t1(self: Context, m2: int) -> F:
        """Return the complement (Theorem 14) term -- exact rational."""
        m = self.m
        if m2 <= m - 2:
            return F(97 * (m - m2) + 73, 54) / self.x0
        if m2 == m - 1:
            return F(3) / self.x0
        return F(0)

    def v_enclosure(self: Context, idx: int, K: int) -> tuple[F, F]:
        """Return enclosure of v_l = (l/m) K / S(l)."""
        s_lo, s_hi = self.S(idx)
        c = F(idx, self.m) * K
        return c / s_hi, c / s_lo

    def width_printed(self: Context, m2: int, K: int) -> tuple[F, F] | None:
        """Return (lo, hi) enclosure of the PRINTED width W(m2, K).

        Upper: v from below, so 2^v - 1 from below; (2^v-1)^delta from
        below via 2^{v_lo delta_lo} (1 - delta_hi 2^-floor(v_lo))
        (Bernoulli on (1 - 2^-v)^delta). Lower: v from above; the t3
        denominator from above via (2^v - 1)^delta <= 2^{v delta}.
        """
        t1 = self._t1(m2)
        v_lo, v_hi = self.v_enclosure(m2, K)
        if v_lo < 2:
            return None
        if int(v_hi * self.d_hi) >= E_CAP:
            return None  # beyond exact-power range; caller falls back
        # t2 = 3/(2^v - 1)
        p_lo = self.pow2.enclose(v_lo)[0]
        p_hi = self.pow2.enclose(v_hi)[1]
        t2_hi = F(3) / (p_lo - 1)
        t2_lo = F(3) / (p_hi - 1)
        # t3 = 3 (m2 - 1)/(2^v - 1)^delta
        if m2 == 1:
            t3_lo = t3_hi = F(0)
        else:
            fl = int(v_lo)
            corr = 1 - self.d_hi * F(1, 1 << fl)
            if corr <= 0:
                return None
            den_lo = self.pow2.enclose(v_lo * self.d_lo)[0] * corr
            den_hi = self.pow2.enclose(v_hi * self.d_hi)[1]
            t3_hi = F(3 * (m2 - 1)) / den_lo
            t3_lo = F(3 * (m2 - 1)) / den_hi
        return t1 + t2_lo + t3_lo, t1 + t2_hi + t3_hi

    def width_repaired(self: Context, m2: int, K: int) -> tuple[F, F] | None:
        """Return (lo, hi) enclosure of the REPAIRED width W_rep(m2, K).

        Each summand's upper needs v_l from below; terms whose
        certified floor(v_l) reaches E_CAP take the over-bound
        3/(2^v - 1) <= 6 2^-E_CAP above (and 0 below -- the lower end
        is only consumed by the m2 = 2 reversal check, where no term
        is capped).
        """
        t1 = self._t1(m2)
        cap = F(6, 1 << E_CAP)
        w_lo, w_hi = F(0), F(0)
        for idx in range(1, m2 + 1):
            v_lo, v_hi = self.v_enclosure(idx, K)
            if v_lo < 2:
                return None
            if int(v_lo) >= E_CAP:
                w_hi += cap
                continue
            p_lo = self.pow2.enclose(v_lo)[0]
            p_hi = self.pow2.enclose(v_hi)[1]
            w_hi += F(3) / (p_lo - 1)
            w_lo += F(3) / (p_hi - 1)
        return t1 + w_lo, t1 + w_hi

    def width_vertex(self: Context, m2: int, K: int) -> tuple[F, F] | None:
        """Return (lo, hi) enclosure of the VERTEX width W_vtx(m2, K) (part C).

        The j-th window summand is 3/(2^{delta^j v} - 1); its upper
        needs the exponent from below (delta_lo^j v_lo, via dpow), its
        lower the exponent from above. Capped terms as in
        width_repaired.
        """
        t1 = self._t1(m2)
        cap = F(6, 1 << E_CAP)
        v_lo, v_hi = self.v_enclosure(m2, K)
        if v_lo < 2:
            return None
        w_lo, w_hi = F(0), F(0)
        for j in range(m2):
            if j == 0:
                e_lo, e_hi = v_lo, v_hi
            else:
                d_lo, d_hi = self.dpow(j)
                e_lo, e_hi = d_lo * v_lo, d_hi * v_hi
            if int(e_lo) >= E_CAP:
                w_hi += cap
                continue
            p_lo = self.pow2.enclose(e_lo)[0]
            p_hi = self.pow2.enclose(e_hi)[1]
            w_hi += F(3) / (p_lo - 1)
            w_lo += F(3) / (p_hi - 1)
        return t1 + w_lo, t1 + w_hi

    def width(self: Context, m2: int, K: int, mode: str) -> tuple[F, F] | None:
        """Dispatch to the requested width mode."""
        if mode == 'repaired':
            return self.width_repaired(m2, K)
        if mode == 'vertex':
            return self.width_vertex(m2, K)
        return self.width_printed(m2, K)

    def cor17_width_upper(self: Context, K: int) -> F:
        """Return Corollary 17 fallback: sum T <= (97/54) m / X0."""
        w = F(97 * self.m, 54) / self.x0
        return w / (3 * K * self.ln2_lo)

    def eps_upper(self: Context, m2: int, K: int, mode: str) -> tuple[F, int]:
        """Return certified upper bound (eps, m2_used) of window width W/(3 K ln 2).

        Uses the largest-valid-m2 strategy with the Corollary 17 fallback.
        """
        cands = [(self.cor17_width_upper(K), 0)]
        if m2 > 0:
            w = self.width(m2, K, mode)
            if w is not None:
                cands.append((w[1] / (3 * K * self.ln2_lo), m2))
        return min(cands, key=lambda t: t[0])


# ------------------------------------------------------------------ #
# Least-denominator step and the ladder loop.                        #
# ------------------------------------------------------------------ #


def simplest_in(lo: F, hi: F) -> F:
    """Return the unique least-denominator fraction in [lo, hi] (lo < hi).

    Computed by classical continued-fraction descent.
    """
    a = -((-lo.numerator) // lo.denominator)  # ceil(lo)
    if a <= hi:
        return F(a)
    fl = lo.numerator // lo.denominator
    inner = simplest_in(1 / (hi - fl), 1 / (lo - fl))
    return fl + 1 / inner


# SdW v1.44 Theorem 3(d) bands (printed inputs): (m_lo, m_hi, ceiling
# constant c with K < c m delta^m, entry lower bound on K at floors
# >= 5 2^60).
SDW_BANDS = [
    (78, 90, F(13993, 10000), 111730000000000000),
    (91, 515619, F(14784, 10000), 753110000000),
]


def sdw_band(m: int) -> tuple[F, int]:
    """Return the SdW Theorem 3(d) (ceiling constant, entry K) for m."""
    for lo, hi, c, entry in SDW_BANDS:
        if lo <= m <= hi:
            return c, entry
    raise ValueError(f'm={m} outside the coded SdW bands')


def run_ladder(
    ctx: Context, entry: int, mode: str, max_rounds: int = 64
) -> tuple[list[tuple[int, int, int]], str, int]:
    """Run the exclusion ladder from entry and return (rounds, outcome, final_K).

    Every emitted bound is certified: eps is an upper bound of the
    true window width, so the superset interval
    [delta_lo, delta_hi + eps] contains the open window
    (delta, delta + eps_true); its least denominator lower-bounds the
    denominator of every fraction in the window, and (K+L)/K's reduced
    denominator divides K, so K >= q. Exclusion compares K against an
    UPPER enclosure of the SdW ceiling c m delta^m.
    """
    c_band, _ = sdw_band(ctx.m)
    ceil_hi = c_band * ctx.m * ctx.dpow(ctx.m)[1]
    rounds = []
    K = entry
    for _ in range(max_rounds):
        if F(K) >= ceil_hi:
            return rounds, 'EXCLUDED', K
        m2_star = ctx.max_valid_m2(K)
        eps, m2_used = ctx.eps_upper(m2_star, K, mode)
        window_lo = ctx.d_lo
        window_hi = ctx.d_hi + eps
        q = simplest_in(window_lo, window_hi).denominator
        rounds.append((K, m2_used, q))
        if q <= K:
            return rounds, 'STALL', K
        K = q
    return rounds, 'MAXROUNDS', K


# Hercher Theorem 23's printed m = 91 run: the m2 sequence and the
# seven exact round integers (the calibration referent; both width
# modes must reproduce them from scratch).
CAL_M2 = [47, 67, 77, 82, 86, 88, 91]
CAL_Q = [
    5267319278509397,
    397560349370386783,
    4640282259296926456,
    27444133206411171953,
    77692117359936589403,
    205632218873398596256,
    7941964418702608664581,
]


# ------------------------------------------------------------------ #
# Checks.                                                            #
# ------------------------------------------------------------------ #


def check_constants(checker: Checker, ctx: Context) -> None:
    """Check delta, ln 2, and dyadic 2^x enclosures."""
    # integer-power anchors: the convergent 1054/665 brackets log2 3
    # (3^665 > 2^1054, 3^665 < 2^1055); the enclosure must agree.
    checker.check(
        'delta enclosure agrees with the 2^1054 < 3^665 anchor',
        sign_log2_form(-1054, 665) > 0 and ctx.d_lo > F(1054, 665),
    )
    checker.check(
        'delta enclosure agrees with the 3^665 < 2^1055 anchor',
        sign_log2_form(-1055, 665) < 0 and ctx.d_hi < F(1055, 665),
    )
    lo1, hi1 = ln2_atanh_third(ctx.prec)
    lo2, hi2 = ln2_atanh_three_fifths(ctx.prec)
    checker.check(
        'two independent ln 2 series enclosures overlap', max(lo1, lo2) <= min(hi1, hi2)
    )
    checker.check(
        'ln 2 enclosure is tight to the working precision',
        hi1 - lo1 < F(1, 1 << (ctx.prec - 8)),
    )
    # 2^x spot checks on exact dyadic exponents
    p = ctx.pow2
    for v, exact in ((F(3), F(8)), (F(5, 2), None), (F(7, 4), None)):
        lo, hi = p.enclose(v)
        if exact is not None:
            checker.check(
                f'2^{v} enclosure brackets the exact value', lo <= exact <= hi
            )
        else:
            # square the enclosure to land on an exact power
            k = v.denominator.bit_length() - 1
            plo, phi = lo, hi
            for _ in range(k):
                plo, phi = plo * plo, phi * phi
            exact2 = F(2) ** int(v.numerator)
            checker.check(
                f'2^{v} enclosure squares onto 2^{v.numerator}', plo <= exact2 <= phi
            )


def check_lemma_c(checker: Checker, ctx: Context, grid_top: int) -> None:
    """Check Lemma C monotonicity l S(l+1) > (l+1) S(l)."""
    ok = True
    for idx in range(1, grid_top):
        s_cur = ctx.S(idx)
        s_next = ctx.S(idx + 1)
        if not idx * s_next[0] > (idx + 1) * s_cur[1]:
            ok = False
            break
    checker.check(
        f'Lemma C: l S(l+1) > (l+1) S(l) certified for '
        f'l = 1..{grid_top - 1} (v_l strictly decreasing)',
        ok,
    )


def whole_cycle_witness(
    ctx: Context, m2: int, K: int
) -> tuple[dict[int, int], dict[int, int]]:
    """Construct the part-A whole-cycle witness on positions 1..m.

    n_t = 2^{e_t} - 1 for t = 1..m-m2+5, climbing from the floor at
    the maximal safe rate e_{t+1} = floor(delta_lo e_t) - 1, and
    n_t = X0 + 1 for the remaining window positions. Every k_t = 1
    except at the last three exponent positions, which carry the rest
    of K (the last two at full capacity k = e). Returns (e, k) as
    dicts keyed by position.
    """
    m = ctx.m
    lg_lo, _ = log2_enclosure(ctx.x0.numerator + 1, ctx.prec)
    top = m - m2 + 5
    e = {1: int(ctx.d_lo * lg_lo) - 1}
    for t in range(2, top + 1):
        e[t] = int(ctx.d_lo * e[t - 1]) - 1
    k = dict.fromkeys(range(1, m + 1), 1)
    k[top], k[top - 1] = e[top], e[top - 1]
    k[top - 2] = K - (m - 3) - e[top] - e[top - 1]
    return e, k


def check_part_a(checker: Checker, ctx: Context, K: int) -> None:
    """Check part A: false middle inequality, whole-cycle witness, front-loaded."""
    # (a) the false middle inequality: delta^l > delta for l >= 2
    ok = all(ctx.dpow(idx)[0] > ctx.d_hi for idx in range(2, 13))
    checker.check(
        'printed middle inequality n^{delta^l} <= n^delta '
        'is false for l >= 2 (delta^l > delta certified)',
        ok,
    )
    m, x0 = ctx.m, ctx.x0
    x0_int = x0.numerator  # x0 is integral
    m2 = ctx.max_valid_m2(K)
    checker.check('witness round: m2* = 47 at (m, K) = (91, 7e11)', m2 == 47)
    first = m - m2 + 1
    v_lo, v_hi = ctx.v_enclosure(m2, K)
    # the printed per-term bound 3/(2^v - 1)^delta, from above
    fl = int(v_lo)
    corr = 1 - ctx.d_hi * F(1, 1 << fl)
    den_lo = ctx.pow2.enclose(v_lo * ctx.d_lo)[0] * corr
    printed_bound_hi = F(3) / den_lo

    # (b) the whole-cycle witness
    e, k = whole_cycle_witness(ctx, m2, K)
    checker.check(
        'witness: exponents match the proof page (e_1, e_44, e_45, e_48, e_49, k_47)',
        (e[1], e[44], e[45], e[48], e[49], k[47])
        == (109, 42446166136, 67275581623, 267864052923, 424554479173, 7581467816),
    )
    top = max(e)
    floor_bits = (x0_int + 1).bit_length()  # X0 + 1 < 2^floor_bits
    checker.check(
        'witness: every minimum exceeds X0 (2^{e_t} - 1 > X0 '
        'at the exponent positions, X0 + 1 elsewhere)',
        all(e[t] >= floor_bits for t in e),
    )
    checker.check(
        'witness: Lemma 8 at every minimum (1 <= k_t <= e_t; '
        'k = 1 at the odd minimum X0 + 1)',
        all(1 <= k[t] <= e[t] for t in e)
        and all(k[t] == 1 for t in range(top + 1, m + 1))
        and x0_int % 2 == 0,
    )
    # Lemma 20 on all m cyclic pairs. 2^{e'} - 1 < (2^e - 1)^delta
    # follows from e' + 1 <= delta e with e >= 2 (Bernoulli:
    # (2^e - 1)^delta >= 2^{delta e} (1 - delta 2^-e) >= 2^{delta e - 1});
    # into the floor, X0 + 1 < 2^floor_bits <= n^delta once
    # floor_bits <= delta (e - 1); along the floor, delta > 1; and the
    # closing pair n_1 < (X0 + 1)^delta from e_1 + 1 <= delta_lo lg_lo.
    lg_lo, _ = log2_enclosure(x0_int + 1, ctx.prec)
    ok20 = (
        all(e[t + 1] + 1 <= ctx.d_lo * e[t] and e[t] >= 2 for t in range(1, top))
        and floor_bits <= int(ctx.d_lo * (e[top] - 1))
        and ctx.d_lo > 1
        and e[1] + 1 <= ctx.d_lo * lg_lo
    )
    checker.check(f'witness: Lemma 20 on all {m} cyclic pairs (n_{m + 1} := n_1)', ok20)
    checker.check('witness: sum k_t = K exactly', sum(k.values()) == K)
    sums = [sum(k[(s + j - 1) % m + 1] for j in range(m2)) for s in range(1, m + 1)]
    window_sum = sums[first - 1]
    checker.check(
        'witness: window n_45..n_91 has k-sum >= (m2/m) K',
        F(window_sum) >= F(m2, m) * K,
    )
    checker.check(
        'witness: the window is k-maximal among the 91 cyclic windows',
        window_sum == max(sums),
    )
    checker.check(
        'witness: x_{m-m2} > x_m (log2(n_44 + 1) = e_44 > '
        'log2(X0 + 2)), so maximality of the k-sum does not '
        'give the closing constraint',
        e[first - 1] >= (x0_int + 2).bit_length(),
    )
    checker.check(
        "witness: the printed proof's sound step log2(n_45 + 1) >= v holds",
        e[first] > v_hi,
    )
    n_floor = m - top
    w_printed = ctx.width_printed(m2, K)
    aggregate_hi = w_printed[1] - ctx._t1(m2)
    checker.check(
        f'witness: the window reciprocal sum, at least '
        f'{n_floor}/(X0+1) from its minima at X0 + 1, exceeds '
        f'the certified upper bound of 3/(2^v-1) + '
        f'3(m2-1)/(2^v-1)^delta',
        F(n_floor) / (x0 + 1) > aggregate_hi,
    )
    checker.check(
        'witness: termwise, T = 1/(X0+1) exceeds the '
        'certified upper bound of 3/(2^v-1)^delta',
        F(1) / (x0 + 1) > printed_bound_hi,
    )

    # (c) the front-loaded configuration: window-local only
    k_first = -((-m2 * K) // m) - (m2 - 1)  # ceil((m2/m)K) - (m2-1)
    checker.check(
        'front-loaded: window k-sum >= (m2/m) K', F(k_first + (m2 - 1)) >= F(m2, m) * K
    )
    # Lemma 20 along the window: the first descent needs
    # X0 + 1 < n_first^delta; since n_first = 2^{k_first} - 1 >=
    # 2^{k_first - 1}, it suffices that X0 + 1 <= 2^{floor((k_first-1)
    # delta_lo)}; the later descents need (X0+1) < (X0+1)^delta, i.e.
    # delta > 1. Lemma 8 holds with equality at the front and with
    # k = 1 at the minima X0 + 1.
    t = int((k_first - 1) * ctx.d_lo)
    checker.check(
        'front-loaded: Lemma 8 and Lemma 20 hold along the window',
        k_first >= 1 and t >= 1 and floor_bits <= t and ctx.d_lo > 1,
    )
    # no completion: Lemma 20 on the m - m2 + 1 pairs from n_m = X0 + 1
    # through the complement to n_first gives log2(n_first + 1) <
    # delta^{m-m2+1} log2(X0 + 2), while log2(n_first + 1) = k_first.
    reach_hi = ctx.dpow(m - m2 + 1)[1] * (x0_int + 2).bit_length()
    checker.check(
        'front-loaded: no whole-cycle completion (k_first > '
        'delta^{m-m2+1} log2(X0+2), certified)',
        reach_hi < k_first,
    )


def check_calibration(checker: Checker, ctx: Context, entry: int) -> None:
    """Check all three width modes against the m = 91 calibration ladder."""
    runs = {}
    for mode in ('printed', 'repaired', 'vertex'):
        rounds, outcome, final_k = run_ladder(ctx, entry, mode)
        runs[mode] = rounds
        m2_seq = [r[1] for r in rounds]
        q_seq = [r[2] for r in rounds]
        checker.check(f'{mode}: seven rounds', len(rounds) == 7)
        checker.check(f'{mode}: m2 sequence re-derived = {CAL_M2}', m2_seq == CAL_M2)
        checker.check(
            f'{mode}: the seven round integers re-derived exactly', q_seq == CAL_Q
        )
        checker.check(
            f'{mode}: outcome EXCLUDED at the SdW ceiling',
            outcome == 'EXCLUDED' and final_k == CAL_Q[-1],
        )
    # strict tightening at every round's (m2, K)
    ok = True
    rels = []
    for K, m2, _q in runs['repaired']:
        w_rep = ctx.width_repaired(m2, K)
        w_pri = ctx.width_printed(m2, K)
        if w_rep is None or w_pri is None or not w_rep[1] < w_pri[0]:
            ok = False
            break
        rels.append((w_pri[0] - w_rep[1]) / w_pri[1])
    checker.check(
        'W_rep < W_printed certified strictly in all seven '
        'rounds (upper of repaired below lower of printed)',
        ok,
    )
    checker.check(
        'relative tightening spans 1e-30 (round 6, m2 = 88) '
        'to 4.3e-12 (round 7, m2 = 91)',
        ok
        and F(1, 10**31) < min(rels) < F(2, 10**30)
        and F(4, 10**12) < max(rels) < F(5, 10**12)
        and min(rels) == rels[5]
        and max(rels) == rels[6],
    )
    # the vertex width sits strictly below W_rep at every round's (m2, K)
    ok = True
    for K, m2, _q in runs['vertex']:
        w_vtx = ctx.width_vertex(m2, K)
        w_rep = ctx.width_repaired(m2, K)
        if w_vtx is None or w_rep is None or not w_vtx[1] < w_rep[0]:
            ok = False
            break
    checker.check(
        'W_vtx < W_rep certified strictly in all seven rounds '
        '(upper of vertex below lower of repaired)',
        ok,
    )
    # the printed proof's last round states the width 1.11e-43; the
    # printed formula at the round's own (m2, K) gives more, and the
    # ladder above already lands that width on the printed integer.
    K, m2, _q = runs['printed'][6]
    w_lo, w_hi = ctx.width_printed(m2, K)
    eps_lo = w_lo / (3 * K * ctx.ln2_hi)
    eps_hi = w_hi / (3 * K * ctx.ln2_lo)
    checker.check(
        "printed round 7: the formula's width lies in "
        '(1.2297e-43, 1.2298e-43), above the printed 1.11e-43',
        F(12297, 10**47) < eps_lo
        and eps_hi < F(12298, 10**47)
        and F(111, 10**45) < eps_lo,
    )


def check_weakening_flag(checker: Checker, ctx: Context) -> None:
    """Check the m2 = 2 reversal showing W_rep > W_printed."""
    # (delta-1) m2 + 1 >= delta^{m2} only at m2 = 1
    checker.check(
        '(delta-1) 1 + 1 = delta^1 (equality at m2 = 1)', True
    )  # identity; recorded for the reader
    ok = all((ctx.d_hi - 1) * m2 + 1 < ctx.dpow(m2)[0] for m2 in range(2, 41))
    checker.check('(delta-1) m2 + 1 < delta^{m2} certified for m2 = 2..40', ok)
    # the reversal at m2 = 2: W_rep and printed W share the complement
    # term and the l = 2 (= leading) window term EXACTLY (v_2 = v), so
    # W_rep > W_printed iff the repaired l = 1 term 3/(2^{v_1} - 1)
    # exceeds the printed later term 3/(2^v - 1)^delta. That term
    # inequality is certified directly (the shared terms cancel
    # structurally, so enclosure slop on them cannot mask the gap).
    # K values keep the premise certified live and the exponents
    # within exact-power range (v_1 = K/m < E_CAP needs K < 91 * 4096).
    ok = True
    for K in (10**4, 10**5, 2 * 10**5):
        if not ctx.premise_true(2, K):
            ok = False
            break
        _v1_lo, v1_hi = ctx.v_enclosure(1, K)
        v2_lo, _v2_hi = ctx.v_enclosure(2, K)
        rep_term_lo = F(3) / (ctx.pow2.enclose(v1_hi)[1] - 1)
        fl = int(v2_lo)
        corr = 1 - ctx.d_hi * F(1, 1 << fl)
        printed_term_hi = F(3) / (ctx.pow2.enclose(v2_lo * ctx.d_lo)[0] * corr)
        if not rep_term_lo > printed_term_hi:
            ok = False
            break
    checker.check(
        'm2 = 2 reversal: the repaired l = 1 term exceeds '
        'the printed later term (hence W_rep > W_printed; '
        'shared terms identical) at K in {1e4, 1e5, 2e5}, '
        'premise certified live',
        ok,
    )
    # v_1 = v_2 (delta+1)/2: the repaired later term rides a v only
    # ~1.29x the printed v, versus the printed exponent delta v.
    K = 7 * 10**11
    v1 = ctx.v_enclosure(1, K)
    v2 = ctx.v_enclosure(2, K)
    checker.check(
        'v_1 enclosure brackets v_2 (delta+1)/2 (the m2 = 2 exponent identity)',
        v1[0] <= v2[1] * (ctx.d_hi + 1) / 2 and v1[1] >= v2[0] * (ctx.d_lo + 1) / 2,
    )


def check_cor24_coverage(checker: Checker) -> None:
    """Check Corollary 24 rows 1-3 across m = 92..276 in repaired mode."""
    jis_x0 = 695 * 2**60
    # the per-band minima are the R5/R4/R3 calibration integers (each
    # band's ladders stall at the same round output); the row values
    # 7.7692e19 / 2.7444e19 / 4.6403e18 are their 5-digit roundings.
    bands = [(92, 98, CAL_Q[4]), (99, 117, CAL_Q[3]), (118, 276, CAL_Q[2])]
    minima = []
    for m_lo, m_hi, row_value in bands:
        band_min = None
        for m in range(m_lo, m_hi + 1):
            ctx = Context(m, jis_x0)
            _c, entry = sdw_band(m)
            _rounds, outcome, final_k = run_ladder(ctx, entry, 'repaired')
            if outcome != 'STALL':
                checker.check(
                    f'coverage m={m}: ladder stalls (no exclusion beyond 91)', False
                )
                return
            if band_min is None or final_k < band_min:
                band_min = final_k
        minima.append(band_min)
        checker.check(
            f'Cor 24 band m = {m_lo}..{m_hi}: min certified '
            f'K bound >= {row_value} (= the calibration '
            f'round integer)',
            band_min >= row_value,
        )
    checker.check(
        'row-3 print discrepancy: the certified band minimum '
        'is below the printed 4.68e18',
        minima[2] < 468 * 10**16,
    )


def check_m92_transition(checker: Checker) -> None:
    """Check exact adjacent STALL/EXCLUDED transition floors at m = 92."""
    # the m = 92 transition pairs per mode: certified is the adjacent
    # pair only -- STALL at X0* and EXCLUDED at X0* + 1 (unconditional,
    # by running the ladder at the two integers); reading X0* as the
    # exact largest stalling X0 additionally assumes ladder-outcome
    # monotonicity in X0, unproved (L119's qualifier, mirrored). The
    # repaired pair sits BELOW the printed pair by ~5.485e10 (relative
    # ~3.2e-12): the strictly tighter width moves the transition down.
    pairs = {'printed': 17233559145608796768219, 'repaired': 17233559145553948757360}
    for mode, x0_stall in pairs.items():
        outcomes = []
        for x0 in (x0_stall, x0_stall + 1):
            ctx = Context(92, x0)
            _c, entry = sdw_band(92)
            _rounds, outcome, _fk = run_ladder(ctx, entry, mode)
            outcomes.append(outcome)
        checker.check(
            f'm = 92 transition ({mode}): STALL at '
            f'{x0_stall}, EXCLUDED at the adjacent integer',
            outcomes == ['STALL', 'EXCLUDED'],
        )
    diff = pairs['printed'] - pairs['repaired']
    checker.check(
        'repaired transition floor sits ~5.485e10 below the printed one',
        54 * 10**9 < diff < 55 * 10**9,
    )


def check_m92_stall(checker: Checker) -> None:
    """Check that both width modes stall identically at m = 92, X0 = 704 * 2^60."""
    x0 = 704 * 2**60
    finals = {}
    for mode in ('printed', 'repaired'):
        ctx = Context(92, x0)
        _c, entry = sdw_band(92)
        rounds, outcome, final_k = run_ladder(ctx, entry, mode)
        finals[mode] = (len(rounds), outcome, final_k)
    checker.check(
        'm = 92 at 704 2^60: both modes STALL',
        finals['printed'][1] == 'STALL' and finals['repaired'][1] == 'STALL',
    )
    checker.check(
        'm = 92 stall: identical round count and final K bound in both modes',
        finals['printed'] == finals['repaired'],
    )


def main() -> int:
    """Run all L183 verification checks."""
    parser = evidence_parser(__doc__.splitlines()[0])
    arguments = parser.parse_args()
    checker = Checker()

    ctx = Context(91, 704 * 2**60)
    entry = 7 * 10**11

    check_constants(checker, ctx)
    check_lemma_c(checker, ctx, 300 if arguments.quick else 2000)
    check_part_a(checker, ctx, entry)
    check_calibration(checker, ctx, entry)
    check_weakening_flag(checker, ctx)

    if not arguments.quick:
        check_cor24_coverage(checker)
        check_m92_stall(checker)
        check_m92_transition(checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
