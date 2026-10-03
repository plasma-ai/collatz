"""Grader spot check for L376 as of 2026-09-18. Third route: log2(3) enclosed by
exact fixed-point atanh series (ln2 = 2 atanh(1/3), ln(3/2) = 2 atanh(1/5)),
no tools.core.exactlog, no decimal. Then CF, fence facts, c_k brackets,
LEMMA D identity by an independent walker, benchmark by 60-digit decimal."""
from fractions import Fraction
from decimal import Decimal, getcontext
import sys

S = 2400  # bits of fixed point (~722 digits)
ONE = 1 << S

def atanh_series_bounds(inv, S):
    """bounds on sum_{n>=0} 1/((2n+1) inv^(2n+1)) scaled by 2^S: (lo, hi)."""
    lo = 0
    n = 0
    count = 0
    while True:
        den = (2 * n + 1) * inv ** (2 * n + 1)
        term = ONE // den
        if term == 0:
            # tail bound: remaining terms each < 1 ulp; geometric ratio <= 1/inv^2
            # so tail < (1/den) * inv^2/(inv^2-1) < 2 ulp
            break
        lo += term
        count += 1
        n += 1
    hi = lo + count + 2  # each floor lost < 1 ulp; tail < 2 ulp
    return lo, hi

l3_lo, l3_hi = atanh_series_bounds(3, S)   # atanh(1/3) = ln2/2
l5_lo, l5_hi = atanh_series_bounds(5, S)   # atanh(1/5) = ln(3/2)/2
# L3 = 1 + ln(3/2)/ln2 = 1 + atanh(1/5)/atanh(1/3)
L_lo = 1 + Fraction(l5_lo, l3_hi)
L_hi = 1 + Fraction(l5_hi, l3_lo)
assert L_lo < L_hi
print(f'enclosure width ~ 2^{(L_hi - L_lo).numerator.bit_length() - (L_hi - L_lo).denominator.bit_length()}')

def cf(fr, limit):
    out = []
    n, d = fr.numerator, fr.denominator
    while d and len(out) < limit:
        a, r = divmod(n, d)
        out.append(a); n, d = d, r
    return out

cl, ch = cf(L_lo, 900), cf(L_hi, 900)
k = 0
while k < min(len(cl), len(ch)) and cl[k] == ch[k]:
    k += 1
A = cl[:k - 1]
print(f'CF agreed prefix index {len(A) - 1}')
assert len(A) - 1 >= 530

P = [0, 1]; Q = [1, 0]
for a in A:
    P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
p = P[2:]; q = Q[2:]

ok = True
def chk(name, cond):
    global ok
    print(('  [ok] ' if cond else '  [FAIL] ') + name)
    ok &= bool(cond)

chk('q_13 = 190537, p_13 = 301994, q_14 = 10590737', q[13] == 190537 and p[13] == 301994 and q[14] == 10590737)
chk('exact integers: 2^301994 > 3^190537', 2 ** 301994 > 3 ** 190537)
chk('a_1..a_217 max 55 exactly at {14, 46}', max(A[1:218]) == 55 and [j for j in range(1, 218) if A[j] == 55] == [14, 46])
exceed = [(j, A[j]) for j in range(218, 331) if A[j] > 55]
print('  exceedances of 55 on indices 218..330:', exceed)
chk('a_218 = 100, a_230 = 964, a_243 = 88, a_267 = 75, a_330 = 2436, a_528 = 3308',
    (A[218], A[230], A[243], A[267], A[330], A[528]) == (100, 964, 88, 75, 2436, 3308))
chk('q_217 has 107 digits, > 10^100; Q_57 = q_217 - 1 has 107 digits',
    len(str(q[217])) == 107 and q[217] > 10 ** 100 and len(str(q[217] - 1)) == 107)

def c_br(j):
    d1, d2 = abs(q[j] * L_lo - p[j]), abs(q[j] * L_hi - p[j])
    return 1 / (q[j] * max(d1, d2)), 1 / (q[j] * min(d1, d2))
cs = [c_br(j) for j in range(217)]
chk('all c_k < 57 for k <= 216 (fence measure via convergents + Legendre)', all(c[1] < 57 for c in cs))
chk('c_13 in (56.3943, 56.3944) and 56 < c_13 < 57 (56 fails at q_13, 57 holds)',
    Fraction(563943, 10**4) < cs[13][0] and cs[13][1] < Fraction(563944, 10**4) and cs[13][0] > 56 and cs[13][1] < 57)
