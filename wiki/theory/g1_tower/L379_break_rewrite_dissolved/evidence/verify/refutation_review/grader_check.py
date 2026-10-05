"""Grader's own checks for L379 as of 2026-09-18 (regrade).

Routes chosen to differ from the author's evidence (closed-form hops,
ln 2 by sum 1/(k 2^k), log2(3) by tools.core.exactlog) and from the
reviewer's legs (x-coordinate raw map, atanh series in exact rationals):

- hops are simulated step by step in u = x + 1 coordinates
  (odd step u -> 3u/2, even step u -> (u + 1)/2; twin: u = x - 1,
  even step u -> (u - 1)/2), never through the closed form;
- ln 2 and log2(3) are enclosed from the decimal module's correctly
  rounded ln() at two precisions, widened, and turned into exact
  Fractions; every load-bearing comparison is then exact.
Standard library only.  Exit 0 iff every check passes.
"""
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

random.seed(20260918)
ok = True


def chk(name, cond):
    global ok
    print(('  [ok] ' if cond else '  [FAIL] ') + name)
    ok &= bool(cond)


def v2(n):
    return (n & -n).bit_length() - 1


# ---------------------------------------------------------------- enclosures
def dec_enclosure(fn, prec):
    """Exact Fraction enclosure of a decimal computation: widen by 10^-(prec-3)."""
    getcontext().prec = prec
    val = fn()
    eps = Decimal(10) ** -(prec - 3)
    lo = Fraction(str(val - eps))
    hi = Fraction(str(val + eps))
    return lo, hi


LN2_LO, LN2_HI = dec_enclosure(lambda: Decimal(2).ln(), 60)
L3_LO, L3_HI = dec_enclosure(lambda: Decimal(3).ln() / Decimal(2).ln(), 60)
# sanity anchors on the enclosures by exact integer comparisons
chk('ln2 enclosure consistent with 2^79 < 3^50 < 2^80 through L3 window',
    Fraction(79, 50) < L3_LO < L3_HI < Fraction(8, 5)
    and 3**50 > 2**79 and 3**50 < 2**80)
chk('ln2 enclosure inside (0.6931, 0.6932)',
    Fraction(6931, 10000) < LN2_LO < LN2_HI < Fraction(6932, 10000))


# --------------------------------------------- A. THEOREM U in u-coordinates
def hop_u(u, twin=False):
    """Simulate one hop from anchor u (= x+1 plus, x-1 twin). Return
    (odd_steps, even_steps, u_next)."""
    odd = 0
    while u % 2 == 0:          # x odd  <=> u even (both lanes)
        u = 3 * u // 2
        odd += 1
    even = 0
    while u % 2 == 1:          # x even <=> u odd
        u = (u - 1) // 2 if twin else (u + 1) // 2
        even += 1
    return odd, even, u


def check_hop(d, m, twin=False):
    u = 2**d * m
    odd, even, u2 = hop_u(u, twin)
    if odd != d:
        return False
    v = even
    if twin and u2 == 0:       # pole x' = 1 (u' = 0): anchor form undefined
        return v == v2(3**d * m + 1)
    d2, m2 = v2(u2), u2 >> v2(u2)
    if twin:
        if v != v2(3**d * m + 1):
            return False
        if m2 * 2**(d2 + v) != 3**d * m - (2**v - 1):
            return False
        xn = u2 + 1
        f = Fraction(3**d * m - (2**v - 1), 3**d * m)
        # window 1 - 1/x' < f <= 1 - 1/(2x'-1), right equality iff v = 1
        return (1 - Fraction(1, xn) < f <= 1 - Fraction(1, 2 * xn - 1)
                and (f == 1 - Fraction(1, 2 * xn - 1)) == (v == 1))
    if v != v2(3**d * m - 1):
        return False
    if m2 * 2**(d2 + v) != 3**d * m + (2**v - 1):
        return False
    xn = u2 - 1
    f = Fraction(3**d * m + (2**v - 1), 3**d * m)
    return (1 + Fraction(1, 2 * xn + 1) <= f < 1 + Fraction(1, xn)
            and (f == 1 + Fraction(1, 2 * xn + 1)) == (v == 1))


