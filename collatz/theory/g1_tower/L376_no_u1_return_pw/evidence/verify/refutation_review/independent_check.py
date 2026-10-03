#!/usr/bin/env python3
"""Independent reviewer leg for L376 (fresh-context review of 2026-09-18).

Route differs structurally from evidence/main.py:
  * log2(3) is bracketed with the stdlib decimal module (correctly rounded
    ln at 1400 digits, widened by 8 ulp each side), not tools.core.exactlog.
  * The fenced measure is checked over the WHOLE fence q < q_217 through the
    convergents plus Legendre's theorem (any p/q with q^2|a-p/q| < 1/2 is a
    convergent), not by exhaustive sweep below q_14 plus LEMMA PW.
  * The u = 1 counterexample search harvests every equal-mantissa anchor
    pair inside a window (not only consecutive equal-mantissa anchors) and
    walks orbits by its own code; it also records the tightest ratio seen.
Exit 0 iff every check passes.
"""
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

fails = []
def check(name, ok, extra=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + ((' -- ' + extra) if extra else ''))
    if not ok:
        fails.append(name)

# --- 1. bracket log2(3) via decimal ---------------------------------------
getcontext().prec = 1400
L = Decimal(3).ln() / Decimal(2).ln()
ulp = Decimal(10) ** (L.adjusted() - 1400 + 1)
lo = Fraction(L - 8 * ulp)
hi = Fraction(L + 8 * ulp)
assert lo < hi
# the bracket is confirmed against exact integer powers at p_13/q_13 and
# p_14/q_14 below, once the convergents are known.

def cf(fr, limit):
    out = []
    n, d = fr.numerator, fr.denominator
    while d and len(out) < limit:
        a, r = divmod(n, d)
        out.append(a)
        n, d = d, r
    return out

cl, ch = cf(lo, 700), cf(hi, 700)
k = 0
while k < min(len(cl), len(ch)) and cl[k] == ch[k]:
    k += 1
A = cl[:k - 1]
check(f'CF of log2(3) agreed to index {len(A)-1} (need >= 530)', len(A) - 1 >= 530)

P = [0, 1]; Q = [1, 0]
for a in A:
    P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
p = P[2:]; q = Q[2:]

check('a_0..a_15 = 1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1', A[:16] == [1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1])
check('q_13 = 190537, q_14 = 10590737, p_13 = 301994', q[13] == 190537 and q[14] == 10590737 and p[13] == 301994)
# exact integer confirmation of the bracket at the binding convergent:
# p_13/q_13 > L3 iff 2^p_13 > 3^q_13 (p_13 odd index => convergent above)
check('exact: 2^301994 > 3^190537 (p_13/q_13 lies above log2 3)', 2**301994 > 3**190537)
check('exact: 2^p_14 < 3^q_14 (p_14/q_14 lies below)', 2**p[14] < 3**q[14])
m217 = max(A[1:218])
check('max a_1..a_217 = 55 at exactly {14, 46}', m217 == 55 and [j for j in range(1, 218) if A[j] == 55] == [14, 46])
check('ladder a_218=100, a_230=964, a_243=88, a_330=2436, a_528=3308',
      (A[218], A[230], A[243], A[330], A[528]) == (100, 964, 88, 2436, 3308))
check('q_217 has 107 digits and > 10^100; Q_57 = q_217 - 1 also 107 digits',
      len(str(q[217])) == 107 and q[217] > 10**100 and len(str(q[217] - 1)) == 107)

# --- 2. fenced measure over the whole fence via convergents + Legendre -----
def c_bracket(j):
    """bracket of c_j = 1/(q_j^2 |L3 - p_j/q_j|) = 1/(q_j |q_j L3 - p_j|)."""
    d1, d2 = abs(q[j] * lo - p[j]), abs(q[j] * hi - p[j])
    return 1 / (q[j] * max(d1, d2)), 1 / (q[j] * min(d1, d2))

cs = [c_bracket(j) for j in range(0, 217)]
worst = max(range(217), key=lambda j: cs[j][1])
second = max((j for j in range(217) if j != worst), key=lambda j: cs[j][1])
check('every convergent k <= 216 has c_k < 57 (so 57 q^2|L3-p/q| > 1 for all q < q_217 by Legendre)',
      all(cs[j][1] < 57 for j in range(217)))
