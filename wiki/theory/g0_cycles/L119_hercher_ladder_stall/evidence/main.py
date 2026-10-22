#!/usr/bin/env python3
"""Evidence for L119 (Hercher ladder stall).

Re-runs the Hercher Theorem-21 + Lemma-22 per-m exclusion ladder in
exact rational arithmetic (int/Fraction only; certified atanh-series
enclosures for ln 2 and ln 3; every rounding outward; no floats in
claim-bearing paths) and checks every constant of the claim:

 1. constants: certified enclosures of ln 2 and delta = log_2 3, the
    certified interval continued fraction of delta with the printed
    prefix, and the Stern-Brocot simplest-fraction walk verified
    against brute force;
 2. calibration gate: Hercher's seven printed Theorem-23 rounds at
    Hercher's own floor reproduce exactly (m2 sequence and exact integer
    thresholds), with floor and typo sensitivities bit-identical;
 3. stall-mode gate: the Thm-21-attributed Cor-24 rows (m <= 98,
    m <= 117) reproduce as exact per-m fixpoints;
 4. the main negative: at X_0 = 2^71 - 1 (identically 2^71) the
    m = 92 ladder stalls at K >= q' = 205632218873398596256 with the
    printed trace, below the certified ceiling enclosure
    [3.4302597e20, 3.4302598e20] (factor in (1.668, 1.669));
 5. the strategy-independent stall certificate at 2^71-1 .. 2^73-1
    (m2 = 92 premise fails at all B <= q'; eps_min > p'/q' - delta,
    margin > 4.75) and the rung anatomy (q' = q_43; the next rung is
    the SEMICONVERGENT q_43 + q_44 = 7941964418702608664581, not a
    convergent; q_45 = 31150961018190238869556);
 6. the linear form at the rung pair: Lambda(q') = p' ln 2 - q' ln 3
    in [8.900755224e-23, 8.900755225e-23] (the ratio/linear-form
    distinction of the claim's corrigendum note);
 7. by-product rows: exact fixpoints for m <= 100/124/186/669 and
    the m = 670 drop;
 8. floor pricing: stalls at 2^72-1 and 2^73-1 (certified), the
    sharp still-outward 2^74-1 EXCLUSION (q'-round width enclosure
    below the rung distance, two-sided), the 2^75-1 exclusion via
    the m2 = 90 path -- clearing threshold exactly (2^73-1, 2^74-1];
 9. the [HJ] Cor 24 line-3 defective-print certificate (4.68e18
    unreachable at the [HJ] floor; the true rung 4640282259296926456);
10. Cor 19 never beats the Thm-21 width in any round of any run.

The default runs checks 1-10 (68 checks), about 3-5 s: it adds to
    checks 1-9 the one-bit floor brackets m = 92..100 (first-clear
    exponents 74, 75, 75, 76, 76, 76, 76, 76, 76) and the transition
    pair at adjacent integers 17233559145608796768219 / ...220
    (printed-Thm-21 widths, method-true two-sided at both
    endpoints). --quick runs checks 1-9 (56 checks), about 1-2 s,
    reduced coverage. --full is accepted and runs the default.

Exit 0 = all checks pass.
"""

import argparse
import sys
from fractions import Fraction as F


def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)


sys.set_int_max_str_digits(0)

# ------ certified enclosures (exact rationals, outward)

GRID = 10**160  # outward snap grid for enclosure endpoints