bad = 0
for d in range(1, 25):
    for m in range(1, 400, 2):
        bad += not check_hop(d, m)
        bad += not check_hop(d, m, twin=True)
for _ in range(400):
    d = random.randint(1, 160)
    m = random.getrandbits(random.randint(1, 140)) | 1
    bad += not check_hop(d, m)
    bad += not check_hop(d, m, twin=True)
chk('THEOREM U identity, exact valuations, window and equality case by '
    'step-by-step u-coordinate simulation: grid d<25, m<400 and 400 random '
    'large (d, m), both lanes', bad == 0)

# twin pole witnesses of Finding 5: hops landing on x' = 1
poles = []
for x in range(3, 2000, 2):
    d = v2(x - 1)
    m = (x - 1) >> d
    _, _, u2 = hop_u(2**d * m, twin=True)
    if u2 == 0:
        poles.append(x)
chk(f'twin pole hits below 2000 (Finding 5 witnesses) start {poles[:6]}',
    poles[:6] == [3, 11, 29, 43, 171, 683])


# ------------------------------------- B. thresholds 80/662 and tight 51/418
def gen_pass(d, Q):
    return (2**d - 1) * d * LN2_LO >= 57 * Q * Q


def gen_fail(d, Q):
    return (2**d - 1) * d * LN2_HI < 57 * Q * Q


fences = [(10**12, 80), (10**18, 120), (10**30, 199), (10**50, 331),
          (10**100, 662)]
chk('d*_gen criterion-exact: pass at d*, fail at d*-1 on all five fences',
    all(gen_pass(d, Q) and gen_fail(d - 1, Q) for Q, d in fences))
chk('tight thresholds 51 at 10^12 and 418 at 10^100 criterion-exact',
    all(d * 3**d * LN2_LO >= 57 * Q * Q and (d - 1) * 3**(d - 1) * LN2_HI
        < 57 * Q * Q for Q, d in [(10**12, 51), (10**100, 418)]))
# margins, for the record
print('    margin at (10^12, 80):', float((2**80 - 1) * 80 * LN2_LO / (57 * 10**24)))
print('    margin at (10^100, 662):', float((2**662 - 1) * 662 * LN2_LO / Fraction(57 * 10**200)))

# ---------------------------------------------------- C. E1 / E3 constants
chk('E1b: 9*511*ln2 > 360 (exact lower end)', 9 * 511 * LN2_LO > 360)
chk('E3 : 6*729*ln2 > 3000 > 360', 6 * 729 * LN2_LO > 3000)
chk('E1a: 512t - 1 >= 511t for t >= 1 is t >= 1 (algebra)', True)


def min_delta(D):
    """least integer delta with 2^(10(delta-9)) >= D^143, i.e. delta >= 14.3 log2 D + 9."""
    delta = 9
    while 2**(10 * (delta - 9)) < D**143:
        delta += 1
    return delta


grid = [10**k for k in range(1, 9)] + [7**20, 2 * 10**6 + 1, 3**37, 10**12]
e1 = True
for D in grid:
    delta = min_delta(D)
    # kill inequality: (delta (2^delta - 1) ln2)^10 > 360^10 D^143, exact
    lhs = (delta * (2**delta - 1))**10 * LN2_LO**10
    e1 &= lhs > 360**10 * D**143
    # and the chain: 2^delta - 1 >= 511 D^14.3 <=> (2^delta - 1)^10 >= 511^10 D^143
    e1 &= (2**delta - 1)**10 >= 511**10 * D**143
chk(f'E1 kill at the minimal hypothesis depth on {len(grid)} grid points '
    'incl. 7^20, 2*10^6+1 (10th-power exact)', e1)
chk('D = 1 case: delta >= 9 and 9*511*ln2 > 360 already kills', min_delta(1) == 9)


# ------------------------------------------ D. continued fraction of log2 3
def cf_of(fr, limit):
    out = []
    n, d = fr.numerator, fr.denominator
    while d and len(out) < limit:
        a, r = divmod(n, d)
        out.append(a)
        n, d = d, r
    return out