check(f'worst slot is k = 13 with c_13 in ({float(cs[13][0]):.4f}, {float(cs[13][1]):.4f}); second k = 45 with c_45 in ({float(cs[45][0]):.4f}, {float(cs[45][1]):.4f})',
      worst == 13 and second == 45 and Fraction(56393,1000) < cs[13][0] and cs[13][1] < Fraction(56395,1000)
      and Fraction(55752,1000) < cs[45][0] and cs[45][1] < Fraction(55754,1000))
check('56 fails at q_13: c_13 > 56', cs[13][0] > 56)
check('slot-local constant a_{k+1}+2 bounds c_k for every k <= 216 (LEMMA PW mechanism)',
      all(cs[j][1] < A[j + 1] + 2 for j in range(217)))
check('c_k > a_{k+1} + q_{k-1}/q_k (lower side of the sandwich) for k <= 216',
      all(cs[j][0] > A[j + 1] + Fraction(q[j - 1] if j >= 1 else 0, q[j]) for j in range(217)))

# direct exhaustive cross-check on a modest range by a different primitive
# (nearest integer via Fraction rounding) -- confirms Legendre reduction on 1..300000
mn = None
for qq in range(1, 300001):
    v = qq * lo
    pp = round(v)
    d = min(abs(qq * lo - pp), abs(qq * hi - pp))
    val = 57 * qq * d
    if mn is None or val < mn[0]:
        mn = (val, qq)
check(f'direct sweep q <= 300000: min 57 q^2|L3-p/q| = {float(mn[0]):.5f} at q = {mn[1]} (> 1, at 190537)',
      mn[0] > 1 and mn[1] == 190537)

# --- 3. constants ----------------------------------------------------------
getcontext().prec = 60
ln2 = Decimal(2).ln()
c = -(ln2.ln() / ln2)          # log2(1/ln2)
check(f'log2(1/ln2) = {c:.6f} < 0.53 with margin {Decimal("0.53") - c:.6f}', c < Decimal('0.53'))
def lg(x): return Decimal(x).ln() / ln2
ta = lg(10**6) + lg(57) + lg(10**6 + 2) + Decimal('0.53')
tb = Decimal('13.3') * lg(10**6) + lg(360) + lg(10**6 + 2) + Decimal('0.53')
check(f'benchmark: clause (a) threshold {ta:.6f} in (46.2259, 46.2261)', Decimal('46.2259') < ta < Decimal('46.2261'))
check(f'benchmark: clause (b) threshold {tb:.4f} in (294.03, 294.05)', Decimal('294.03') < tb < Decimal('294.05'))
tmin = lg(57 * 10**12 * (10**12 + 3)) + Decimal('0.53')
check(f'minimal-N threshold at O = 10^12: {tmin:.4f} in (86.08, 86.10)', Decimal('86.08') < tmin < Decimal('86.10'))

# --- 4. coverage table by a different route (decimal solve, exact boundary) --
def thr(o, n):  # log2(57 O (N+2)) + 0.53
    return lg(57 * o * (n + 2)) + Decimal('0.53')
def ceil_l3(o):
    f1 = (o * lo.numerator) // lo.denominator
    f2 = (o * hi.numerator) // hi.denominator
    assert f1 == f2
    return f1 + 1
TABLE = {20: (111, 88, 69), 32: (7222, 5737, 4492), 40: (115580, 91807, 71888),
         48: (1849307, 1468925, 1150223), 71: (5356171437, 4254465179, 3331404328),
         88: (1939141194748, 1540280923803, 1206097199021)}
scal = (lambda o: o + 1, lambda o: ceil_l3(o), lambda o: o + ceil_l3(o))
ok = True
for F, row in TABLE.items():
    for val, s in zip(row, scal):
        t0, t1 = thr(val, s(val)), thr(val + 1, s(val + 1))
        # kill iff threshold < F ; decimal at 60 digits has margin >> 1e-40
        if not (t0 < F and t1 >= F and (F - t0) > Decimal('1e-30') and (t1 - F) > Decimal('1e-30')):
            ok = False
check('coverage table: 18 boundary values reproduced (pass at O, fail at O+1)', ok)
E71 = 7006096833
e = lambda o: ceil_l3(o) - o
check('E-form at 2^71 natural E: O = 7006096833 killed, O+1 not',
      57 * E71 * e(E71) < Fraction(2**71) * Fraction(ln2) and 57 * (E71+1) * e(E71+1) >= Fraction(2**71) * Fraction(ln2))
