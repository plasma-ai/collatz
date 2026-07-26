#!/usr/bin/env python3
# Route 4 ("count, not size") -- exact-arithmetic engine.
#
# Everything claim-bearing is exact rational / certified-interval arithmetic:
#   * ln2, ln3, delta = log2(3), theta = delta - 1 via atanh series with
#     explicit geometric tail bounds (Fraction endpoints, outward rounding).
#   * exp / ln / powers as interval operations with certified remainders.
#   * The census enumeration is an exact integer lattice walk (min-k modular
#     interval hitting, Euclid-style recursion), self-tested exhaustively
#     against brute force; the rational proxy theta ~ P/Q carries a certified
#     error budget and every hit is re-filtered with certified intervals.
# Floats appear ONLY in display estimates explicitly marked "(float)" and in
# the vacuity table's log-log summaries of astronomically large integers
# (computed from exact integers via math.log2, error irrelevant at the
# claimed precision).
#
# Outputs: full report on stdout + route4_census.json next to this file.

import json
import math
import os
import random
import sys
from fractions import Fraction as F

sys.setrecursionlimit(100000)

SHIFT = 520          # outward-rounding grid 2^-SHIFT for interval endpoints
QBITS = 400          # lattice modulus Q = 2^QBITS for the rational proxy
FUZZBITS = 165       # census window enlargement = 2^(FUZZBITS+3) grid units;
                     # the D1 assert in main() ties the certified proxy error
                     # to THAT spent budget (2^-FUZZBITS alone is insufficient)

# ---------------------------------------------------------------------------
# interval arithmetic over Fractions (outward-rounded)
# ---------------------------------------------------------------------------

def _floor_grid(x: F) -> F:
    return F(math.floor(x * (1 << SHIFT)), 1 << SHIFT) if x.denominator.bit_length() > SHIFT + 8 else x

def _ceil_grid(x: F) -> F:
    return F(math.ceil(x * (1 << SHIFT)), 1 << SHIFT) if x.denominator.bit_length() > SHIFT + 8 else x

class IV:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        lo = F(lo)
        hi = F(hi)
        assert lo <= hi, (lo, hi)
        self.lo = _floor_grid(lo)
        self.hi = _ceil_grid(hi)

    # -- basic ops --
    def __add__(a, b):
        b = ivq(b)
        return IV(a.lo + b.lo, a.hi + b.hi)

    __radd__ = __add__

    def __neg__(a):
        return IV(-a.hi, -a.lo)

    def __sub__(a, b):
        b = ivq(b)
        return IV(a.lo - b.hi, a.hi - b.lo)

    def __rsub__(a, b):
        return ivq(b) - a

    def __mul__(a, b):
        b = ivq(b)
        c = (a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi)
        return IV(min(c), max(c))

    __rmul__ = __mul__

    def __truediv__(a, b):
        b = ivq(b)
        assert b.lo > 0 or b.hi < 0, "division by interval containing 0"
        c = (a.lo / b.lo, a.lo / b.hi, a.hi / b.lo, a.hi / b.hi)
        return IV(min(c), max(c))

    def __rtruediv__(a, b):
        return ivq(b) / a

    # -- certified comparisons (True only when certain) --
    def clt(a, b):
        b = ivq(b)
        return a.hi < b.lo

    def cgt(a, b):
        b = ivq(b)
        return a.lo > b.hi

    def width(a):
        return a.hi - a.lo

    def mid(a):
        return (a.lo + a.hi) / 2

    def fstr(a, sig=8):
        # one-sided-safe display: returns "[lo_str, hi_str]" decimals
        return "[%s, %s]" % (dec(a.lo, sig, up=False), dec(a.hi, sig, up=True))

def ivq(x):
    return x if isinstance(x, IV) else IV(F(x))

def dec(x: F, sig=8, up=False):
    """decimal string of Fraction, rounded down (up=False) or up; exact sign handling."""
    if x == 0:
        return "0"
    neg = x < 0
    if neg:
        x = -x
        up = not up
    e = 0
    while x >= 10:
        x /= 10
        e += 1
    while x < 1:
        x *= 10
        e -= 1
    scaled = x * 10 ** (sig - 1)
    n = math.ceil(scaled) if up else math.floor(scaled)
    if n >= 10 ** sig:
        n //= 10
        e += 1
    s = str(n)
    out = s[0] + "." + s[1:] + "e%+d" % e
    return ("-" + out) if neg else out