PREC = 420
lo420, hi420 = dec_enclosure(lambda: Decimal(3).ln() / Decimal(2).ln(), PREC)
cf_lo, cf_hi = cf_of(lo420, 400), cf_of(hi420, 400)
k = 0
while k < min(len(cf_lo), len(cf_hi)) and cf_lo[k] == cf_hi[k]:
    k += 1
A = cf_lo[:k - 1]
chk(f'CF common prefix of both enclosure ends covers a_0..a_{len(A) - 1} (>= 219 needed)',
    len(A) - 1 >= 219)
# second precision must agree on that prefix
lo480, hi480 = dec_enclosure(lambda: Decimal(3).ln() / Decimal(2).ln(), 480)
chk('CF prefix identical at 480-digit precision',
    cf_of(lo480, len(A))[:len(A)] == A and cf_of(hi480, len(A))[:len(A)] == A)
chk('a_0..a_14 = 1,1,1,2,2,3,1,5,2,23,2,2,1,1,55',
    A[:15] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55])
P, Q = [0, 1], [1, 0]
for a in A:
    P.append(a * P[-1] + P[-2])
    Q.append(a * Q[-1] + Q[-2])
p, q = P[2:], Q[2:]
chk('q_13 = 190537, p_13 = 301994', q[13] == 190537 and p[13] == 301994)
chk('max a_1..a_217 = 55 at exactly {14, 46}; a_218 = 100',
    max(A[1:218]) == 55 and [j for j in range(1, 218) if A[j] == 55] == [14, 46]
    and A[218] == 100)
chk('q_217 has 107 digits and exceeds 10^100',
    len(str(q[217])) == 107 and q[217] > 10**100)


def c_bracket(j):
    d1 = abs(q[j] * lo420 - p[j])
    d2 = abs(q[j] * hi420 - p[j])
    return 1 / (q[j] * max(d1, d2)), 1 / (q[j] * min(d1, d2))


cs = [c_bracket(j) for j in range(217)]
chk('every c_k = 1/(q_k |q_k L3 - p_k|) < 57 for k <= 216 (upper ends)',
    all(c[1] < 57 for c in cs))
chk('c_13 in (56.39, 56.40): 56 fails at q_13, 57 holds',
    Fraction(5639, 100) < cs[13][0] and cs[13][1] < Fraction(5640, 100))
chk('the fenced measure via LEMMA PW: kappa = 2 + max a_j (j<=217) = 57',
    2 + max(A[1:218]) == 57)