reach = (Fraction(2**71) * Fraction(ln2)) / 57
check(f'E = 1 reach floor(2^71 ln2/57) = {int(reach)}', int(reach) == 28713114150630524990)
# scaling-free: N >= O+1 gives O(O+3) < 2^{70.47}/57 -> O <= 5356171437
check('scaling-free reach at 2^71 equals the N = O+1 column', TABLE[71][0] == 5356171437)

# --- 5. staircase decades --------------------------------------------------
def kappa_of(o):
    kk = max(j for j in range(len(q)) if q[j] <= o)
    return A[kk + 1] + 2
st = [kappa_of(10**d) for d in range(1, 13)]
check(f'kappa staircase at decades = {st}', st == [4, 7, 25, 25, 3, 57, 57, 5, 17, 11, 4, 9])
t_uniform = lg(10**5) + lg(57) + lg(10**6 + 2) + Decimal('0.53')
t_stair = lg(10**5) + lg(3) + lg(10**6 + 2) + Decimal('0.53')
check(f'O=10^5,N=10^6: uniform {t_uniform:.3f} (kill 2^43), staircase {t_stair:.3f} (kill 2^39)',
      42 < t_uniform < 43 and 38 < t_stair < 39 and abs(t_stair - Decimal('38.66')) < Decimal('0.006'))

# --- 6. reduction collapse N* --------------------------------------------------
def pw(n, r): return r * n > lg(57 * n * (n + 2)) + Decimal('0.53')
def eim(n, r): return r * n > Decimal('13.3') * lg(n) + lg(360) + lg(n + 2) + Decimal('0.53')
ok = True
for (r, npw, neim) in ((Decimal(1)/100, 2941, 21482), (Decimal(1)/10, 220, 1615), (Decimal(2)/3, 24, 174)):
    ok &= pw(npw, r) and not pw(npw - 1, r) and all(pw(n, r) for n in range(npw, npw + 200))
    ok &= eim(neim, r) and not eim(neim - 1, r) and all(eim(n, r) for n in range(neim, neim + 200))
check('collapse table N* = 2941/220/24 and 21482/1615/174 (boundary + 200 monotone spots)', ok)

# --- 7. independent u = 1 counterexample search --------------------------------
def T(x): return (3 * x + 1) // 2 if x & 1 else x // 2
def v2(n):
    return (n & -n).bit_length() - 1
LN2 = Fraction(ln2)
pairs = 0; bad = 0; tight = Fraction(0); tight_w = None; maxE0 = 0
SEEDS, STEPS = 20001, 1500
for seed in range(3, SEEDS, 2):
    orbit = [seed]
    x = seed
    while x != 1 and len(orbit) <= STEPS:
        x = T(x); orbit.append(x)
    anchors = [(i, (x + 1) >> v2(x + 1), v2(x + 1)) for i, x in enumerate(orbit) if x & 1]
    bym = {}
    for i, m, d in anchors:
        bym.setdefault(m, []).append((i, d))
    for m, lst in bym.items():
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                (i0, d0), (i1, d1) = lst[a], lst[b]
                seg = orbit[i0:i1 + 1]
                N = i1 - i0
                O = sum(1 for v in seg[:-1] if v & 1)
                E = N - O
                Xf = min(seg)
                Pr = Fraction(1)
                for v in seg[:-1]:
                    if not v & 1:
                        Pr *= 1 + Fraction(1, v + 1)
                Np = N + d1 - d0
                pairs += 1
                if E < 1: maxE0 += 1
                if Fraction(2) ** Np != Fraction(3) ** O * Pr: bad += 1
                # clause (a) in exact-ish form: (Xf+1) ln2 < 57 O E  (uses ln2 upper bound is conservative? we test the sharp form)
                ratio = Fraction(Xf + 1) * LN2 / (57 * O * E) if E >= 1 else Fraction(10**9)
                if ratio >= 1: bad += 1
                if ratio > tight:
                    tight, tight_w = ratio, (seed, i0, i1, O, E, Xf)
check(f'{pairs} u=1 anchor pairs (all equal-mantissa pairs, seeds < {SEEDS}, <= {STEPS} steps): identity exact, E >= 1, (X_f+1) ln2 < 57 O E on all; tightest ratio {float(tight):.4f} at {tight_w}',
      pairs > 1000 and bad == 0 and maxE0 == 0)

print(('ALL CHECKS PASS' if not fails else f'{len(fails)} FAILED: ' + '; '.join(fails)))
sys.exit(0 if not fails else 1)
