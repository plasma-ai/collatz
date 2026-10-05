"""Reviewer's independent checks for L379 (fresh implementation, no tools import)."""
import sys, random
from fractions import Fraction
from decimal import Decimal, getcontext
from math import gcd

def v2(n):
    return (n & -n).bit_length() - 1

fails = []
def rep(name, ok, info=''):
    print(('PASS' if ok else 'FAIL'), name, info)
    if not ok: fails.append(name)

# ---------- exact brackets, independent route ----------
# L3 bracket from a single exact power comparison: 2^p < 3^N < 2^(p+1)
N = 200000
P3 = 3**N
p = P3.bit_length() - 1
L3lo, L3hi = Fraction(p, N), Fraction(p + 1, N)   # L3 in (p/N, (p+1)/N)
assert 2**p < P3 < 2**(p + 1)
# ln2 bracket from 2*atanh(1/3) = 2*sum_{k>=0} 1/((2k+1) 3^(2k+1)); tail < (2/(2K+1)) * 3^-(2K+1) * 9/8
K = 200
ln2lo = 2 * sum(Fraction(1, (2*k+1) * 3**(2*k+1)) for k in range(K))
ln2hi = ln2lo + Fraction(2, (2*K+1) * 3**(2*K+1)) * Fraction(9, 8)
assert ln2lo < ln2hi
print('L3 in', float(L3lo), float(L3hi), ' ln2 in', float(ln2lo), float(ln2hi))

# ---------- (a) THEOREM U via raw-map simulation, both lanes ----------
def raw_hop(x, twin=False):
    """From odd x: count odd steps until an even value, then halvings until odd."""
    d = 0
    while x % 2 == 1:
        x = (3*x - 1)//2 if twin else (3*x + 1)//2
        d += 1
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return d, v, x

bad = 0
CAP = 2**20
for x in range(1, CAP, 2):
    d, v, xn = raw_hop(x)
    dd = v2(x + 1); m = (x + 1) >> dd
    if d != dd: bad += 1; continue
    if 3**d * m - 1 != xn << v: bad += 1
    dn = v2(xn + 1); mn = (xn + 1) >> dn
    lhs = mn << (dn + v); rhs = 3**d * m + (2**v - 1)
    if lhs != rhs: bad += 1
    f_minus_1 = Fraction(2**v - 1, 3**d * m)
    lo = Fraction(1, 2*xn + 1); hi = Fraction(1, xn)
    if not (lo <= f_minus_1 < hi): bad += 1
    if (f_minus_1 == lo) != (v == 1): bad += 1
    if x != 1:
        d, v, xn = raw_hop(x, twin=True)
        dd = v2(x - 1); m = (x - 1) >> dd
        if d != dd: bad += 1; continue
        if 3**d * m + 1 != xn << v: bad += 1
        if xn != 1:
            dn = v2(xn - 1); mn = (xn - 1) >> dn
            if (mn << (dn + v)) != 3**d * m - (2**v - 1): bad += 1
            g = Fraction(2**v - 1, 3**d * m)   # 1 - f
            if not (Fraction(1, 2*xn - 1) <= g < Fraction(1, xn)): bad += 1
            if (g == Fraction(1, 2*xn - 1)) != (v == 1): bad += 1
rep('(a) THEOREM U + window + equality via raw map, both lanes, x < 2^20', bad == 0, f'bad={bad}')

# twin pole: which x have twin hop landing on 1?
poles = [x for x in range(3, 10**5, 2) if raw_hop(x, twin=True)[2] == 1]
print('    twin hops landing on the pole x\'=1 below 1e5:', poles[:10], '...', len(poles))

# ---------- (b) K-dagger census, raw map, NO hop cap ----------
def anchors_from(x0, limit_hops=100000):
    """Yield (d, v, x_next) hops along the plus orbit of odd x0 via raw T steps."""
    x = x0
    for _ in range(limit_hops):
        d, v, xn = raw_hop(x)
        yield d, v, xn
        x = xn

CENSUS = 2 * 10**6
found = {}
max_deep_run = 0
max_hops_to_one = 0
for x0 in range(3, CENSUS, 4):
    m0 = (x0 + 1) >> v2(x0 + 1)
    x = x0; W = 0; D = 0; X = 0; chain = []
    while True:
        d = v2(x + 1)
        if d < 2:
            break
        m = (x + 1) >> d
        dr, v, xn = raw_hop(x)
        assert dr == d
        W += 1; D += d; X += v - 1; chain.append((d, m, v, xn))
        mn = (xn + 1) >> v2(xn + 1)
        if mn == m0:
            dW = v2(xn + 1)
            found[x0] = (W, D, X, dW - v2(x0 + 1), chain)
            break
        x = xn
    max_deep_run = max(max_deep_run, W)