# ---------------------------------------------------------------------------
# certified constants: ln2, ln(3/2), ln3, delta, theta
# ---------------------------------------------------------------------------

def atanh_recip(q: int, N: int) -> IV:
    """certified enclosure of atanh(1/q), q>=2 integer: N series terms + tail."""
    x = F(1, q)
    x2 = x * x
    s = F(0)
    t = x
    for k in range(N):
        s += t / (2 * k + 1)
        t *= x2
    # tail = sum_{k>=N} x^{2k+1}/(2k+1) < x^{2N+1}/(2N+1) * 1/(1-x^2)
    tail = t / (2 * N + 1) / (1 - x2)
    return IV(s, s + tail)

LN2 = atanh_recip(3, 110) * 2          # ln 2 = 2 atanh(1/3)
LN32 = atanh_recip(5, 75) * 2          # ln(3/2) = 2 atanh(1/5)
LN3 = LN2 + LN32
DELTA = LN3 / LN2                       # log2(3)
THETA = LN32 / LN2                      # {delta} = delta - 1
assert DELTA.width() < F(1, 10 ** 88), DELTA.width()

def exp_iv(x: IV) -> IV:
    """certified exp on a narrow interval; range-reduce by halving, series+tail."""
    M = max(abs(x.lo), abs(x.hi))
    k = 0
    while M > F(1, 2):
        M /= 2
        k += 1
    y = x * F(1, 1 << k) if k else x
    N = 48
    s = IV(1)
    t = IV(1)
    for i in range(1, N):
        t = t * y * F(1, i)
        s = s + t
    # |remainder| <= |y|^N/N! * 2   (|y| <= 1/2)
    rem = F(2, math.factorial(N) * (1 << N))
    s = s + IV(-rem, rem)
    for _ in range(k):
        s = s * s
    return s

def ln_iv(x) -> IV:
    """certified ln of positive rational or interval."""
    x = ivq(x)
    assert x.lo > 0
    # scale into [1,2) by powers of 2 (use midpoint to pick s)
    m = x.mid()
    s = 0
    while m >= 2:
        m /= 2
        s += 1
    while m < 1:
        m *= 2
        s -= 1
    u = x * F(1, 1 << s) if s >= 0 else x * (1 << (-s))
    # ln u = 2 atanh((u-1)/(u+1)), |arg| <= 1/3 for u in [1/2, 2]
    a = (u - 1) / (u + 1)
    assert max(abs(a.lo), abs(a.hi)) < F(35, 100)
    N = 90
    a2 = a * a
    ssum = IV(0)
    t = IV(a.lo, a.hi)
    for kk in range(N):
        ssum = ssum + t * F(1, 2 * kk + 1)
        t = t * a2
    tailmag = F(35, 100) ** (2 * N + 1) * F(1, 2 * N + 1) * F(9, 8)
    ssum = ssum + IV(-tailmag, tailmag)
    return ssum * 2 + LN2 * s

def pow2_iv(y: IV) -> IV:
    return exp_iv(y * LN2)

def pow_iv(base: IV, expo: IV) -> IV:
    return exp_iv(expo * ln_iv(base))

def delta_pow(m: int) -> IV:
    r = IV(1)
    b = DELTA
    e = m
    while e:
        if e & 1:
            r = r * b
        b = b * b
        e >>= 1
    return r

# ---------------------------------------------------------------------------
# exact lattice enumeration: minimal k >= 1 with (k*P mod Q) in [a, b]
# ---------------------------------------------------------------------------

