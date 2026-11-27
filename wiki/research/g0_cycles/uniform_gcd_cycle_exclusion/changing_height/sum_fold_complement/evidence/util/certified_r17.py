"""Exact replacement for the floating filters in the r<=17 phase test.

Consumes the published-source-qualified bound L328 and the proved phase
inequalities. Integer and Fraction arithmetic only; no float filters.
"""
from fractions import Fraction as Q

def log_interval(x, N=150):
    x = Q(x)
    if not 1 <= x <= 3:
        raise RuntimeError('Failed obligation: 1 <= x <= 3')
    z = (x - 1) / (x + 1)
    lo = 2 * sum((z ** (2 * j + 1) / Q(2 * j + 1) for j in range(N)), Q(0))
    err = 2 * z ** (2 * N + 1) / (Q(2 * N + 1) * (1 - z * z))
    return (lo, lo + err)
ln2lo, ln2hi = log_interval(2)
ln3lo, ln3hi = log_interval(3)
if not ln2lo > Q(69, 100):
    raise RuntimeError('Failed obligation: ln2lo > Q(69, 100)')
scale = 1 << 128
Llo, Lhi = (ln3lo / ln2hi, ln3hi / ln2lo)
Lp = (Llo * scale).numerator // (Llo * scale).denominator
if not Q(Lp, scale) < Llo < Lhi < Q(Lp + 1, scale):
    raise RuntimeError('Failed obligation: Q(Lp, scale) < Llo < Lhi < Q(Lp + 1, scale)')
if not Q(3, 2) < Llo:
    raise RuntimeError('Failed obligation: Q(3, 2) < Llo')
for n in range(1, 37, 2):
    seen = set()
    while n != 1:
        if not n not in seen:
            raise RuntimeError('Failed obligation: n not in seen')
        seen.add(n)
        n = 3 * n + 1
        n //= n & -n
if not Q(112, 37) ** 5 < 2 ** 8:
    raise RuntimeError('Failed obligation: Q(112, 37) ** 5 < 2 ** 8')
kbar = Q(8, 5)
r = 17
AA = sum((kbar ** j for j in range(1, r + 1)), Q(0))
BH = 2 * r - Q(2, 3) * (AA - r)
if not BH < 0:
    raise RuntimeError('Failed obligation: BH < 0')
B = 1 << 35
if not Q((B + 1) * 541, 3 * B) < 256:
    raise RuntimeError('Failed obligation: Q((B + 1) * 541, 3 * B) < 256')
T = 1 << 21
Om_tail = Q(143, 10) * 21 + 8
if not Q(3, 2) * T > AA * Om_tail:
    raise RuntimeError('Failed obligation: Q(3, 2) * T > AA * Om_tail')
if not Om_tail > Q(143, 10) * Q(3, 2):
    raise RuntimeError('Failed obligation: Om_tail > Q(143, 10) * Q(3, 2)')
print('analytic tail certified: t>=2^21 impossible for odd r<=17', flush=True)

def log2_upper(x):
    if not x > 1:
        raise RuntimeError('Failed obligation: x > 1')
    e = x.numerator.bit_length() - x.denominator.bit_length()
    while x < 1 << e:
        e -= 1
    while x >= 1 << e + 1:
        e += 1
    if not e >= 0:
        raise RuntimeError('Failed obligation: e >= 0')
    m = x / (1 << e)
    lo, hi = log_interval(m, 48)
    return (e * ln2hi + hi) / ln2lo
survivors = []
coarse = []
checked = 0
for t in range(1, T):
    a = t * (Lp + 1) // scale + 1
    if not ((a - 1) * scale < t * Lp and t * (Lp + 1) < a * scale):
        raise RuntimeError('Failed obligation: (a - 1) * scale < t * Lp and t * (Lp + 1) < a * scale')
    dlo_num = a * scale - t * (Lp + 1)
    Xnum = (B + 1) * t * (69 * dlo_num + 100 * scale)
    Xden = 3 * B * 69 * dlo_num
    required = max(Q(70, 3), (a - BH * 35) / AA)
    n = required.numerator // required.denominator
    if Xnum <= Xden * (1 << n):
        checked += 1
        continue
    coarse.append((t, a))
    om = log2_upper(Q(Xnum, Xden))
    k = Q(a, t)
    if not (k < kbar or t < 38):
        raise RuntimeError('Failed obligation: k < kbar or t < 38')
    if k >= kbar:
        checked += 1
        continue
    gamma = (k - 1) * om - (2 - k) * 35
    if gamma <= 0:
        checked += 1
        continue
    P = sum((k ** j for j in range(1, r + 1)), Q(0))
    Hco = 2 * r - (2 - k) * (P - r) / (k - 1)
    if not Hco < 0:
        raise RuntimeError('Failed obligation: Hco < 0')
    upper = P * om + 35 * Hco
    if a >= upper:
        checked += 1
    else:
        survivors.append((t, a, str(om.numerator // om.denominator), str(a / upper)))
print('exact coarse survivors', len(coarse), coarse, flush=True)
print('finite t checked', checked, 'remaining', survivors, flush=True)
if not not survivors:
    raise RuntimeError('Failed obligation: not survivors')
if not checked == T - 1:
    raise RuntimeError('Failed obligation: checked == T - 1')
print('CERTIFIED: H>=35 and odd r<=17 have no positive primitive integer source')