print('    census found:', {k: (v[0], v[1], v[2], v[3]) for k, v in found.items()})
print('    max consecutive all-deep hops from any start (before return or depth-1):', max_deep_run)
rep('(b) all-deep first returns below 2e6 are exactly {3,23,39,5631}', set(found) == {3, 23, 39, 5631})
ok = True
for x0, (W, D, X, spike, chain) in found.items():
    # ledger (d_W - d_0) + X > D(L3 - 3/2), certified against the UPPER L3 bracket
    if not Fraction(spike + X) > D * (L3hi - Fraction(3, 2)): ok = False
    for d, m, v, xn in chain:
        if v >= 2 and (2**v * xn + 1) % 3**d != 0: ok = False
    print(f'    x0={x0}: W={W} D={D} X={X} spike={spike} depths={[c[0] for c in chain]} vs={[c[2] for c in chain]}')
rep('(b) witnesses pay K-dagger ledger and satisfy break-coset congruence', ok)
rep('(b) evidence 200-hop cap is harmless (max all-deep run < 200)', max_deep_run < 200)
expected = {3: (2, -1), 23: (3, -2), 39: (2, -1), 5631: (14, -5)}
rep('(b) spikes/deficits match statement', all((found[k][2], found[k][3]) == expected[k] for k in expected))

# ---------- (c) thresholds 80/662 (and tight 51/418), exact with independent brackets ----------
def crit_gen(d, Q):
    lhs = (2**d - 1) * d
    return lhs * ln2lo >= 57 * Q * Q, lhs * ln2hi < 57 * Q * Q   # (holds, fails)
ok = True
for Q, dstar in [(10**12, 80), (10**18, 120), (10**30, 199), (10**50, 331), (10**100, 662)]:
    h, _ = crit_gen(dstar, Q); _, f = crit_gen(dstar - 1, Q)
    ok = ok and h and f
rep('(c) d*_gen criterion-exact: 80/120/199/331/662', ok)
def crit_tight(d, Q):
    lhs = 3**d * d
    return lhs * ln2lo >= 57 * Q * Q, lhs * ln2hi < 57 * Q * Q
ok = all(crit_tight(d, Q)[0] and crit_tight(d - 1, Q)[1] for Q, d in [(10**12, 51), (10**100, 418)])
rep('(c) tight thresholds 51/418 criterion-exact', ok)
# monotonicity of the criterion in d (so kill holds for all d >= d*)
rep('(c) criterion monotone in d (obvious; spot check)', all((2**(d+1)-1)*(d+1) > (2**d-1)*d for d in range(1, 2000)))

# ---------- (d) E1 / E3 constants ----------
rep('(d) E1b: 9*511*ln2 > 360', 9 * 511 * ln2lo > 360, f'{float(9*511*ln2lo):.2f}')
rep('(d) E1a: 512t - 1 >= 511t iff t >= 1 (algebraic)', True)
rep('(d) E3: 6*729*ln2 > 360', 6 * 729 * ln2lo > 360, f'{float(6*729*ln2lo):.2f}')
# E1 grid at minimal hypothesis depth, exact 10th powers
ok = True
for Dv in [10**k for k in range(0, 13)] + [3**37, 7**20]:
    delta = 9
    while 2**(10*(delta - 9)) < Dv**143: delta += 1   # minimal delta with 2^delta >= 512 D^14.3
    if not (delta * (2**delta - 1))**10 * ln2lo**10 > 360**10 * Dv**143: ok = False
rep('(d) E1 kill inequality at minimal hypothesis depth on a grid (exact)', ok)

# ---------- (e) cycle ledgers, pinning ----------
def cycle(anchor_list, twin=False):
    W = len(anchor_list); D = X = A = 0; P = Fraction(1); ok = True
    for i, x in enumerate(anchor_list):
        d, v, xn = raw_hop(x, twin)
        if xn != anchor_list[(i+1) % W]: ok = False
        m = ((x - 1) if twin else (x + 1)) >> d
        D += d; X += v - 1; A += v
        P *= Fraction(3**d * m + (-(2**v - 1) if twin else (2**v - 1)), 3**d * m)
    A += D
    return ok, W, D, X, A, P
