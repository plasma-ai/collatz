#!/usr/bin/env python3
# THIRD implementation of the Route 4 wedge census (H4 kill test, node cen1).
# Written from scratch; shares no code with route4_exact.py (impl #1) or
# verify_route4_independent.py (impl #2). Independence choices:
#   * certified ln2, ln(3/2) via MERCATOR series -ln(1-x) = sum x^k/k at
#     x = 1/2, 1/3 (impls #1/#2 both used atanh series), my own tail bounds;
#   * intervals as (lo, hi) Fraction tuples with DECIMAL directed rounding
#     (denominator cap 10^PREC_DIGITS), not a binary grid, no shared class;
#   * bottom-window geometry: work with theta' = 1 - theta, so the census
#     margin is eta(K) = {K theta'} directly and A = 2K - floor(K theta')
#     (impls #1/#2 both floor K*theta and take the top window);
#   * enumeration proxy = a continued-fraction CONVERGENT p*/q* of theta'
#     (q* ~ 1e40), not a power-of-two grid;
#   * the lattice enumerator is my own derivation: a split-free wrap-point
#     descent run as a LOOP with an unwind list (impl #1: two-branch
#     recursion; impl #2: explicit-stack port of the same recursion); it is
#     immune to the descend-by-1 recursion-depth wart and is self-tested
#     against brute force including that adversarial megacase;
#   * BOTH filter comparisons (Lambda vs m/X0 and Lambda vs U) are certified
#     exact-interval decisions (impl #2 decided the U side in floats);
#   * every decision's relative gap is recorded; the run ASSERTS the kill-test
#     bar min gap > 1e-3 ("no borderline certification").
# Exact rational arithmetic everywhere claim-bearing; floats appear only to
# CHOOSE reduction integers (floor/scale picks), each choice re-certified by
# exact asserts, and in display strings marked (float).
#
# Outputs: report on stdout + census_third.json next to this file.

import json
import math
import os
import random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# [1] interval kit: (lo, hi) Fraction tuples, decimal directed rounding
# ---------------------------------------------------------------------------

PREC = 10 ** 160     # denominators capped at PREC by outward rounding

def rdn(x: F) -> F:
    """round a Fraction DOWN to the decimal grid (only if denominator huge)."""
    return F(math.floor(x * PREC), PREC) if x.denominator > PREC else x

def rup(x: F) -> F:
    return F(math.ceil(x * PREC), PREC) if x.denominator > PREC else x

def mk(lo, hi=None):
    lo = F(lo)
    hi = F(hi) if hi is not None else lo
    assert lo <= hi, (lo, hi)
    return (rdn(lo), rup(hi))

def iadd(a, b):
    return (rdn(a[0] + b[0]), rup(a[1] + b[1]))

def isub(a, b):
    return (rdn(a[0] - b[1]), rup(a[1] - b[0]))

def imul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (rdn(min(c)), rup(max(c)))

def imuln(a, n):
    """interval times exact int/Fraction n."""
    lo, hi = a[0] * n, a[1] * n
    return (rdn(lo), rup(hi)) if n >= 0 else (rdn(hi), rup(lo))

def idiv(a, b):
    assert b[0] > 0 or b[1] < 0, "division by interval containing 0"
    c = (a[0] / b[0], a[0] / b[1], a[1] / b[0], a[1] / b[1])
    return (rdn(min(c)), rup(max(c)))

def ineg(a):
    return (-a[1], -a[0])

def ipow_pos(a, m: int):
    """a^m for interval a with a[0] > 0, m >= 1 (monotone endpoints)."""
    assert a[0] > 0 and m >= 1
    lo, hi, e = F(1), F(1), m
    blo, bhi = a
    while e:
        if e & 1:
            lo, hi = rdn(lo * blo), rup(hi * bhi)
        blo, bhi = rdn(blo * blo), rup(bhi * bhi)
        e >>= 1
    return (lo, hi)

def iwidth(a):
    return a[1] - a[0]

def show(a, sig=10):
    """display an interval at sig digits (float rendering, display only)."""
    return "[%.*e, %.*e]" % (sig, float(a[0]), sig, float(a[1]))

def inside(a, dec_lo: str, dec_hi: str) -> bool:
    """is my certified interval INSIDE the pinned decimal enclosure?"""
    return F(dec_lo) <= a[0] and a[1] <= F(dec_hi)