def snap(lo, hi):
    """Round an enclosure outward onto the 1/GRID grid."""
    lo2 = F(lo.numerator * GRID // lo.denominator, GRID)
    hi2 = F(-((-hi.numerator * GRID) // hi.denominator), GRID)
    require(lo2 <= lo <= hi <= hi2, 'snap: lo2 <= lo <= hi <= hi2 fails')
    return lo2, hi2


def atanh_enclosure(x, terms=200):
    """[lo, hi] for atanh(x), |x| < 1/2 rational; geometric tail bound."""
    if x < 0:
        lo, hi = atanh_enclosure(-x, terms)
        return -hi, -lo
    if x == 0:
        return F(0), F(0)
    require(0 < x < F(1, 2), 'atanh_enclosure: 0 < x < F(1, 2) fails')
    s = F(0)
    xp = x
    x2 = x * x
    for j in range(terms):
        s += xp / (2 * j + 1)
        xp *= x2
    tail = xp / ((2 * terms + 1) * (1 - x2))
    return snap(s, s + tail)


class Consts:
    """Certified ln2, ln3, delta enclosures and the interval CF of delta."""

    def __init__(self, cf_terms=60):
        a13 = atanh_enclosure(F(1, 3))            # ln 2 = 2 atanh(1/3)
        self.ln2 = snap(2 * a13[0], 2 * a13[1])
        a15 = atanh_enclosure(F(1, 5))            # ln(3/2) = 2 atanh(1/5)
        self.ln3 = snap(self.ln2[0] + 2 * a15[0], self.ln2[1] + 2 * a15[1])
        self.delta = snap(self.ln3[0] / self.ln2[1], self.ln3[1] / self.ln2[0])
        require(
            self.delta[1] - self.delta[0] < F(1, 10**140),
            'Consts.__init__: self.delta[1] - self.delta[0] < F(1, 10**140) fails',
        )
        self.cf, self.q = interval_cf(self.delta, cf_terms)

    def ln_of_rational(self, c):
        """[lo, hi] for ln(c), c > 0 rational, via mantissa atanh."""
        lo2, hi2 = self.ln2
        k = 0
        m = F(c)
        while m > F(4, 3):
            m /= 2
            k += 1
        while m < F(2, 3):
            m *= 2
            k -= 1
        alo, ahi = atanh_enclosure((m - 1) / (m + 1))
        if k >= 0:
            return snap(k * lo2 + 2 * alo, k * hi2 + 2 * ahi)
        return snap(k * hi2 + 2 * alo, k * lo2 + 2 * ahi)

    def premise_P(self, x0):
        """[lo, hi] for log_2((162/97) X_0)."""
        lnc = self.ln_of_rational(F(162, 97) * x0)
        return snap(lnc[0] / self.ln2[1], lnc[1] / self.ln2[0])


def interval_cf(iv, n):
    """Certified CF terms of the real enclosed by iv; also convergent
    denominators q[k] of the certified shared prefix."""
    lo, hi = iv
    terms, q = [], []
    qm2, qm1 = 1, 0
    for _ in range(n):
        flo = lo.numerator // lo.denominator
        fhi = hi.numerator // hi.denominator
        if flo != fhi:
            break
        terms.append(flo)
        qk = flo * qm1 + qm2
        q.append(qk)
        qm2, qm1 = qm1, qk
        lo, hi = lo - flo, hi - flo
        if lo <= 0 or hi <= 0:
            break
        lo, hi = 1 / hi, 1 / lo
    return terms, q


# ------ two-sided 2^v enclosures for rational v (sharp mode)

_POW2_BITS = 96          # dyadic exponent resolution
_POW2_WORK = 320         # working precision bits
_SQRT_CHAIN = None       # (lo_chain, hi_chain) of 2^(1/2^k) scaled by 2^WORK


def _isqrt_ceil(n):
    from math import isqrt
    r = isqrt(n)
    return r if r * r == n else r + 1


def _sqrt_chain():
    """Directed-rounding chain c_k ~ 2^(1/2^k) * 2^WORK, k = 1.._POW2_BITS."""
    global _SQRT_CHAIN
    if _SQRT_CHAIN is None:
        from math import isqrt
        w = _POW2_WORK
        los, his = [], []
        lo = hi = 2 << w                      # 2 * 2^w, exponent 1/2^0
        for _ in range(_POW2_BITS):
            lo = isqrt(lo << w)
            hi = _isqrt_ceil(hi << w)
            los.append(lo)
            his.append(hi)
        _SQRT_CHAIN = (los, his)
    return _SQRT_CHAIN


def pow2_lo(v):
    """Fraction lower bound for 2^v, v a Fraction (any sign)."""
    n = v.numerator // v.denominator
    f = v - n                                  # 0 <= f < 1
    j = (f.numerator << _POW2_BITS) // f.denominator
    los, _ = _sqrt_chain()
    w = _POW2_WORK
    acc = 1 << w
    for i in range(_POW2_BITS):                # bit i of j <-> exponent 2^(i-BITS)
        if (j >> (_POW2_BITS - 1 - i)) & 1:
            acc = (acc * los[i]) >> w
    return F(acc, 1 << w) * F(2) ** n


def pow2_hi(v):
    """Fraction upper bound for 2^v, v a Fraction (any sign)."""
    n = v.numerator // v.denominator
    f = v - n
    j = (f.numerator << _POW2_BITS) // f.denominator + 1   # f <= (j)/2^BITS
    _, his = _sqrt_chain()
    w = _POW2_WORK
    acc = 1 << w
    for i in range(_POW2_BITS):
        if (j >> (_POW2_BITS - 1 - i)) & 1:
            acc = -((-acc * his[i]) >> w)
    if j >> _POW2_BITS:                        # carried past 1: extra factor 2
        acc *= 2
    return F(acc, 1 << w) * F(2) ** n


# ------ least denominator in an open interval

def simplest_in_open(a, b):
    """Smallest-denominator fraction in the open interval (a, b),
    0 < a < b (Stern-Brocot / continued-fraction walk)."""
    require(0 < a < b, 'simplest_in_open: 0 < a < b fails')
    fa = a.numerator // a.denominator
    n = fa + 1
    if n < b:
        return F(n)
    lo_y = 1 / (b - fa)
    if a == fa:
        inner = F(lo_y.numerator // lo_y.denominator + 1)
    else:
        inner = simplest_in_open(lo_y, 1 / (a - fa))
    return fa + 1 / inner


def lemma22_qgamma(cf_a, q_a, iv_beta, depth=60):
    """Paper-faithful Lemma 22: first divergent CF index between alpha
    (certified terms cf_a) and beta (enclosure iv_beta); the minimal
    denominator bound q_gamma on the shared prefix."""
    cf_b, _ = interval_cf(iv_beta, depth)
    k = None
    for i in range(min(len(cf_a), len(cf_b))):
        if cf_a[i] != cf_b[i]:
            k = i
            break
    require(k is not None, 'CF expansions agree to certified depth')
    qm1 = q_a[k - 1] if k >= 1 else 0
    qm2 = q_a[k - 2] if k >= 2 else 1
    return (min(cf_a[k], cf_b[k]) + 1) * qm1 + qm2


# ------ the ladder

EXP_CAP = 4000


def thm21_eps(consts, x0, m, m2, B, b1_variant=73, sharp=False):
    """Certified width bounds for Thm 21 at K = B and the given m2.
    Returns (eps_hi, eps_lo, v_lo); eps_lo is None unless sharp."""
    dlo, dhi = consts.delta
    v_lo = F(m2, m) * B * (dlo - 1) / (dhi**m2 - 1)
    if m2 == m:
        b1 = F(0)
    elif m2 == m - 1:
        b1 = F(3) / x0
    else:
        b1 = F(97 * (m - m2) + b1_variant, 54) / x0
    if sharp:
        # 2^v - 1 >= pow2_lo(v_lo) - 1 exactly; for the ^delta term
        # (2^v - 1)^delta >= 2^((v_lo - eta) delta_lo) with the slack
        # eta = 3 * 2^-floor(v_lo) (sound for v_lo >= 1:
        # log2(1 - x) >= -2.9 x for 0 < x <= 1/2)
        nfl = min(v_lo.numerator // v_lo.denominator, EXP_CAP)
        require(nfl >= 1, 'thm21_eps: nfl >= 1 fails')
        v_cap = min(v_lo, F(EXP_CAP))
        v_eff = v_cap - 3 * F(1, 2**nfl)
        t2 = F(3) / (pow2_lo(v_cap) - 1)
        t3 = F(3 * (m2 - 1)) / pow2_lo(v_eff * dlo) if m2 > 1 else F(0)
        eps_hi = (b1 + t2 + t3) / (B * 3 * consts.ln2[0])
        # lower bound: 2^v - 1 <= 2^v_hi
        v_hi = F(m2, m) * B * (dhi - 1) / (dlo**m2 - 1)
        v_hic = min(v_hi, F(EXP_CAP + 8))
        t2l = F(3) / pow2_hi(v_hic)
        t3l = F(3 * (m2 - 1)) / pow2_hi(v_hic * dhi) if m2 > 1 else F(0)
        eps_lo = (b1 + t2l + t3l) / (B * 3 * consts.ln2[1])
        require(eps_lo <= eps_hi, 'thm21_eps: eps_lo <= eps_hi fails')
    else:
        n = min(v_lo.numerator // v_lo.denominator, EXP_CAP)
        require(n >= 1, 'thm21_eps: n >= 1 fails')
        t2 = F(3, 2**n - 1)
        nd = (v_lo - 1) * dlo
        nd = min(nd.numerator // nd.denominator, EXP_CAP)
        t3 = F(3 * (m2 - 1), 2**max(nd, 1)) if m2 > 1 else F(0)
        eps_hi = (b1 + t2 + t3) / (B * 3 * consts.ln2[0])
        eps_lo = None
    eps_hi = F(-((-eps_hi.numerator * 10**200) // eps_hi.denominator), 10**200)
    return eps_hi, eps_lo, v_lo


def cor19_eps_hi(consts, m, B):
    """[HJ]-printed Cor 19 width at K = B (X_0 >= 695*2^60, monotone);
    logged for comparison only, never consumed."""
    return (F(7, 5) * m / (695 * 2**60)) / (B * 3 * consts.ln2[0])


def premise_m2_star(consts, P, m, B, dpow_hi):
    """Largest m2 in 1..m passing Thm 21's premise (upper enclosure of
    the LHS -- sound); 0 if none."""
    dlo = consts.delta[0]
    best = 0
    for m2 in range(1, m + 1):
        if (dpow_hi[m2] - 1) / (dlo - 1) * P[1] <= F(m2, m) * B:
            best = m2
    return best


def run_ladder(consts, x0, m, B_entry, max_rounds=60, b1_variant=73,
               sharp=False):
    """One target m. Returns (status, rounds, B_final, ceiling_hi) with
    rounds = [(r, m2*, q_min, cor19_beats)] and status in
    {'excluded', 'stalled', 'm2_zero', 'round_cap'}."""
    dlo, dhi = consts.delta
    P = consts.premise_P(x0)
    dpow_hi = [F(1)]
    for _ in range(m):
        dpow_hi.append(snap(F(0), dpow_hi[-1] * dhi)[1])
    ceiling_hi = F(14784, 10000) * m * dpow_hi[m]
    B = B_entry
    rounds = []
    status = 'round_cap'
    for r in range(1, max_rounds + 1):
        if B >= ceiling_hi:
            status = 'excluded'
            break
        m2 = premise_m2_star(consts, P, m, B, dpow_hi)
        if m2 == 0:
            status = 'm2_zero'
            break
        eps, _, _ = thm21_eps(consts, x0, m, m2, B, b1_variant, sharp)
        c19_beats = cor19_eps_hi(consts, m, B) < eps
        beta = (dlo + eps, dhi + eps)
        q_l22 = lemma22_qgamma(consts.cf, consts.q, beta)
        q_sb = simplest_in_open(dlo, dhi + eps).denominator
        require(q_sb == q_l22, f'Lemma22 vs Stern-Brocot at m={m} r={r}')
        rounds.append((r, m2, q_sb, c19_beats))
        if q_sb <= B:
            status = 'stalled'
            break
        B = q_sb
    if status == 'round_cap' and B >= ceiling_hi:
        status = 'excluded'
    return status, rounds, B, ceiling_hi


# ------ constants of record

QP = 205632218873398596256                     # q' = q_43, the stall rung
PP = 325919355854421968365                     # p'
QRUNG2 = 7941964418702608664581                # q_43 + q_44 (semiconvergent)
Q44 = 7736332199829210068325
Q45 = 31150961018190238869556
ENTRY = 753_110_000_001                        # SdW band entry as integer
CAL_M2 = [47, 67, 77, 82, 86, 88, 91]
CAL_K = [5267319278509397, 397560349370386783, 4640282259296926456,
         27444133206411171953, 77692117359936589403,
         205632218873398596256, 7941964418702608664581]
M92_M2 = [47, 69, 77, 82, 86, 88, 91]
TRANS_STALL = 17233559145608796768219          # printed-width transition pair
TRANS_CLEAR = 17233559145608796768220


class Checker:
    def __init__(self):
        self.n = 0
        self.bad = 0

    def check(self, label, ok):
        self.n += 1
        print(f'  [{"PASS" if ok else "FAIL"}] {label}')
        if not ok:
            self.bad = 1


def stall_certificate(consts, x0, ck, label):
    """The strategy-independent stall certificate at floor x0."""
    dlo, dhi = consts.delta
    sb = simplest_in_open(dlo, dhi + F(4, 10**41))
    ck.check(f'{label}: stall rung fraction is p\'/q\'',
             sb == F(PP, QP))
    dist_hi = sb - dlo
    P = consts.premise_P(x0)
    lhs_lo = ((dlo**92 - 1) / (dhi - 1)) * P[0]
    ck.check(f'{label}: m2 = 92 premise fails at all B <= q\' '
             f'(LHS_lo > q\')', lhs_lo > QP)
    eps_min = (F(3) / x0) / (QP * 3 * consts.ln2[1])
    ck.check(f'{label}: eps_min > dist_hi (certified exact-method stall)',
             eps_min > dist_hi)
    return lhs_lo, eps_min, dist_hi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--full', action='store_true')  # the default; accepted
    ap.add_argument('--quick', action='store_true')
    args = ap.parse_args()

    ck = Checker()
    consts = Consts()
    dlo, dhi = consts.delta

    print('== 1. constants, CF, simplest-fraction walk')
    ck.check('ln 2 enclosure inside the 19-digit decimal bracket',
             F(6931471805599453094, 10**19) < consts.ln2[0]
             <= consts.ln2[1] < F(6931471805599453095, 10**19))
    ck.check('delta enclosure inside the 19-digit decimal bracket',
             F(1584962500721156181, 10**18) < dlo <= dhi
             < F(1584962500721156182, 10**18))
    ck.check('CF prefix of delta matches the printed '
             '[1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,...]',
             consts.cf[:15] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1,
                                1, 55])
    ck.check('at least 50 certified CF terms', len(consts.cf) >= 50)
    import random
    rng = random.Random(1)
    ok_sb = True
    for _ in range(200):
        qd = rng.randint(2, 50)
        a = F(rng.randint(1, 5 * qd), qd)
        b = a + F(1, rng.randint(2, 2000))
        got = simplest_in_open(a, b)
        require(a < got < b, 'main: a < got < b fails')
        best = None
        for q in range(1, got.denominator + 1):
            p = (a.numerator * q) // a.denominator + 1
            if a < F(p, q) < b:
                best = F(p, q)
                break
        ok_sb = ok_sb and best is not None \
            and best.denominator == got.denominator
    ck.check('simplest_in_open matches brute force (200 trials)', ok_sb)
    ck.check('pow2 enclosures: pow2_lo(v) <= 2^v <= pow2_hi(v) on '
             'integer probes',
             all(pow2_lo(F(k)) <= 2**k <= pow2_hi(F(k))
                 for k in (1, 7, 100)) and
             pow2_lo(F(3, 2))**2 <= 8 <= pow2_hi(F(3, 2))**2)

    print('== 2. calibration gate ([HJ] floor, m = 91)')
    st, rds, bfin, chi = run_ladder(consts, 695 * 2**60, 91,
                                    700_000_000_000)
    ck.check('status EXCLUDED', st == 'excluded')
    ck.check('m2 sequence 47/67/77/82/86/88/91',
             [r[1] for r in rds] == CAL_M2)
    ck.check('the seven printed thresholds, exact integers',
             [r[2] for r in rds] == CAL_K)
    ck.check('ceiling(91) upper enclosure < 2.1408e20 (printed < 2.2e20)',
             chi < 21408 * 10**16)
    ck.check('Cor 19 never beats Thm 21 (calibration)',
             not any(r[3] for r in rds))
    st2, rds2, _, _ = run_ladder(consts, 704 * 2**60, 91, 700_000_000_000)
    ck.check('v3-floor sensitivity (704*2^60): outputs identical',
             st2 == 'excluded' and [r[2] for r in rds2] == CAL_K
             and [r[1] for r in rds2] == CAL_M2)
    st3, rds3, _, _ = run_ladder(consts, 695 * 2**60, 91, 700_000_000_000,
                                 b1_variant=1)
    ck.check('B1 "+1"-typo sensitivity: outputs identical',
             st3 == 'excluded' and [r[2] for r in rds3] == CAL_K)

    print('== 3. stall-mode gate ([HJ] Cor 24 Thm-21 rows)')
    for m, expect in ((98, 77692117359936589403),
                      (117, 27444133206411171953)):
        st, rds, bfin, _ = run_ladder(consts, 695 * 2**60, m,
                                      700_000_000_000)
        ck.check(f'm <= {m} row: stalled fixpoint {expect}',
                 st == 'stalled' and bfin == expect)

    print('== 4. the main negative: m = 92 stall at X_0 = 2^71 - 1')
    st, rds, bfin, chi = run_ladder(consts, 2**71 - 1, 92, ENTRY)
    ck.check('status STALLED with fixpoint q\'',
             st == 'stalled' and bfin == QP)
    ck.check('trace m2 sequence 47/69/77/82/86/88/91',
             [r[1] for r in rds] == M92_M2)
    ck.check('trace K: semiconvergent round 1, then calibration '
             'integers to q\'',
             [r[2] for r in rds][:6] == [11985484530117643] + CAL_K[1:6]
             and rds[6][2] == QP)
    ck.check('Cor 19 never beats Thm 21 (m = 92 run)',
             not any(r[3] for r in rds))
    st1, _, bfin1, _ = run_ladder(consts, 2**71, 92, ENTRY)
    ck.check('identical at X_0 = 2^71', st1 == 'stalled' and bfin1 == QP)
    st93, _, bfin93, _ = run_ladder(consts, 2**71 - 1, 93, ENTRY)
    ck.check('m = 93 stalls too', st93 == 'stalled' and bfin93 <= QP)
    clo = F(14784, 10000) * 92 * dlo**92
    chi92 = F(14784, 10000) * 92 * dhi**92
    ck.check('ceiling(92) enclosure inside [3.4302597e20, 3.4302598e20]',
             34302597 * 10**13 <= clo <= chi92 <= 34302598 * 10**13)
    ck.check('failing inequality: q\' < ceiling, factor in (1.668, 1.669)',
             QP < clo and F(1668, 1000) < clo / QP < F(1669, 1000))

    print('== 5. stall certificate (strategy-independent)')
    lhs_lo, eps_min, dist_hi = stall_certificate(consts, 2**71 - 1, ck,
                                                 '2^71-1')
    ck.check('LHS_lo >= 3.093e20 (the printed premise-failure bound)',
             lhs_lo >= 3093 * 10**17)
    ck.check('eps_min >= 2.97134e-42 (printed enclosure)',
             eps_min >= F(297134, 10**47))
    dist_lo_true = F(PP, QP) - dhi
    ck.check('p\'/q\' - delta in [6.24468e-43, 6.24469e-43]',
             F(624468, 10**48) <= dist_lo_true
             and dist_hi <= F(624469, 10**48))
    ck.check('margin factor eps_min/dist > 4.75',
             eps_min / dist_hi > F(475, 100))
    stall_certificate(consts, 2**72 - 1, ck, '2^72-1')
    stall_certificate(consts, 2**73 - 1, ck, '2^73-1')
    ck.check('rung anatomy: q\' = q_43 and q_44 as printed',
             consts.q[43] == QP and consts.q[44] == Q44)
    ck.check('semiconvergent identity: next rung = q_43 + q_44 exactly',
             QP + Q44 == QRUNG2 and
             simplest_in_open(dlo, F(PP, QP)).denominator == QRUNG2)
    ck.check('q_43 + q_44 is NOT a convergent; next upper convergent '
             'is q_45', QRUNG2 not in consts.q and consts.q[45] == Q45)

    print('== 6. the linear form at the rung pair (corrigendum note)')
    lam_lo = PP * consts.ln2[0] - QP * consts.ln3[1]
    lam_hi = PP * consts.ln2[1] - QP * consts.ln3[0]
    ck.check('Lambda(q\') = p\' ln2 - q\' ln3 in '
             '[8.900755224e-23, 8.900755225e-23]',
             F(8900755224, 10**32) <= lam_lo <= lam_hi
             <= F(8900755225, 10**32))

    print('== 7. by-product rows at 2^71 - 1')
    for m, expect in ((100, QP), (124, 77692117359936589403),
                      (186, 27444133206411171953),
                      (669, 4640282259296926456),
                      (670, 397560349370386783)):
        st, rds, bfin, _ = run_ladder(consts, 2**71 - 1, m, ENTRY)
        ck.check(f'm <= {m}: stalled fixpoint K >= {bfin}',
                 st == 'stalled' and bfin == expect
                 and not any(r[3] for r in rds))

    print('== 8. floor pricing')
    for k in (72, 73):
        st, _, bfin, _ = run_ladder(consts, 2**k - 1, 92, ENTRY)
        ck.check(f'X_0 = 2^{k} - 1: STALL at q\'',
                 st == 'stalled' and bfin == QP)
    st74, _, bfin74, _ = run_ladder(consts, 2**74 - 1, 92, ENTRY,
                                    sharp=True)
    ck.check('X_0 = 2^74 - 1 (sharp still-outward): EXCLUDED',
             st74 == 'excluded' and bfin74 >= QRUNG2)
    # the q'-round width enclosure at 2^74-1 (two-sided, m2 = 91)
    eps_hi74, eps_lo74, _ = thm21_eps(consts, 2**74 - 1, 92, 91, QP,
                                      sharp=True)
    require(eps_lo74 is not None, 'main: eps_lo74 is not None fails')
    ck.check('q\'-round width at 2^74-1 in [5.88779e-43, 5.88780e-43]',
             F(588779, 10**48) <= eps_lo74
             and eps_hi74 <= F(588780, 10**48))
    ck.check('q\'-round width < rung distance (the exclusion mechanism)',
             eps_hi74 < dist_lo_true)
    st75, rds75, _, _ = run_ladder(consts, 2**75 - 1, 92, ENTRY)
    ck.check('X_0 = 2^75 - 1: EXCLUDED via the m2 = 90 path',
             st75 == 'excluded' and any(r[1] == 90 for r in rds75))

    print('== 9. [HJ] Cor 24 line-3 defective print')
    x0hj = 695 * 2**60
    st276, _, bfin276, _ = run_ladder(consts, x0hj, 276, 700_000_000_000)
    ck.check('m = 276 fixpoint is the TRUE rung 4640282259296926456',
             st276 == 'stalled' and bfin276 == 4640282259296926456)
    st277, _, bfin277, _ = run_ladder(consts, x0hj, 277, 700_000_000_000)
    ck.check('fixpoint drops at m = 277 (to 3.98e17)',
             st277 == 'stalled' and bfin277 == 397560349370386783)
    rung3 = simplest_in_open(dlo, dhi + F(4, 10**38))
    ck.check('the 4.64e18 rung fraction has denominator '
             '4640282259296926456', rung3.denominator == 4640282259296926456)
    P = consts.premise_P(x0hj)
    B3 = 4640282259296926456
    lhs81 = ((dlo**81 - 1) / (dhi - 1)) * P[0]
    ck.check('m2 = 81 premise fails at the rung (every valid m2 <= 80)',
             lhs81 > F(81, 276) * B3)
    b1only = (F(97 * (276 - 80) + 73, 54) / x0hj) / (B3 * 3 * consts.ln2[1])
    ck.check('B1-only width >= 4.57112e-38 > rung distance <= 8.38469e-39 '
             '(4.68e18 unreachable)',
             b1only >= F(457112, 10**43)
             and rung3 - dlo <= F(838469, 10**44)
             and b1only > rung3 - dlo)

    if not args.quick:
        print('== 10. one-bit floor brackets m = 92..100')
        expect_b = [74, 75, 75, 76, 76, 76, 76, 76, 76]
        for m, b in zip(range(92, 101), expect_b):
            st_lo, _, _, _ = run_ladder(consts, 2**(b - 1) - 1, m, ENTRY,
                                        sharp=True)
            st_hi, _, _, _ = run_ladder(consts, 2**b - 1, m, ENTRY,
                                        sharp=True)
            ck.check(f'm = {m}: stall at 2^{b-1}-1, clear at 2^{b}-1',
                     st_lo == 'stalled' and st_hi == 'excluded')
        print('== 11. (--full) the transition pair (printed widths, '
              'method-true two-sided)')
        eps_hi_s, _, _ = thm21_eps(consts, TRANS_CLEAR, 92, 91, QP,
                                   sharp=True)
        _, eps_lo_s, _ = thm21_eps(consts, TRANS_STALL, 92, 91, QP,
                                   sharp=True)
        require(eps_lo_s is not None, 'main: eps_lo_s is not None fails')
        ck.check('at X_0 = ...220: q\'-round width < rung distance '
                 '(method-true EXCLUSION)', eps_hi_s < dist_lo_true)
        ck.check('at X_0 = ...219: q\'-round width > rung distance '
                 '(method-true STALL)', eps_lo_s > dist_hi)
        st_c, _, _, _ = run_ladder(consts, TRANS_CLEAR, 92, ENTRY,
                                   sharp=True)
        ck.check('full ladder at ...220 EXCLUDED', st_c == 'excluded')

    print(f'\n{ck.n} checks, {"ALL PASS" if ck.bad == 0 else "FAILURES"}')
    return ck.bad


if __name__ == '__main__':
    sys.exit(main())