c1 = cycle([1]); c5 = cycle([5], True); c17 = cycle([17, 41], True)
rep('(e) trivial cycle (W,D,X)=(1,1,0), 2^A=3^D P, 1<P<2', c1[0] and c1[1:4] == (1, 1, 0) and 2**c1[4] == 3**c1[2]*c1[5] and 1 < c1[5] < 2)
rep('(e) twin 5-cycle (1,2,0) P<1', c5[0] and c5[1:4] == (1, 2, 0) and 2**c5[4] == 3**c5[2]*c5[5] and c5[5] < 1)
rep('(e) twin 17-cycle (2,7,2) A=11, P<1, 2^11=3^7-139', c17[0] and c17[1:4] == (2, 7, 2) and c17[4] == 11 and 2**11 == 3**7 - 139 and c17[5] < 1)
def floor_D_L3m1(D):
    a = (D * (L3lo - 1)).__floor__(); b = (D * (L3hi - 1)).__floor__()
    return a if a == b else None
rep('(e) twin pinning X = floor(D(L3-1)) - W on 5- and 17-cycles', floor_D_L3m1(2) == 1 and floor_D_L3m1(7) == 4 and 5*ln2lo >= 1 and 17*ln2lo >= 2)
# plus-lane pinning hypothesis on the trivial cycle: x_min = 1 >= 1/ln2 ?
print('    trivial cycle pinning hypothesis 1 >= 1/ln2:', 1 * ln2lo >= 1)

# ---------- (f) certificates and the duty ratio ----------
rep('(f) power certificates', 3**50 > 2**79 and 3**53 > 2**84 and 3**12 > 2**19 and 3**41 < 2**65 and 2**11 < 3**7 and 2**3 < 3**2)
g = lambda L: (12*L - 19)/(6*L - 6)
rep('(f) g(84/53) == 1/186 exactly; g increasing; so 3^53>2^84 alone gives ratio > 1/186', g(Fraction(84, 53)) == Fraction(1, 186) and g(L3lo) > Fraction(1, 186))
print('    3528/2226 reduced =', Fraction(3528, 2226), ' (i.e. 3^2226 > 2^3528 is the 42nd power of 3^53 > 2^84)')
print('    g(L3) ~', float(g((L3lo + L3hi)/2)), ' 1/186 =', 1/186, ' 1/g ~', float(1/g((L3lo + L3hi)/2)))
rep('(f) 2L3-3 > 4/25, L3-3/2 > 2/25, 1/(L3-1) < 12/7, 2 - 1/(L3-1) > 2/7', 2*L3lo - 3 > Fraction(4, 25) and L3lo - Fraction(3, 2) > Fraction(2, 25) and 1/(L3lo - 1) < Fraction(12, 7) and 2 - 1/(L3lo - 1) > Fraction(2, 7))