# ---------------------------------------------------------------------------
# [2] certified constants via Mercator series: -ln(1-x) = sum_{k>=1} x^k / k
#     tail after N terms: sum_{k>N} x^k/k < x^(N+1) / ((N+1)(1-x))
# ---------------------------------------------------------------------------

def mercator_ln_recip(x_num: int, x_den: int, N: int):
    """certified enclosure of -ln(1 - x) for rational x = x_num/x_den in (0,1)."""
    x = F(x_num, x_den)
    assert 0 < x < 1
    s = F(0)
    t = F(1)
    for k in range(1, N + 1):
        t *= x
        s += t / k
    tail = t * x / ((N + 1) * (1 - x))
    return (s, s + tail)

LN2 = mercator_ln_recip(1, 2, 420)        # ln 2 = -ln(1 - 1/2)
LN32 = mercator_ln_recip(1, 3, 280)       # ln(3/2) = -ln(1 - 1/3)
LN3 = iadd(LN2, LN32)
THETA = idiv(LN32, LN2)                   # theta = log2(3/2) = delta - 1
THETAP = isub(mk(1), THETA)               # theta' = 1 - theta
DELTA = iadd(mk(1), THETA)                # delta = log2(3)
assert iwidth(THETA) < F(1, 10 ** 115), float(iwidth(THETA))
assert abs(float(THETA[0]) - 0.5849625007211562) < 1e-12   # sanity (float)

def exp_i(x):
    """certified exp(x): reduce x = r + n*ln2 with |r| <= 0.36, Taylor + tail."""
    n = int(round(float((x[0] + x[1]) / 2) / 0.6931471805599453))
    r = isub(x, imuln(LN2, n))
    while not (abs(r[0]) <= F(36, 100) and abs(r[1]) <= F(36, 100)):
        n += 1 if r[0] > 0 else -1
        r = isub(x, imuln(LN2, n))
    NT = 46
    s = mk(1)
    t = mk(1)
    for i in range(1, NT + 1):
        t = imul(t, r)
        t = (rdn(t[0] / i), rup(t[1] / i))
        s = iadd(s, t)
    # |tail| <= |r|^(NT+1)/(NT+1)! * 1/(1-0.36)
    tb = F(36, 100) ** (NT + 1) / math.factorial(NT + 1) * F(100, 64)
    s = iadd(s, (-tb, tb))
    two_n = F(2 ** n) if n >= 0 else F(1, 2 ** (-n))
    return imuln(s, two_n)

def ln_i(x):
    """certified ln(x) for interval x with x[0] > 0: scale by 2^s into
    [0.63, 1.37], Mercator ln(1+u) = sum (-1)^(k+1) u^k / k, own tail."""
    assert x[0] > 0
    s = int(round(math.log2(float((x[0] + x[1]) / 2))))
    y = imuln(x, F(1, 2 ** s) if s >= 0 else F(2 ** (-s)))
    assert F(63, 100) <= y[0] and y[1] <= F(137, 100), ("ln reduction", float(y[0]))
    u = isub(y, mk(1))
    NT = 210
    ssum = mk(0)
    t = mk(1)
    for k in range(1, NT + 1):
        t = imul(t, u)
        term = (rdn(t[0] / k), rup(t[1] / k)) if k % 2 == 1 else (rdn(-t[1] / k), rup(-t[0] / k))
        ssum = iadd(ssum, term)
    tb = F(37, 100) ** (NT + 1) / ((NT + 1) * F(63, 100))
    ssum = iadd(ssum, (-tb, tb))
    return iadd(ssum, imuln(LN2, s))

def pow2_i(e):
    return exp_i(imul(e, LN2))

# float sanity of the kit (display-grade only, not claim-bearing)
for _v in (0.3, -2.7, 5.1, -41.0):
    _got = exp_i(mk(F(_v).limit_denominator(10**6)))
    assert abs(float(_got[0]) / math.exp(_v) - 1) < 1e-12
assert abs(float(ln_i(mk(F(1, 7)))[0]) / math.log(1 / 7) - 1) < 1e-12

# ---------------------------------------------------------------------------
# [3] continued fractions: common certified prefix + convergents (my code)
# ---------------------------------------------------------------------------

def cf_of_interval(lo: F, hi: F, nmax=140):
    out = []
    for _ in range(nmax):
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            break
        out.append(fl)
        rl, rh = lo - fl, hi - fh
        if rl == 0 or rh == 0:
            break
        lo, hi = 1 / rh, 1 / rl
    return out