chk('c_45 in (55.7533, 55.7534) and c_45 < c_13', Fraction(557533, 10**4) < cs[45][0] and cs[45][1] < Fraction(557534, 10**4) and cs[45][1] < cs[13][0])
chk('sandwich a_{k+1} + q_{k-1}/q_k < c_k < a_{k+1} + 2 for k = 1..216',
    all(A[j + 1] + Fraction(q[j - 1], q[j]) < cs[j][0] and cs[j][1] < A[j + 1] + 2 for j in range(1, 217)))
# LEMMA PW direct: worst-case slot constant a_{k+1}+2 over k<=216 is 57
chk('max_{k<=216} (a_{k+1} + 2) = 57', max(A[j + 1] + 2 for j in range(217)) == 57)
# direct exhaustive spot: 57 q^2 |L3 - p/q| > 1 for q < 2*10^5 by nearest integer (covers q_13)
bad = 0
for qq in range(1, 200001):
    pp = round(qq * L_lo)
    d = min(abs(qq * L_lo - pp), abs(qq * L_hi - pp), abs(qq * L_lo - pp - 1), abs(qq * L_hi - pp - 1), abs(qq * L_lo - pp + 1), abs(qq * L_hi - pp + 1))
    if 57 * qq * d <= 1:
        bad += 1
chk('direct sweep q <= 200000: 57 q |q L3 - p| > 1 for all q', bad == 0)

# constants and benchmark at 60-digit decimal (margins >> 1e-40)
getcontext().prec = 60
def lg(x): return Decimal(x).ln() / Decimal(2).ln()
c53 = -Decimal(2).ln().ln() / Decimal(2).ln()  # log2(1/ln2)
chk(f'log2(1/ln2) = {c53:.6f} < 0.53', c53 < Decimal('0.53'))
ta = lg(10**6) + lg(57) + lg(10**6 + 2) + Decimal('0.53')
tb = Decimal('13.3') * lg(10**6) + lg(360) + lg(10**6 + 2) + Decimal('0.53')
chk(f'benchmark (a) = {ta:.6f} in (46.2259, 46.2261)', Decimal('46.2259') < ta < Decimal('46.2261'))
chk(f'benchmark (b) = {tb:.4f} in (294.03, 294.05)', Decimal('294.03') < tb < Decimal('294.05'))
chk('2^-0.53 < ln2 (E-form region strictly wider)', Decimal(2) ** Decimal('-0.53') < Decimal(2).ln())

# LEMMA D by an independent walker: all equal-mantissa anchor pairs, seeds < 3000, 600 steps
def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
pairs = idbad = ebad = sidebad = smallbad = clausebad = 0
LN2_HI = Fraction(2 * l3_hi, ONE)  # upper bound on ln 2
LN2_LO = Fraction(2 * l3_lo, ONE)
for seed in range(3, 3000, 2):
    orb = [seed]; x = seed
    while x != 1 and len(orb) <= 600:
        x = T(x); orb.append(x)
    anc = {}
    for i, v in enumerate(orb):
        if v % 2:
            d = v2(v + 1); m = (v + 1) >> d
            anc.setdefault(m, []).append((i, d))
    for m, lst in anc.items():
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                (i0, d0), (i1, d1) = lst[a], lst[b]
                seg = orb[i0:i1 + 1]
                N = i1 - i0; O = sum(1 for v in seg[:-1] if v % 2); E = N - O
                Xf = min(seg)
                Pr = Fraction(1)
                for v in seg[:-1]:
                    if v % 2 == 0: Pr *= 1 + Fraction(1, v + 1)
                Np = N + d1 - d0
                pairs += 1
                if Fraction(2) ** Np != Fraction(3) ** O * Pr: idbad += 1
                if E < 1: ebad += 1
                # side law: N' ln2 - O ln3 > 0  <=> 2^N' > 3^O (exact integers)
                if not (Fraction(2) ** Np > 3 ** O): sidebad += 1
                if Pr > (1 + Fraction(1, Xf + 1)) ** E: smallbad += 1
                # clause (a) sharp form: (Xf+1) ln2 < 57 O E, conservative with ln2 upper bound
                if E >= 1 and (Xf + 1) * LN2_HI >= 57 * O * E: clausebad += 1
chk(f'LEMMA D walker: {pairs} pairs, identity/E>=1/side/smallness/clause(a) all hold',
    pairs > 500 and idbad == 0 and ebad == 0 and sidebad == 0 and smallbad == 0 and clausebad == 0)
print('GRADER SPOT CHECK:', 'ALL PASS' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