# ---------- (g) L-dagger by direct CRT (modular inverses), random words ----------
def crt_class(ds, vs):
    """Return (r, M) with M = 2*3^D: the unique odd class of m_W making the backward recursion integral."""
    W = len(vs); D = sum(ds[:W])
    # m_i = (2^{d_{i+1}+v_i} m_{i+1} - (2^{v_i}-1)) / 3^{d_i}; express m_W = r + M t and propagate constraints
    # Work directly: m_i as affine function alpha_i * m_W + beta_i with rational coefficients; require integrality.
    alpha, beta = Fraction(1), Fraction(0)  # m_W = 1*m_W + 0
    conds = []  # congruences on m_W: (residue, modulus)
    r, M = 1, 2   # odd
    for i in range(W - 1, -1, -1):
        # m_i = (2^{e} * (alpha m_W + beta) - (2^v - 1)) / 3^{d_i}
        e = ds[i+1] + vs[i]
        alpha2 = alpha * 2**e; beta2 = beta * 2**e - (2**vs[i] - 1)
        # integrality: alpha2 m_W + beta2 ≡ 0 mod 3^{d_i}, where alpha2, beta2 have denominators 3^{D - D_{i+1}}
        mod = 3**ds[i]
        den = alpha2.denominator
        assert beta2.denominator | den or den % beta2.denominator == 0
        # multiply through by den: (alpha2*den) m_W + beta2*den ≡ 0 mod 3^{d_i} * den
        a_int = alpha2.numerator * (den // alpha2.denominator)
        b_int = beta2.numerator * (den // beta2.denominator)
        big = mod * den
        # solve a_int m_W ≡ -b_int (mod big); a_int is a power of 2 times +-1 -> invertible mod 3^k
        inv = pow(a_int % big, -1, big)
        res = (-b_int * inv) % big
        # combine with (r, M) by CRT (moduli 2 vs power of 3 coprime; power-of-3 moduli nested)
        # brute combine: generalized CRT
        gg = gcd(M, big)
        assert (res - r) % gg == 0
        lcm = M * big // gg
        # find t with r + M t ≡ res mod big
        t = ((res - r) // gg * pow(M // gg, -1, big // gg)) % (big // gg)
        r = (r + M * t) % lcm; M = lcm
        alpha, beta = alpha2 / mod, beta2 / mod
    return r, M, D

random.seed(7)
ok = True
for trial in range(40):
    W = random.randint(1, 4)
    ds = [random.randint(1, 4) for _ in range(W + 1)]
    vs = [random.randint(1, 4) for _ in range(W)]
    r, M, D = crt_class(ds, vs)
    if M != 2 * 3**D: ok = False; print('   modulus mismatch', ds, vs, M, 2*3**D)
    # brute-force uniqueness: count odd m_W in [1, 2*3^D] with integral backward recursion
    cnt = 0
    for mW in range(1, 2 * 3**D + 1, 2):
        m = mW; good = True
        for i in range(W - 1, -1, -1):
            num = 2**(ds[i+1] + vs[i]) * m - (2**vs[i] - 1)
            if num % 3**ds[i]: good = False; break
            m = num // 3**ds[i]
        if good: cnt += 1
        if good and mW % M != r: ok = False; print('   class mismatch', ds, vs, mW, r)
    if cnt != 1: ok = False; print('   count', cnt, ds, vs)
    # forward realization on the raw map for two members; check exact word and odd/positive mantissas
    for mW in (r, r + M):
        m = mW; ms = [None]*(W+1); ms[W] = mW
        for i in range(W - 1, -1, -1):
            ms[i] = (2**(ds[i+1] + vs[i]) * ms[i+1] - (2**vs[i] - 1)) // 3**ds[i]
        if any(mm <= 0 or mm % 2 == 0 for mm in ms): ok = False; print('   nonpositive/even mantissa', ds, vs, ms)
        x = 2**ds[0] * ms[0] - 1
        for i in range(W):
            d, v, xn = raw_hop(x)
            if (d, v) != (ds[i], vs[i]): ok = False; print('   word mismatch', ds, vs, i, d, v)
            x = xn
        if v2(x + 1) != ds[W]: ok = False; print('   terminal depth mismatch')
rep('(g) L-dagger: exactly one odd class mod 2*3^D (brute force), members realize word exactly on raw map, positive', ok)

# ---------- (h) consumed L376 (Decimal precision; the exact-rational version is cf_exact.py) fenced measure via continued fraction of log2(3) ----------
getcontext().prec = 1500
L3dec = Decimal(3).ln() / Decimal(2).ln()
# CF expansion
a = []; x = L3dec
for _ in range(240):
    ai = int(x); a.append(ai); fr = x - ai
    if fr == 0: break
    x = 1 / fr
# convergents
pk = [1, a[0]]; qk = [0, 1]
for ai in a[1:]:
    pk.append(ai * pk[-1] + pk[-2]); qk.append(ai * qk[-1] + qk[-2])
# qk[j+1] is q_j (index shift): q_0 = 1 at qk[1]
q = qk[1:]; pconv = pk[1:]
print('    partial quotients a_0..a_20:', a[:21])
print('    q_13 =', q[13], ' a_14 =', a[14], ' q_217 has', len(str(q[217])), 'digits; > 1e100:', q[217] > 10**100)
# exact cross-check of the first convergents via powers: sign of 3^q - 2^p alternates and brackets L3
okc = all((3**q[j] > 2**pconv[j]) == (j % 2 == 0) for j in range(1, 40) if q[j] <= 2 * 10**6)
rep('(h) convergents of log2 3 with q_j <= 2e6 consistent with exact power comparisons', okc)
# constant needed: for q_k <= q' < q_{k+1}, |L3 - p/q'| >= |q_k L3 - p_k|/q'; and |q_k L3 - p_k| = 1/(q_{k+1} + theta_k q_k)
# so measure 1/(kappa q'^2) holds if kappa*q_k >= q_{k+1} + theta_k q_k for all k with q_k <= Q, i.e. kappa >= a_{k+1} + q_{k-1}/q_k + theta_k
worst = Fraction(0); worst_k = None
for k in range(0, 217):
    err = abs(Decimal(q[k]) * L3dec - Decimal(pconv[k]))   # |q_k L3 - p_k|
    c = Decimal(1) / (err * Decimal(q[k]))                  # = (q_{k+1} + theta q_k)/q_k
    if c > worst: worst = c; worst_k = k
print(f'    max over k<217 of (q_{{k+1}} + theta_k q_k)/q_k = {worst} at k={worst_k} (q_k={q[worst_k]}, a_{{k+1}}={a[worst_k+1]})')
rep('(h) kappa = 57 suffices for all q <= q_217 - 1 and 56 fails (binding at q_13 = 190537)', 56 < worst < 57 and q[worst_k] == 190537 and max(a[1:218]) <= 55)
print('    max partial quotient a_1..a_217:', max(a[1:218]), ' index of 55s:', [i for i in range(1, 218) if a[i] == 55])

print('\nFAILS:', fails)
sys.exit(1 if fails else 0)