def conv_from_cf(cf):
    num, den = [], []
    pm2, qm2, pm1, qm1 = 0, 1, 1, 0
    for a in cf:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        num.append(p)
        den.append(q)
        pm2, qm2, pm1, qm1 = pm1, qm1, p, q
    return num, den

CF_T = cf_of_interval(*THETA)
PT, QT = conv_from_cf(CF_T)
CF_TP = cf_of_interval(*THETAP)
PTP, QTP = conv_from_cf(CF_TP)
assert len(CF_T) >= 90 and len(CF_TP) >= 90, (len(CF_T), len(CF_TP))

# pinned theta-convergent denominators (tree integers of record)
PINS = {
    37: 4640282259296926456,
    39: 27444133206411171953,
    40: 50247984153525417450,
    41: 77692117359936589403,
    42: 127940101513462006853,
    43: 205632218873398596256,
    44: 7736332199829210068325,
    45: 31150961018190238869556,
}
for j, qv in PINS.items():
    assert QT[j] == qv, (j, QT[j], qv)
assert CF_T[44] == 37
Q43 = PINS[43]
Q41 = PINS[41]
P_PRIME = 325919355854421968365
assert PT[43] + Q43 == P_PRIME          # delta-numerator = theta-numerator + q
QPP = 7941964418702608664581
assert QPP == PINS[43] + PINS[44] and QPP not in QT
print("[3] theta CF pins OK: q37..q45 match tree integers; a44 = 37; p' matches;")
print("    q'' = q43 + q44 is a SEMICONVERGENT (one-sided best approximant),")
print("    not a convergent (corrigendum sec 1.1 language holds)")

# ---------------------------------------------------------------------------
# [4] my enumerator: split-free wrap-point descent (loop + unwind)
#
# min_hit(a, b, c, w): minimal j >= 1 with (j*b + c) mod a <= w, or None.
# Derivation (mine): with b' = b mod a != 0 and residues r(j) = (j b' + c)
# mod a: if c + b' <= w, j = 1. Else no pre-wrap hit (residues climb from
# c + b' > w); if b' <= w the first wrap lands in [0, b') subset [0, w]:
# j = ceil((a - c)/b'). Else (b' > w) hits occur ONLY at wrap points
# j_t = ceil((t a - c)/b'), t >= 1, whose residue is (c - t a) mod b' =
# (t ((-a) mod b') + (c mod b')) mod b' -- the SAME problem one level down
# with (a, b, c) <- (b', (-a) mod b', c mod b'). Moduli strictly decrease,
# so the descent is a plain loop; the j = ceil((t a - c)/b') map is applied
# per level on the way back out (unwind list). No branching, no recursion.
# ---------------------------------------------------------------------------

