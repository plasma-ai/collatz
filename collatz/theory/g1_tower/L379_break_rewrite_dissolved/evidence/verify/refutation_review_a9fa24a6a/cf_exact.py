"""Exact-rational check of the consumed L376 fenced measure: |L3 - p/q| > 1/(57 q^2) for 1 <= q <= q_217 - 1."""
from fractions import Fraction
def atanh_enclosure(x, K):
    """x rational in (0,1): [lo, hi] with lo <= atanh(x) <= hi; tail < x^(2K+1)/((2K+1)(1-x^2))."""
    s = sum(x**(2*k+1) / (2*k+1) for k in range(K))
    tail = x**(2*K+1) / ((2*K+1) * (1 - x*x))
    return s, s + tail
a3lo, a3hi = atanh_enclosure(Fraction(1, 3), 360)     # ln2 = 2 atanh(1/3)
a5lo, a5hi = atanh_enclosure(Fraction(1, 5), 250)     # ln(3/2) = 2 atanh(1/5)
ln2lo, ln2hi = 2*a3lo, 2*a3hi
ln3lo, ln3hi = ln2lo + 2*a5lo, ln2hi + 2*a5hi
L3lo, L3hi = ln3lo / ln2hi, ln3hi / ln2lo
print('enclosure width ~ 1e%d' % (len(str((L3hi - L3lo).denominator)) - len(str((L3hi - L3lo).numerator))) )
# sanity by exact powers: 84/53 < L3 < 65/41 and 1054/665 < L3 < 485/306 style checks
assert 3**53 > 2**84 and Fraction(84, 53) < L3lo
assert 3**41 < 2**65 and L3hi < Fraction(65, 41)
def cf(x, n):
    out = []
    for _ in range(n):
        a = x.numerator // x.denominator; out.append(a); x -= a
        if x == 0: break
        x = 1 / x
    return out
A, B = cf(L3lo, 260), cf(L3hi, 260)
common = 0
while common < min(len(A), len(B)) and A[common] == B[common]: common += 1
print('certified common CF prefix length:', common, '(need > 218)')
a = A[:common]
pk = [1, a[0]]; qk = [0, 1]
for ai in a[1:]:
    pk.append(ai*pk[-1] + pk[-2]); qk.append(ai*qk[-1] + qk[-2])
q, p = qk[1:], pk[1:]
print('q_13 =', q[13], ' a_14 =', a[14], ' q_217 > 10^100:', q[217] > 10**100, ' digits:', len(str(q[217])))
# c_k = 1/(q_k |q_k L3 - p_k|), maximized over the enclosure: use min |q_k L3 - p_k| over L3 in [lo, hi]
worst = Fraction(0); wk = None; fail56 = None
for k in range(0, 217):
    e1, e2 = q[k]*L3lo - p[k], q[k]*L3hi - p[k]
    assert (e1 > 0) == (e2 > 0), k          # enclosure does not straddle p_k/q_k
    emin, emax = min(abs(e1), abs(e2)), max(abs(e1), abs(e2))
    cmax = 1 / (q[k] * emin); cmin = 1 / (q[k] * emax)
    if cmax > worst: worst, wk = cmax, k
    if k == 13: fail56 = cmin > 56
print('max_k c_k upper bound =', float(worst), 'at k =', wk, 'q_k =', q[wk])
print('EXACT: kappa = 57 valid for all 1 <= q <= q_217 - 1:', worst < 57, ' ; 56 fails at q_13:', fail56)
print('max partial quotient a_1..a_217:', max(a[1:218]))