def min_k(P: int, Q: int, a: int, b: int):
    """minimal k >= 1 with (k*P) % Q in [a, b]; None if no such k. 0<=a<=b<Q."""
    assert 0 <= a <= b < Q
    P %= Q
    if P == 0:
        return 1 if a == 0 else None
    # direct: k*P in [a, b] without wrap
    k0 = max(1, -(-a // P))
    if k0 * P <= b:
        return k0
    # not returned => b - a < P (a>=1: b < ceil(a/P)P < a+P; a=0: b < P),
    # so below each j-shifted window [jQ+a, jQ+b] contains at most one multiple.
    # wrapped: k*P = j*Q + r, r in [a,b], j >= 1; per j at most one k;
    # existence for given j  <=>  (-(j*Q + a)) mod P <= b - a
    #                        <=>  (j*Qp + c0) mod P in [0, b-a],
    # with Qp = (-Q) mod P, c0 = (-a) mod P.
    Qp = (-Q) % P
    c0 = (-a) % P
    w = b - a
    lo = (-c0) % P
    hi = (w - c0) % P
    cands = []
    if lo <= hi:
        cands.append(min_k(Qp, P, lo, hi))
    else:
        cands.append(min_k(Qp, P, lo, P - 1))
        cands.append(min_k(Qp, P, 0, hi))
    js = [j for j in cands if j is not None]
    if not js:
        return None
    j = min(js)
    k = -(-(j * Q + a) // P)  # ceil((jQ+a)/P)
    assert a <= k * P - j * Q <= b
    return k

def next_hit(P, Q, A, B, Kcur):
    """smallest K > Kcur with (K*P) % Q in [A, B]; None if none exists."""
    rc = (Kcur * P) % Q
    lo = (A - rc) % Q
    hi = (B - rc) % Q
    if lo <= hi:
        d = min_k(P, Q, lo, hi)
    else:
        d1 = min_k(P, Q, lo, Q - 1)
        d2 = min_k(P, Q, 0, hi)
        ds = [d for d in (d1, d2) if d is not None]
        d = min(ds) if ds else None
    return None if d is None else Kcur + d

def selftest_lattice(trials=4000, seed=7):
    rng = random.Random(seed)
    for t in range(trials):
        Q = rng.randint(2, 500)
        P = rng.randint(0, 2 * Q)
        a = rng.randint(0, Q - 1)
        b = rng.randint(a, Q - 1)
        # brute force minimal k
        brute = None
        for k in range(1, 3 * Q + 2):
            if a <= (k * P) % Q <= b:
                brute = k
                break
        got = min_k(P, Q, a, b)
        assert got == brute, (P, Q, a, b, got, brute)
        # successor test
        Kc = rng.randint(0, 2 * Q)
        bruteN = None
        for K in range(Kc + 1, Kc + 3 * Q + 2):
            if a <= (K * P) % Q <= b:
                bruteN = K
                break
        gotN = next_hit(P, Q, a, b, Kc)
        assert gotN == bruteN, (P, Q, a, b, Kc, gotN, bruteN)
    # a few structured edge cases
    for (P, Q) in [(6, 12), (8, 12), (5, 25), (0, 7), (7, 7), (1, 2)]:
        for a in range(Q):
            for b in range(a, Q):
                brute = None
                for k in range(1, 3 * Q + 2):
                    if a <= (k * P) % Q <= b:
                        brute = k
                        break
                assert min_k(P, Q, a, b) == brute, (P, Q, a, b)
    return True

# ---------------------------------------------------------------------------
# rational proxy for theta and certified CF prefix
# ---------------------------------------------------------------------------

Q_MOD = 1 << QBITS
P_NUM = None  # set in main

def cf_common_prefix(x: F, y: F, maxterms=200):
    """CF terms shared by rationals x and y (certified CF prefix of any value between)."""
    out = []
    for _ in range(maxterms):
        ax, ay = x.numerator // x.denominator, y.numerator // y.denominator
        if ax != ay:
            break
        out.append(ax)
        fx, fy = x - ax, y - ay
        if fx == 0 or fy == 0:
            break
        x, y = 1 / fx, 1 / fy
    return out

def convergents(cf):
    ps, qs = [], []
    p0, q0, p1, q1 = 1, 0, cf[0], 1
    ps.append(p1)
    qs.append(q1)
    for a in cf[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        ps.append(p1)
        qs.append(q1)
    return ps, qs

# ---------------------------------------------------------------------------
# SdW cycle-side quantities (Lemma 7): c_m, r_m, U(K, m)
# ---------------------------------------------------------------------------

X0 = 2 ** 71 - 1

def sdw_cm_rm(m: int):
    dm = delta_pow(m)
    r_m = (DELTA - 1) / (dm - 1)
    b = (1 + F(1, X0)) * pow2_iv(IV(-1) / DELTA)
    e1 = (IV(m) / DELTA) * (DELTA - 1) / (dm - 1)
    e2 = DELTA / (DELTA - 1) - IV(m) / (dm - 1)
    c_m = pow2_iv(e1) * pow_iv(b, e2)
    return c_m, r_m

def U_of(K: int, m: int, c_m: IV, r_m: IV) -> IV:
    return IV(m) * c_m * pow2_iv(-(r_m * K))

# ---------------------------------------------------------------------------
# census machinery
# ---------------------------------------------------------------------------

RHIN_C = exp_iv(IV(F(-133, 10)) * IV(F(46057, 100000)))   # e^{-13.3*0.46057}

def candidate_check(K: int, m: int, c_m, r_m):
    """certified evaluation of the wedge margin condition at K (fixed m).
    Returns dict or None (None = certified NOT a candidate)."""
    t = THETA * K
    n0 = math.floor(t.mid())
    # certify floor: t in (n0, n0+1)
    assert IV(n0).clt(t) and t.clt(IV(n0 + 1)), "floor ambiguous"
    L = n0 + 1                      # L = ceil(K*theta)
    A = K + L                       # A = K + L = ceil(K*delta)
    eta = IV(L) - t                 # 1 - {K delta} = ceil - value
    assert eta.lo > 0
    Lam = eta * LN2                 # Lambda = A ln2 - K ln3
    cor5 = F(m, X0)                 # margin allowance m/X0 (exact rational)
    u = U_of(K, m, c_m, r_m)
    # branch: which bound is smaller (certified; if ambiguous keep both)
    if u.cgt(cor5):
        bound = ivq(cor5)
        branch = "Cor5"
    elif u.clt(cor5):
        bound = u
        branch = "U"
    else:
        bound = IV(min(u.lo, cor5), min(u.hi, F(cor5)))
        branch = "min-ambig"
    if Lam.clt(bound):
        ok = True
    elif Lam.cgt(bound):
        ok = False
    else:
        raise AssertionError("margin comparison ambiguous at K=%d m=%d" % (K, m))
    if not ok:
        return None
    # Rhin lower bound must hold (true bound; assert, never filters)
    rhin = RHIN_C * exp_iv(ln_iv(IV(K)) * F(-133, 10))
    assert rhin.clt(Lam), "Rhin bound violated?!"
    return dict(K=K, A=A, L=L, eta=eta, Lam=Lam, branch=branch, U=u)

def greedy_label(K, qs, names):
    out = []
    rem = K
    for q, nm in sorted(zip(qs, names), reverse=True):
        if q <= 0:
            continue
        c = rem // q
        if c:
            out.append((c, nm, q))
            rem -= c * q
        if rem == 0:
            break
    s = " + ".join(("%d*%s" % (c, nm)) if c > 1 else nm for c, nm, _ in out)
    return s + ((" + %d" % rem) if rem else "")

def enumerate_census(mlist, klow_map, report_lists_for):
    global P_NUM
    results = {}
    for m in mlist:
        c_m, r_m = sdw_cm_rm(m)
        # ceiling: K < 1.4784 * m * delta^m  (conservative: use hi endpoint)
        ceil_iv = IV(F(14784, 10000)) * m * delta_pow(m)
        Kmax = math.floor(ceil_iv.hi)
        # D1/D2 range check: both certificates quantify over K <= 2^79 only
        assert Kmax <= 1 << 79, "census range exceeds the certified fuzz cap"
        Klow = klow_map(m)
        eps0 = F(m, X0) / LN2.lo          # >= true m/(X0 ln2)
        # enumeration threshold with fuzz slack (enlarged; exact filter after)
        Ehi = Q_MOD - 1
        Elo = Q_MOD - (math.floor(eps0 * Q_MOD) + (1 << (FUZZBITS + 3)))
        cands = []
        checked = 0
        K = Klow - 1
        while True:
            K = next_hit(P_NUM, Q_MOD, Elo, Ehi, K)
            if K is None or K > Kmax:
                break
            checked += 1
            r = candidate_check(K, m, c_m, r_m)
            if r is not None:
                cands.append(r)
        results[m] = dict(Klow=Klow, Kmax=Kmax, ceil=ceil_iv, count=len(cands),
                          checked=checked, cands=cands)
    return results

# ---------------------------------------------------------------------------
# twin checks (exact integers) + mirrored census condition
# ---------------------------------------------------------------------------

def twin_orbit_3nm1(n0):
    """orbit of odd n under 3n-1 shortcut; returns (k, A, bs) when it cycles to n0."""
    n = n0
    bs = []
    b = 0
    k = 0
    while True:
        bs.append(b)
        v = 3 * n - 1
        a = 0
        while v % 2 == 0:
            v //= 2
            a += 1
        n = v
        b += a
        k += 1
        if n == n0:
            return k, b, bs

def twin_checks():
    out = []
    for n0, m in [(1, 1), (5, 1), (17, 2)]:
        k, A, bs = twin_orbit_3nm1(n0)
        S = sum(3 ** (k - 1 - i) * 2 ** bs[i] for i in range(k))
        lhs = n0 * 3 ** k
        rhs = n0 * 2 ** A + S
        assert lhs == rhs, (n0, k, A, S)
        assert 3 ** k > 2 ** A
        # mirrored census condition: {K delta} * ln2 = Lambda_twin < m / x_min
        t = THETA * k
        fl = math.floor(t.mid())
        assert IV(fl).clt(t) and t.clt(IV(fl + 1))
        frac = t - fl
        lam_twin = (IV(k) * LN3 - IV(A) * LN2)     # = Kln3 - Aln2 > 0 on twin side
        # consistency: lam_twin == (1 - eta)... check equals frac*ln2 - (A - K - fl)*ln2
        cond = lam_twin.clt(F(m, n0))
        out.append(dict(n0=n0, k=k, A=A, m=m, S=S, delta_int=3 ** k - 2 ** A,
                        lam=lam_twin, passes=cond))
        assert cond, "twin cycle fails mirrored Cor-5?!"
    return out

# ---------------------------------------------------------------------------
# Gersonides / {2,3} two-unit equation exact enumeration
# ---------------------------------------------------------------------------

def unit23():
    """all x = s*2^a*3^b (|a|,|b|<=60) with y=1-x also a {2,3}-unit; exact."""
    sols = set()
    for a in range(-60, 61):
        for b in range(-60, 61):
            for s in (1, -1):
                x = F(s * 3 ** max(b, 0) * 2 ** max(a, 0),
                      3 ** max(-b, 0) * 2 ** max(-a, 0))
                y = 1 - x
                if y == 0:
                    continue
                num, den = abs(y.numerator), y.denominator
                for p in (2, 3):
                    while num % p == 0:
                        num //= p
                    while den % p == 0:
                        den //= p
                if num == 1 and den == 1:
                    sols.add((x, y))
    return sorted(sols)

def smooth_adjacent(limit=10 ** 7):
    sm = set()
    p = 1
    while p <= limit:
        q = p
        while q <= limit:
            sm.add(q)
            q *= 3
        p *= 2
    return sorted(n for n in sm if n + 1 in sm)

# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    global P_NUM
    print("== self-test: exact lattice enumerator ==")
    assert selftest_lattice()
    print("   PASS (4000 random + exhaustive edge cases vs brute force)")

    # rational proxy for theta
    tmid = THETA.mid()
    P_NUM = math.floor(tmid * Q_MOD)
    err = abs(F(P_NUM, Q_MOD) - tmid) + THETA.width()
    # |K theta - K P/Q| < 2^79 * (err + 2^-QBITS) < 2^-FUZZBITS
    assert F(2 ** 79) * (err + F(1, Q_MOD)) < F(1, 1 << FUZZBITS)
    # D1 (cen1 hygiene repair): enumerate_census enlarges its window by exactly
    # 2^(FUZZBITS+3) grid units on the Q_MOD grid, i.e. 2^(FUZZBITS+3-QBITS) in
    # fractional units -- the certified scaled fuzz must fit THAT spent budget.
    # The assert above alone is insufficient: 2^79 * 2^-FUZZBITS * Q_MOD =
    # 2^235 >> 2^168; the run was sound only via the sharper actual width.
    assert F(2 ** 79) * (err + F(1, Q_MOD)) * Q_MOD < F(1 << (FUZZBITS + 3)), \
        "certified proxy fuzz exceeds the census window enlargement budget"
    print("theta = delta - 1 enclosure width %s ; proxy P/2^%d certified to 2^-%d at K<2^79"
          % (dec(THETA.width(), 3, up=True), QBITS, FUZZBITS))
    print("D1 fuzz budget: scaled fuzz 2^79*err*Q <= %s grid units < 2^%d window enlargement"
          % (dec(F(2 ** 79) * (err + F(1, Q_MOD)) * Q_MOD, 3, up=True), FUZZBITS + 3))

    # certified CF prefix of theta and named denominators
    cf = cf_common_prefix(THETA.lo, THETA.hi, 80)
    assert cf[0] == 0
    print("CF(theta) certified prefix (%d terms): %s..." % (len(cf), cf[:24]))
    ps, qs = convergents(cf)   # theta = [0; a1, a2, ...]; denominators = delta's q_j
    # delta and theta share denominators q_j; match the tree's pinned integers
    qp = 205632218873398596256
    q41 = 77692117359936589403
    qpp = 7941964418702608664581          # tree's "next rung" q''
    assert qs.index(q41) == 41 and qs.index(qp) == 43, \
        "tree convergents not at expected CF indices"
    j41, j43 = 41, 43
    q42, q44, q45 = qs[42], qs[44], qs[45]
    # q'' is NOT a convergent: it is the semiconvergent q_43 + q_44
    assert qpp not in qs and qpp == qs[43] + qs[44]
    names = {q: "q%d" % jj for jj, q in enumerate(qs)}
    print("matched tree q_41, q_43 at my CF indices 41/43 (indexing agrees with tree)")
    print("q42 = %d (lower); q44 = %d (lower, a_44 = %d); q45 = %d (upper)"
          % (q42, q44, cf[44], q45))
    print("tree's next rung q'' = %d = q43 + q44: a SEMICONVERGENT (one-sided best"
          " approximant), not a convergent -- digest's 'next upper convergent' is loose" % qpp)

    # D2 (cen1 hygiene repair): wraparound guard. The census window [Elo, Q-1]
    # sits at the TOP of the grid; a true candidate with {K theta} within the
    # proxy fuzz of 1 would have its residue wrap past Q to ~0 and be MISSED
    # (a false negative the exact refilter cannot catch). Excluded by best
    # approximation: for K <= 2^79 < q_{J+1}, ||K theta|| >= ||q_J theta||
    # with q_J the largest convergent denominator <= 2^79, so {K theta} <=
    # 1 - ||q_J theta|| stays clear of the wrap by more than the spent fuzz.
    KCAP = 1 << 79
    J = max(j for j, qv in enumerate(qs) if qv <= KCAP)
    assert qs[J + 1] > KCAP, "need q_{J+1} > 2^79 for the best-approx bound"
    dJ = IV(ps[J]) - THETA * qs[J]           # p_J - q_J*theta (sign-constant)
    assert dJ.lo > 0 or dJ.hi < 0, "sign flip -- widen THETA enclosure"
    min_norm = min(abs(dJ.lo), abs(dJ.hi))
    fuzz_frac = F(1 << (FUZZBITS + 3), Q_MOD)    # fractional budget spent
    assert min_norm > fuzz_frac, "wraparound not excluded"
    # cross-check vs the independent certification (H4 spec: >= 5.758e-25)
    assert min_norm > F(575, 10 ** 27), min_norm
    print("D2 wraparound guard: q_%d = %d <= 2^79 < q_%d;" % (J, qs[J], J + 1))
    print("   certified min ||K theta|| >= %s over K <= 2^79  (fuzz budget %s)"
          % (dec(min_norm, 6, up=False), dec(fuzz_frac, 3, up=True)))

    # -- corner-cell certified data ------------------------------------------
    print("\n== corner cell (m = 92, K = q') certified data ==")
    t = THETA * qp
    Lq = math.floor(t.mid()) + 1
    A = qp + Lq
    eta = IV(Lq) - t
    ratio = eta / qp
    lam = eta * LN2
    print("K  = q' = %d" % qp)
    print("A  = K+L = ceil(K delta) = %d  (L = %d)" % (A, Lq))
    print("eta = A - K*delta = 1-{K delta} in %s" % eta.fstr(10))
    print("eta/K = p'/q' - delta in %s" % ratio.fstr(10))
    # cross-check vs tree stall certificate enclosure [6.24468e-43, 6.24469e-43]
    tree_lo, tree_hi = F(624468, 10 ** 6) * F(1, 10 ** 42), F(624469, 10 ** 6) * F(1, 10 ** 42)
    assert ratio.lo > tree_lo * F(999999, 1000000) and ratio.hi < tree_hi * F(1000001, 1000000)
    inside = (ratio.lo >= tree_lo) and (ratio.hi <= tree_hi)
    print("   cross-check vs tree enclosure [6.24468e-43, 6.24469e-43]: %s"
          % ("INSIDE" % () if inside else "OVERLAPS (rounding at print grain)"))
    print("Lambda(q') = eta * ln2 in %s   [digest's 4.33e-43 was eta/K * ln2 -- units slip]"
          % lam.fstr(10))
    c92, r92 = sdw_cm_rm(92)
    u_corner = U_of(qp, 92, c92, r92)
    print("U(q',92) in %s ; m/X0 = %s ; c_92 in %s"
          % (u_corner.fstr(6), dec(F(92, X0), 6, up=True), c92.fstr(8)))

    # log2 of Delta = 2^A - 3^K for the corner (certified via eta)
    # Delta = 2^A (1 - 2^-eta); log2 Delta = A + log2(1 - 2^-eta)
    one_m = 1 - pow2_iv(-eta)
    log2_delta = IV(A) + ln_iv(one_m) / LN2
    print("log2(Delta) in %s ; Delta has ~%s decimal digits (float est)"
          % (log2_delta.fstr(8), "%.3e" % (float(log2_delta.mid()) * math.log10(2))))

    # anchored-word count at the corner: N_words = C(A-1, K-1)
    x = F(qp - 1, A - 1)
    H = -(IV(x) * ln_iv(IV(x)) + IV(1 - x) * ln_iv(IV(1 - x))) / LN2
    lw = IV(A - 1) * H
    lw_lo = lw.lo - F(A).numerator.bit_length()  # -log2(A) slack for the lower bound
    print("log2 #anchored words = log2 C(A-1,K-1) in [%s, %s] bits"
          % (dec(F(lw_lo), 8, up=False), dec(lw.hi, 8, up=True)))

    # -- vacuity table ---------------------------------------------------------
    print("\n== counting bounds vs trivial enumeration (n = K terms, r = 2) ==")
    n = qp
    # ESS: exp((6n)^{3n} * 3): report log2(ln bound) = log2(3) + 3n*log2(6n)
    l2_ln_ess = math.log2(3) + 3 * n * math.log2(6 * n)
    print("ESS 2002: count <= exp(3*(6K)^{3K}); log2(ln bound) ~ %.4e  (i.e. exp(2^%.2f))"
          % (l2_ln_ess, math.log2(l2_ln_ess)))
    # AV: (8n)^{4n^4(n+r+1)}: log2 = 4n^4(n+3) log2(8n)  -- exact integer part
    E_av = 4 * n ** 4 * (n + 3)
    l2_av = E_av * math.log2(8 * n)
    print("AV 2009 : count <= (8K)^{4K^4(K+3)}; log2(bound) ~ %.4e  (~2^(1.2e105))" % l2_av)
    print("trivial : #anchored words = C(A-1,K-1) ~ 2^%.4e" % float(lw.mid()))
    print("dynamics: per fixed (K, L, x): count in {0, 1}  (orbit determinism)")
    print("ESS/words log-log gap: ln(ESS)/ln(words) ~ 2^%.1f" %
          (math.log2(l2_ln_ess) - math.log2(float(lw.mid()) * math.log(2) if False else float(lw.mid())) ))

    print("\nsmall-k uniform vacuity (n = k, r = 2; words = C(ceil(k delta)-1, k-1)):")
    print("  k | words (exact) | log2 AV bound | log2 ESS bound=log2(e)*3(6k)^{3k}")
    for k in range(1, 13):
        A_k = k + math.floor((THETA * k).mid()) + 1
        words = math.comb(A_k - 1, k - 1)
        l2av = 4 * k ** 4 * (k + 3) * math.log2(8 * k)
        l2ess = math.log2(math.e) * 3 * (6 * k) ** (3 * k)
        print("  %2d | %13d | %11.3e | %.3e" % (k, words, l2av, l2ess))

    # BS n=2 and the {2,3} pair equation
    print("\n== n = 2 layer: x + y = 1 in the rank-2 group <±2,3> ==")
    sols = unit23()
    print("exact solutions found (|exponents|<=60): %d" % len(sols))
    adj = smooth_adjacent()
    print("adjacent {2,3}-smooth pairs up to 1e7: %s (Gersonides: complete list)" %
          ", ".join("(%d,%d)" % (n, n + 1) for n in adj))
    print("Beukers-Schlickewei bound (rank 2): 2^24 = %d ; exhaustion gap factor ~%.0f"
          % (2 ** 24, 2 ** 24 / len(sols)))

    # -- census ---------------------------------------------------------------
    print("\n== certified census of the wedge cross-sections ==")

    def klow_map(m):
        if m <= 100:
            return qp
        if m <= 124:
            return q41
        raise ValueError

    mlist = list(range(92, 106))
    res = enumerate_census(mlist, klow_map, report_lists_for={92, 93})
    tot = 0
    print("  m | K_low (grade)        | ceil(m) hi        | candidates | (heuristic exp.)")
    for m in mlist:
        r = res[m]
        # equidistribution expectation (float, marked): eps0*(K* - Klow) + tail
        c_m, r_m = sdw_cm_rm(m)
        eps0f = m / (float(X0) * math.log(2))
        rf = float(r_m.mid())
        Kstar = math.log2(float(X0) * float(c_m.mid())) / rf
        Kst = min(max(Kstar, r["Klow"]), r["Kmax"])
        expct = eps0f * max(0.0, Kst - r["Klow"]) + \
            (m * float(c_m.mid()) / math.log(2)) * (2 ** (-rf * Kst) - 2 ** (-rf * r["Kmax"])) / (rf * math.log(2))
        grade = "21'-cert m=92; range a1h_1" if m <= 100 else "a1h_1 printed row"
        print("%4d | %.6e (%s) | %.6e | %10d | (%.1f)"
              % (m, r["Klow"], grade[:14], float(r["ceil"].hi), r["count"], expct))
        tot += r["count"]
    print("total candidate cells m=92..105: %d" % tot)

    for m in (92, 93):
        print("\n-- full candidate list, m = %d --" % m)
        for c in res[m]["cands"]:
            lbl = greedy_label(c["K"], qs, [names[q] for q in qs])
            print("  K = %d = %s" % (c["K"], lbl))
            print("      A = %d ; eta in %s ; Lambda in %s ; branch %s"
                  % (c["A"], c["eta"].fstr(6), c["Lam"].fstr(6), c["branch"]))

    # growth ratios
    print("\ncensus growth N(m+1)/N(m): ", end="")
    print(", ".join("%.2f" % (res[m + 1]["count"] / max(1, res[m]["count"]))
                    for m in mlist[:-1]))
    print("(delta = %.4f; growth law ~delta per unit m once counts are large)" %
          float(DELTA.mid()))

    # -- twin checks ------------------------------------------------------------
    print("\n== twin (3n-1) checks: exact identities + mirrored margin ==")
    for tw in twin_checks():
        print("  n0=%2d: (m,K,A)=(%d,%d,%d); n(3^K-2^A)=%d=S exact; Lambda_twin in %s < m/x_min=%s PASS"
              % (tw["n0"], tw["m"], tw["k"], tw["A"], tw["delta_int"] * tw["n0"],
                 tw["lam"].fstr(5), dec(F(tw["m"], tw["n0"]), 4, up=True)))
    # census sign-blindness guard: the census condition (upper side) FAILS on twins
    for n0, kk in [(1, 1), (5, 2), (17, 7)]:
        t = THETA * kk
        fl = math.floor(t.mid())
        eta_up = IV(fl + 1) - t
        lamu = eta_up * LN2
        m_tw = 1 if n0 in (1, 5) else 2
        print("  upper-side census condition at twin (K=%d): Lambda_up in %s vs m/x=%s -> %s"
              % (kk, lamu.fstr(4), dec(F(m_tw, n0), 4, up=True),
                 "would PASS (K=1 trivial-cycle shape)" if lamu.clt(F(m_tw, n0)) else "FAILS (as it must: twin is lower-side)"))

    # feasibility numbers (float, marked)
    print("\n== per-cell verification feasibility (float estimates, marked) ==")
    xc = 5.1825e7 * 92 ** 2 * float(delta_pow(92).mid())
    print("x_min window (m=92 row): (2^71-1, %.4e) ~ 2^%.1f candidates" % (xc, math.log2(xc)))
    print("orbit-check sweep ~ 2^%.1f starts vs Barina record 2^71: factor 2^%.1f"
          % (math.log2(xc), math.log2(xc) - 71))
    print("single candidate-cycle verification at the corner: A = %.3e ~ 2^%.1f steps"
          % (float(A), math.log2(float(A))))
    print("row cost growth: x_ceil(m) ~ delta^m: +%.4f bits/m" % math.log2(float(DELTA.mid())))

    # JSON dump
    out = dict(
        theta_lo=str(THETA.lo), theta_hi=str(THETA.hi),
        qprime=qp, q41=q41, q42=q42, q44=q44,
        corner=dict(K=qp, A=A, eta=[str(eta.lo), str(eta.hi)],
                    ratio=[str(ratio.lo), str(ratio.hi)],
                    lam=[str(lam.lo), str(lam.hi)],
                    log2_words=[str(F(lw_lo)), str(lw.hi)]),
        census={str(m): dict(Klow=res[m]["Klow"], Kmax=res[m]["Kmax"],
                             count=res[m]["count"],
                             cands=[dict(K=c["K"], A=c["A"],
                                         eta=[dec(c["eta"].lo, 8), dec(c["eta"].hi, 8, up=True)],
                                         branch=c["branch"]) for c in res[m]["cands"]])
                for m in mlist},
    )
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "route4_census.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1, default=str)
    print("\nJSON written: %s" % path)

if __name__ == "__main__":
    main()