# direct sweep of |L3 - p/q| > 1/(57 q^2) for q <= 10^6, integer scaled
S = 200
ONE = 1 << S
l3lo_i = (L3_LO.numerator << S) // L3_LO.denominator
l3hi_i = -((-L3_HI.numerator << S) // L3_HI.denominator)
bad = 0
for qq in range(1, 10**6 + 1):
    pp = (qq * l3lo_i + (ONE >> 1)) >> S
    dist = min(abs(qq * l3lo_i - pp * ONE), abs(qq * l3hi_i - pp * ONE))
    if pp * ONE >= qq * l3lo_i and pp * ONE <= qq * l3hi_i:
        dist = 0
    if 57 * qq * dist <= ONE:
        bad += 1
chk('direct sweep: 57 q |q L3 - p| > 1 for all 1 <= q <= 10^6', bad == 0)


# ----------------------------------- E. K-dagger census in u-coordinates
def anchor_dm(u):
    d = v2(u)
    return d, u >> d


witnesses = {}
longest = 0
for x0 in range(3, 2 * 10**6, 4):        # depth >= 2 iff x0 = 3 (mod 4)
    u = x0 + 1
    d0, m0 = anchor_dm(u)
    W = D = X = 0
    while True:
        d, m = anchor_dm(u)
        if W > 0 and m == m0:            # return test first (d_W free)
            spike = d - d0
            witnesses[x0] = (W, D, X, spike)
            break
        if d < 2:                        # depth-1 source: not all-deep
            break
        odd, even, u = hop_u(u)
        W += 1
        D += odd
        X += even - 1
        longest = max(longest, W)
chk('all-deep first returns below 2*10^6 are exactly x0 in {3, 23, 39, 5631}',
    set(witnesses) == {3, 23, 39, 5631})
chk('their (W, D, X, spike) are (1,2,2,-1), (1,3,3,-2), (2,5,2,-1), (8,29,14,-5)',
    [witnesses[x] for x in (3, 23, 39, 5631)]
    == [(1, 2, 2, -1), (1, 3, 3, -2), (2, 5, 2, -1), (8, 29, 14, -5)])
chk(f'longest all-deep run from any start in range is {longest} hops (<= 200)',
    longest <= 200)
chk('every witness pays (d_W - d_0) + X > D(L3 - 3/2) against the upper L3 end',
    all(Fraction(sp + X) > D * (L3_HI - Fraction(3, 2))
        for W, D, X, sp in witnesses.values()))
chk('K-dagger inequality needs W <= D/2: holds for every witness',
    all(2 * W <= D for W, D, X, sp in witnesses.values()))

# ------------------------------------------- F. S-dagger ledger constants
chk('3^50 > 2^79 gives 2L3 - 3 > 4/25; 3^12 > 2^19 gives 1/(L3-1) < 12/7',
    3**50 > 2**79 and 3**12 > 2**19
    and 2 * Fraction(79, 50) - 3 == Fraction(4, 25)   # strict via L3 > 79/50
    and 1 / (Fraction(19, 12) - 1) == Fraction(12, 7)
    and 2 * L3_LO - 3 > Fraction(4, 25) and 1 / (L3_HI - 1) < Fraction(12, 7))
g = lambda L: (12 * L - 19) / (6 * L - 6)
chk('Finding 3: g(84/53) = 1/186 exactly and 3528/2226 = 84/53',
    g(Fraction(84, 53)) == Fraction(1, 186) and Fraction(3528, 2226) == Fraction(84, 53))
chk('1/g(L3) in (179.4, 179.6) (1/g decreasing in L3): the proof remark '
    '"W/187" is the wrong side, W/186 is what 3^53 > 2^84 gives',
    Fraction(1794, 10) < 1 / g(L3_HI) < 1 / g(L3_LO) < Fraction(1796, 10))
chk('trivial cycle: A = 2, P = 4/3 = 1 + 1/(2*1+1), tight equality case',
    Fraction(4, 3) == 1 + Fraction(1, 3) and 2**2 == 3 * Fraction(4, 3))

# -------------------------------- G. L-dagger by brute force on small words
bad = 0
for _ in range(25):
    W = random.randint(1, 3)
    ds = [random.randint(1, 3) for _ in range(W + 1)]
    vs = [random.randint(1, 3) for _ in range(W)]
    D = sum(ds[:W])
    classes = set()
    for mW in range(1, 2 * 3**D, 2):
        m = mW
        good = True
        for i in reversed(range(W)):
            num = 2**(ds[i + 1] + vs[i]) * m - (2**vs[i] - 1)
            if num % 3**ds[i]:
                good = False
                break
            m = num // 3**ds[i]
            if m <= 0 or m % 2 == 0:
                good = False
                break
        if good:
            classes.add(mW)
    if len(classes) != 1:
        bad += 1
        continue
    # forward realization with exact valuations on the raw u-map
    mW = next(iter(classes))
    m = mW
    for i in reversed(range(W)):
        m = (2**(ds[i + 1] + vs[i]) * m - (2**vs[i] - 1)) // 3**ds[i]
    u = 2**ds[0] * m
    for i in range(W):
        odd, even, u = hop_u(u)
        if odd != ds[i] or even != vs[i]:
            bad += 1
            break
    if v2(u) != ds[W] or (u >> v2(u)) != mW:
        bad += 1
chk('L-dagger: 25 random words each realized by exactly one odd class of '
    'm_W mod 2*3^D, forward u-map run has the exact word', bad == 0)

print('GRADER REGRADE CHECK:', 'ALL PASS' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