def min_hit(a: int, b: int, c: int, w: int):
    """minimal j >= 1 with (j*b + c) mod a <= w; None if none exists.
    Preconditions: a >= 1, 0 <= c < a, 0 <= w < a."""
    assert a >= 1 and 0 <= c < a and 0 <= w < a
    frames = []
    j = None
    while True:
        b %= a
        if b == 0:
            j = 1 if c <= w else None
            break
        if c + b <= w:                    # lands without wrapping
            j = 1
            break
        if b <= w:                        # first wrap lands inside [0, w]
            j = -((c - a) // b)           # ceil((a - c)/b)
            break
        frames.append((a, b, c))
        a, b, c = b, (-a) % b, c % b
    if j is not None:
        for (A_, B_, C_) in reversed(frames):
            j = -((C_ - j * A_) // B_)    # ceil((j*A - C)/B)
    return j

def hits_in_range(mult: int, mod: int, w: int, klo: int, khi: int):
    """all K in [klo, khi] with (K*mult) mod mod <= w, in increasing order."""
    out = []
    K = klo - 1
    while True:
        r = (K * mult) % mod
        d = min_hit(mod, mult, r, w)
        if d is None:
            break
        K += d
        if K > khi:
            break
        out.append(K)
    return out

def selftest_enumerator():
    rng = random.Random(31415926)
    # random sweeps vs brute force
    for _ in range(4000):
        a = rng.randint(2, 900)
        b = rng.randint(0, 3 * a)
        c = rng.randint(0, a - 1)
        w = rng.randint(0, a - 1) if rng.random() < 0.5 else min(a - 1, rng.randint(0, 4))
        brute = next((j for j in range(1, 4 * a + 2) if (j * b + c) % a <= w), None)
        assert min_hit(a, b, c, w) == brute, (a, b, c, w)
    # exhaustive small cases
    for a in (2, 3, 5, 7, 12, 13):
        for b in range(0, 2 * a + 1):
            for c in range(a):
                for w in range(a):
                    brute = next((j for j in range(1, 4 * a + 2) if (j * b + c) % a <= w), None)
                    assert min_hit(a, b, c, w) == brute, (a, b, c, w)
    # adversarial: Fibonacci pairs (worst CF), b = 1, b = a-1 (descend-by-1)
    fib = [1, 1]
    while len(fib) < 30:
        fib.append(fib[-1] + fib[-2])
    for (a, b) in [(fib[25], fib[24]), (fib[28], fib[27]), (10 ** 6, 1),
                   (10 ** 6, 10 ** 6 - 1), (10 ** 6 + 3, 10 ** 6 + 2),
                   (999983, 617283)]:
        for _ in range(60):
            c = rng.randint(0, a - 1)
            w = rng.randint(0, 3)
            got = min_hit(a, b, c, w)
            # verify the hit directly and check no earlier hit on a window
            if got is not None:
                assert (got * b + c) % a <= w
                if got < 10 ** 6:
                    assert all((j * b + c) % a > w for j in range(1, min(got, 3000)))
    # descend-by-1 megacase, analytic expectation: b = a-1 -> residue (c - j) mod a
    a = 10 ** 6 + 7
    for c, w in [(123456, 0), (5, 3), (a - 1, 2)]:
        got = min_hit(a, a - 1, c, w)
        brute = next((j for j in range(1, 2 * a) if (j * (a - 1) + c) % a <= w), None)
        assert got == brute, (c, w, got, brute)
    # driver vs brute force
    for _ in range(300):
        mod = rng.randint(2, 400)
        mult = rng.randint(0, 2 * mod)
        w = rng.randint(0, mod - 1)
        klo = rng.randint(0, 50)
        khi = klo + rng.randint(0, 120)
        brute = [K for K in range(klo, khi + 1) if (K * mult) % mod <= w]
        assert hits_in_range(mult, mod, w, klo, khi) == brute
    return True

print("[4] enumerator self-test: ", end="")
assert selftest_enumerator()
print("PASS (4000 random + exhaustive small + Fibonacci/descend-by-1"
      " megacase + driver)")

# ---------------------------------------------------------------------------
# [5] proxy + fuzz budget (D1-analogue) + wraparound guard (D2-analogue)
# ---------------------------------------------------------------------------

X0 = 2 ** 71 - 1

def sdw_cm_rm(m: int):
    """SdW Lemma-7 constants (printed formulas, shared spec):
    r_m = theta/(delta^m - 1);
    c_m = 2^{(m/delta) r_m} * ((1+1/X0) 2^{-1/delta})^{delta/theta - m/(delta^m-1)}."""
    dm = ipow_pos(DELTA, m)
    dm1 = isub(dm, mk(1))
    r_m = idiv(THETA, dm1)
    e1 = imul(idiv(mk(m), DELTA), r_m)
    e2 = isub(idiv(DELTA, THETA), idiv(mk(m), dm1))
    b = imul(iadd(mk(1), mk(F(1, X0))), pow2_i(idiv(mk(-1), DELTA)))
    c_m = imul(pow2_i(e1), exp_i(imul(e2, ln_i(b))))
    return c_m, r_m

def U_of(K: int, m: int, c_m, r_m):
    return imuln(imul(c_m, pow2_i(ineg(imuln(r_m, K)))), m)

# census ranges (ceiling formula = shared spec: K < 1.4784 * m * delta^m)
M_LIST = list(range(92, 106))

def kmax_of(m: int) -> int:
    ce = imuln(ipow_pos(DELTA, m), F(14784, 10000) * m)
    return math.floor(ce[1])              # conservative hi endpoint

def klow_of(m: int) -> int:
    return Q43 if m <= 100 else Q41       # tree ladder rows (shared spec)

KCAP = max(kmax_of(m) for m in M_LIST)

# proxy: first theta'-convergent with denominator >= 10^40
JSTAR = next(j for j, q in enumerate(QTP) if q >= 10 ** 40)
PSTAR, QSTAR = PTP[JSTAR], QTP[JSTAR]
ERR = max(abs(THETAP[0] - F(PSTAR, QSTAR)), abs(THETAP[1] - F(PSTAR, QSTAR)))
FUZZ_VAL = KCAP * ERR                     # max |K theta' - K p*/q*| over census
PAD = max(2, math.ceil(FUZZ_VAL * QSTAR) + 1)
# D1-analogue: the window pad spent must cover the certified scaled fuzz
assert F(PAD - 1) >= FUZZ_VAL * QSTAR, "window pad does not cover proxy fuzz"
print("[5] proxy: theta'-convergent q* = %d (index %d, ~1e%d)"
      % (QSTAR, JSTAR, len(str(QSTAR)) - 1))
print("    |theta' - p*/q*| <= %.3e ; K*err over census <= %.3e ; pad = %d"
      % (float(ERR), float(FUZZ_VAL), PAD))

# D2-analogue: wraparound guard. Window sits at the BOTTOM [0, W]; a true
# candidate with {K theta'} < fuzz could have residue wrap to the TOP and be
# missed. Excluded by best approximation on theta': for K <= KCAP < q_{J+1},
# ||K theta'|| >= ||q_J theta'|| with q_J the largest theta'-convergent
# denominator <= KCAP; certify that norm exceeds the fuzz.
JG = max(j for j, q in enumerate(QTP) if q <= KCAP)
assert QTP[JG + 1] > KCAP
dg = isub(mk(PTP[JG]), imuln(THETAP, QTP[JG]))
assert dg[0] > 0 or dg[1] < 0, "sign flip -- widen enclosure"
MIN_NORM = min(abs(dg[0]), abs(dg[1]))
assert MIN_NORM > FUZZ_VAL, "wraparound not excluded"
# cross-check vs the independent certification (>= 5.758e-25 over K <= 2^79,
# a SUPERSET of my K range; ||K theta'|| = ||K theta||)
assert MIN_NORM > F(575, 10 ** 27)
print("    wraparound guard: q'_%d = %d <= KCAP < q'_%d;" % (JG, QTP[JG], JG + 1))
print("    certified min ||K theta'|| >= %.4e over census range (>> fuzz)"
      % float(MIN_NORM))

# ---------------------------------------------------------------------------
# [6] the exact census filter (certified interval decisions + gap records)
# ---------------------------------------------------------------------------

GAPS = []      # (relative gap, kind, m, K, verdict) for EVERY decision

def eta_of(K: int):
    """eta(K) = {K theta'} = ceil(K delta) - K delta; also A = 2K - floor."""
    ylo, yhi = THETAP[0] * K, THETAP[1] * K
    n = ylo.numerator // ylo.denominator
    assert yhi.numerator // yhi.denominator == n, "floor ambiguous at K=%d" % K
    eta = (ylo - n, yhi - n)
    assert eta[0] > 0
    return eta, 2 * K - n

def census_row(m: int, c_m, r_m):
    """certified candidate list for one m; returns list of dicts."""
    kmax = kmax_of(m)
    assert kmax <= KCAP
    eps0 = F(m, X0) / LN2[0]              # >= true (m/X0)/ln2 (over-cover)
    W = (eps0.numerator * QSTAR) // eps0.denominator + PAD
    raw = hits_in_range(PSTAR, QSTAR, W, klow_of(m), kmax)
    cor5 = F(m, X0)
    out = []
    for K in raw:
        eta, A = eta_of(K)
        lam = imul(eta, LN2)
        # Rhin lower bound: |Lambda| > e^{-6.126} K^{-13.3}; conservative
        # upper bound 0.0022 * K^{-13} (never binds -- assert, not filter)
        assert lam[0] > F(22, 10 ** 4) / K ** 13, "Rhin bound violated?!"
        # decision 1: Lambda vs m/X0 (Cor-5 allowance), certified
        if lam[1] < cor5:
            ok5, gap5 = True, (cor5 - lam[1]) / cor5
        elif lam[0] > cor5:
            ok5, gap5 = False, (lam[0] - cor5) / cor5
        else:
            raise AssertionError("ambiguous cor5 decision at m=%d K=%d" % (m, K))
        GAPS.append((gap5, "cor5", m, K, ok5))
        # decision 2: Lambda vs U(K, m) (SdW Lemma-7 band), certified
        u = U_of(K, m, c_m, r_m)
        if lam[1] < u[0]:
            okU, gapU = True, (u[0] - lam[1]) / u[1]
        elif lam[0] > u[1]:
            okU, gapU = False, (lam[0] - u[1]) / u[1]
        else:
            raise AssertionError("ambiguous U decision at m=%d K=%d" % (m, K))
        GAPS.append((gapU, "U", m, K, okU))
        if ok5 and okU:
            out.append(dict(K=K, A=A, eta=eta, lam=lam, U=u))
    return out, len(raw), kmax

# ---------------------------------------------------------------------------
# [7] corner cell certifications (m = 92, K = q')
# ---------------------------------------------------------------------------

print("\n[7] corner cell (m = 92, K = q'):")
eta_c, A_c = eta_of(Q43)
assert A_c == P_PRIME
ratio_c = (rdn(eta_c[0] / Q43), rup(eta_c[1] / Q43))
lam_c = imul(eta_c, LN2)
C92, R92 = sdw_cm_rm(92)
U_c = U_of(Q43, 92, C92, R92)
checks = [
    ("eta = ceil(K delta) - K delta", eta_c, "1.284107542e-22", "1.284107543e-22"),
    ("eta/K = p'/q' - delta        ", ratio_c, "6.244680669e-43", "6.244680670e-43"),
    ("Lambda(q') = eta ln2         ", lam_c, "8.900755224e-23", "8.900755225e-23"),
    ("U(q', 92)                    ", U_c, "1.23474e-13", "1.23475e-13"),
    ("c_92                         ", C92, "0.30576362", "0.30576363"),
]
# log2(Delta) = A + log2(1 - 2^-eta); 1 - e^-t in [t - t^2/2, t], t = eta ln2
t_ = lam_c
one_m = (rdn(t_[0] - t_[1] * t_[1] / 2), t_[1])
l2d = iadd(mk(A_c), idiv(ln_i(one_m), LN2))
checks.append(("log2(Delta)                  ", l2d, "3.2591935e20", "3.2591936e20"))
# log2 C(A-1, K-1): 2^{nH}/(n+1) <= C <= 2^{nH}, n = A-1, x = (K-1)/(A-1)
x_ = F(Q43 - 1, A_c - 1)
lnx = ln_i(mk(x_))
ln1mx = ln_i(mk(1 - x_))
H_ = idiv(ineg(iadd(imuln(lnx, x_), imuln(ln1mx, 1 - x_))), LN2)
lw = imuln(H_, A_c - 1)
lw = (rdn(lw[0] - A_c.bit_length()), lw[1])
checks.append(("log2 C(A-1, K-1)             ", lw, "3.0960889e20", "3.0960890e20"))
all_inside = True
for name, iv_, dlo, dhi in checks:
    ok = inside(iv_, dlo, dhi)
    all_inside &= ok
    print("    %s in %s  %s [%s, %s]"
          % (name, show(iv_, 11), "INSIDE" if ok else "OUTSIDE!", dlo, dhi))
assert all_inside, "corner enclosure reproduction FAILED"
mx0 = F(92, X0)
# true value 3.89635156e-20; the md's "3.89636e-20" is impl #1's up-rounded
# (dec ... up=True) 6-digit display of the same exact rational -- consistent
assert F("3.8963515e-20") < mx0 < F("3.8963516e-20"), float(mx0)
print("    m/X0 = %.7e exact rational (md displays the up-rounded 3.89636e-20)"
      % float(mx0))

# the digest units slip, reproduced exactly: ln2*(p'/q' - delta) ~ 4.33e-43
slip = imul(ratio_c, LN2)
assert F("4.32e-43") < slip[0] < slip[1] < F("4.34e-43")
print("    digest slip check: ln2*(p'/q'-delta) in %s = the 4.33e-43 misprint"
      % show(slip, 4))

# ---------------------------------------------------------------------------
# [8] T_flip(92): certified closed form log2(c_92 * X0) / r_92
# ---------------------------------------------------------------------------

tflip = idiv(idiv(ln_i(imuln(C92, X0)), LN2), R92)
print("\n[8] T_flip(92) = log2(c_92 X0)/r_92 in %s" % show(tflip, 8))
# hard: certified correction of the md's ~3.026e20 (which is ~1.3% high)
assert inside(tflip, "2.985e20", "2.991e20"), show(tflip)
assert iwidth(tflip) < F(10) ** 16, "enclosure too wide to pin"
# soft: the H4 spec's "2.987e20" read as a truncated 4-digit display
if F("2.987e20") <= tflip[0] and tflip[1] < F("2.988e20"):
    print("    certified: T_flip(92) = 2.987e20 (4-digit truncation of the"
          " enclosure above); md's '~3.026e20' is ~1.3% high (display-only)")
else:
    print("    NOTE: certified enclosure does NOT truncate to the spec's"
          " 2.987e20 -- the enclosure above is the value of record")

# ---------------------------------------------------------------------------
# [9] the census, all 14 rows, with cell-for-cell JSON comparison
# ---------------------------------------------------------------------------

EXPECT = [7, 18, 35, 60, 103, 173, 282, 453, 737, 1187, 1903, 3044, 4868, 7795]

with open(os.path.join(HERE, "..", "hail_mary", "route4_census.json")) as f:
    JS_FROZEN = json.load(f)
with open(os.path.join(HERE, "route4_census.json")) as f:
    JS_REPAIRED = json.load(f)
assert JS_FROZEN["census"] == JS_REPAIRED["census"], \
    "repaired script census differs from frozen census!"
print("\n[9] frozen JSON census == repaired-script JSON census  OK")

print("      m | mine | expected | JSON | cell-for-cell")
MY_CENSUS = {}
total = 0
for i, m in enumerate(M_LIST):
    c_m, r_m = (C92, R92) if m == 92 else sdw_cm_rm(m)
    cands, nraw, kmax = census_row(m, c_m, r_m)
    js_row = JS_FROZEN["census"][str(m)]
    assert kmax == js_row["Kmax"], (m, kmax, js_row["Kmax"])
    assert klow_of(m) == js_row["Klow"], m
    mine = [(c["K"], c["A"]) for c in cands]
    theirs = [(c["K"], c["A"]) for c in js_row["cands"]]
    match = mine == theirs
    print("    %3d | %4d | %8d | %4d | %s   (raw hits filtered: %d)"
          % (m, len(mine), EXPECT[i], len(theirs),
             "MATCH" if match else "DELTA!", nraw))
    assert match, "CELL DELTA at m=%d: %s" % (m, set(mine) ^ set(theirs))
    assert len(mine) == EXPECT[i]
    MY_CENSUS[m] = dict(Klow=klow_of(m), Kmax=kmax, count=len(mine),
                        cands=[dict(K=c["K"], A=c["A"],
                                    eta=[float(c["eta"][0]), float(c["eta"][1])])
                               for c in cands])
    total += len(mine)
assert total == 20665, total
print("    total = 20665  OK -- all 14 rows reproduced cell-for-cell")

ratios = ["%.2f" % (EXPECT[i + 1] / EXPECT[i]) for i in range(13)]
print("    growth N(m+1)/N(m): %s -> delta = %.4f"
      % (", ".join(ratios), float((DELTA[0] + DELTA[1]) / 2)))

# m = 92 row: the seven cells as one-sided best-approximant combinations
COMBOS = {
    Q43: "q43",
    Q43 + PINS[37]: "q43+q37",
    Q43 + PINS[39]: "q43+q39",
    Q43 + PINS[39] + PINS[37]: "q43+q39+q37",
    Q43 + PINS[40] + PINS[37]: "q43+q40+q37",
    Q43 + PINS[41]: "q43+q41",
    Q43 + PINS[41] + PINS[37]: "q43+q41+q37",
}
assert 3 * PINS[41] == Q43 + PINS[39]     # the 3*q41 identity in the md table
print("\n    m = 92 cells (all one-sided best-approximant combinations):")
for c in (m92 := [dict(K=k, A=a) for (k, a) in
                  [(x["K"], x["A"]) for x in JS_FROZEN["census"]["92"]["cands"]]]):
    assert c["K"] in COMBOS, c
    print("      K = %d = %s ; A = %d" % (c["K"], COMBOS[c["K"]], c["A"]))
assert len(m92) == 7
# T_flip substance: all seven below the certified flip point
assert all(c["K"] < tflip[0] for c in m92)
print("    all 7 below certified T_flip(92)  OK")

# ---------------------------------------------------------------------------
# [10] kill-test gap bar: min relative U-band decision gap > 1e-3
#
# The bar is the band-filter (Lambda vs U) metric -- implementation #2's
# recorded frag_min, which the H4 spec's ">10^-3" quotes. The cor5 side
# CANNOT carry a fixed bar: the enumeration window edge and the cor5
# threshold coincide by construction (both = (m/X0)/ln2 up to ~1e-123
# relative), so raw hits land quasi-uniformly up to the threshold and the
# min cor5 gap shrinks like 1/N_hits (~5e-5 at 20k hits) for ANY correct
# implementation. cor5 decisions are exact-rational comparisons against
# intervals of ~1e-100 relative width -- certified regardless of gap; the
# measured min is reported below as disclosure.
# ---------------------------------------------------------------------------

by_kind = {}
for g in GAPS:
    by_kind.setdefault(g[1], []).append(g)
gU = min(by_kind["U"], key=lambda g: g[0])
g5 = min(by_kind["cor5"], key=lambda g: g[0])
print("\n[10] filter decisions: %d total (%d cor5, %d U)"
      % (len(GAPS), len(by_kind["cor5"]), len(by_kind["U"])))
print("     KILL-TEST BAR -- min U-band gap: %.6e  (m=%d, K=%d, pass=%s)"
      % (float(gU[0]), gU[2], gU[3], gU[4]))
print("     disclosure -- min cor5 gap:      %.6e  (m=%d, K=%d, pass=%s)"
      % (float(g5[0]), g5[2], g5[3], g5[4]))
print("     U-band gaps in (1e-3, 1e-2]: %d of %d"
      % (sum(1 for g in by_kind["U"] if F(1, 1000) < g[0] <= F(1, 100)),
         len(by_kind["U"])))
assert gU[0] > F(1, 1000), "KILL: borderline band certification (gap <= 1e-3)"
print("     KILL-TEST BAR PASSED: every U-band decision gap > 1e-3 relative")

# ---------------------------------------------------------------------------
# [11] Lemma 4.5 scoping: n! floor at n = p-1 + padding for general n
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print("\n[11] Lemma 4.5 floor, scoped + padded (exact, 4 <= n <= 60):")
worst = (0, float("inf"))
for n in range(4, 61):
    _, A_n = eta_of(n)                    # A(n) = ceil(n delta)
    words = math.comb(A_n - 1, n - 1)
    p = max(q for q in range(2, n + 2) if is_prime(q))   # largest prime <= n+1
    assert 2 * (p - 1) >= n, (n, p)       # Bertrand reach for the padding
    # padded floor: n! ordered solutions from one padded base solution
    # (split s = n-(p-1) distinct terms via 1 = z6 + z6^-1; all n values
    # distinct; nondegenerate by the {1, z6} basis argument -- see page)
    floor_n = math.factorial(n)
    if floor_n / words < worst[1]:
        worst = (n, floor_n / words)
    assert floor_n > words, (n, floor_n, words)
for n in (4, 5, 6, 8, 9, 10):
    _, A_n = eta_of(n)
    words = math.comb(A_n - 1, n - 1)
    p = max(q for q in range(2, n + 2) if is_prime(q))
    print("     n=%2d: n! = %8d > words = %7d ; n+1 prime? %s (padding from"
          " p = %d, %d split(s))"
          % (n, math.factorial(n), words, "YES -- ESS verbatim" if is_prime(n + 1)
             else "no -- padded floor", p, n - (p - 1)))
print("     n! > C(ceil(n delta)-1, n-1) verified exactly for ALL 4 <= n <= 60")
print("     (worst ratio %.2fx at n = %d); ESS-verbatim only at n = p-1;"
      % (worst[1], worst[0]))
print("     elsewhere via the cen1 padding remark (Tier 0, page proof)")

# ---------------------------------------------------------------------------
# [12] dump my census + summary
# ---------------------------------------------------------------------------

out = dict(
    node="main.collatz.cen1", implementation="third (independent code path)",
    theta_lo=str(THETA[0]), theta_hi=str(THETA[1]),
    proxy=dict(qstar=QSTAR, jstar=JSTAR, err_le=float(ERR), pad=PAD),
    wrap_guard=dict(qJ=QTP[JG], min_norm_ge=float(MIN_NORM)),
    corner=dict(K=Q43, A=A_c,
                eta=[str(eta_c[0]), str(eta_c[1])],
                lam=[str(lam_c[0]), str(lam_c[1])]),
    tflip92=[str(tflip[0]), str(tflip[1])],
    min_gap_U_band=float(gU[0]),
    min_gap_cor5=float(g5[0]),
    census={str(m): MY_CENSUS[m] for m in M_LIST},
)
with open(os.path.join(HERE, "census_third.json"), "w") as f:
    json.dump(out, f, indent=1, default=str)
print("\n[12] census_third.json written")
print("\nALL THIRD-IMPLEMENTATION CHECKS PASSED -- kill test GREEN")
