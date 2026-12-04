"""Exact interval certificate for the RF reduction. No floating point input.

Conditional on the stated elementary RF bounds and Matveev Corollary 2.3,
this certifies the finite logarithmic reduction and remaining congruence box.
Invoked by evidence/main.py; expected runtime a few seconds.
The logarithmic-form theorem and the symbolic reduction are not checked here.
"""
from fractions import Fraction as Q
import json

S = 10**100
M = 2 * 10**20
L = 160


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def ceildiv(a, b):
    return -((-a) // b)


def mul(a, b):
    # Only used on nonnegative intervals.
    return a[0] * b[0] // S, ceildiv(a[1] * b[1], S)


def log_mantissa(a, b):
    require(b <= a <= 2 * b, 'b <= a <= 2 * b')
    t = ((a-b)*S//(a+b), ceildiv((a-b)*S, a+b))
    t2, power = mul(t, t), t
    lo = hi = 0
    for k in range(L):
        lo += power[0] // (2*k+1)
        hi += ceildiv(power[1], 2*k+1)
        power = mul(power, t2)
    # 2 sum_{k>=L} t^(2k+1)/(2k+1)
    # <= 9 / (4(2L+1)3^(2L+1)).
    tail = ceildiv(9*S, 4*(2*L+1)*3**(2*L+1))
    return 2*lo, 2*hi+tail


log2 = log_mantissa(2, 1)


def logint(n):
    k = n.bit_length()-1
    a = log_mantissa(n, 1 << k)
    return a[0]+k*log2[0], a[1]+k*log2[1]


def divide(a, b):
    require(b[0] > 0, 'b[0] > 0')
    vals = [Q(x*S, y) for x in a for y in b]
    lo, hi = min(vals), max(vals)
    return lo.numerator//lo.denominator, ceildiv(hi.numerator, hi.denominator)


theta = divide(logint(3), log2)
require(theta[0] * 100000 > 158496 * S, 'theta[0] * 100000 > 158496 * S')
require(log2[0] * 8496 > 5800 * S, 'log2[0] * 8496 > 5800 * S')
require(log2[0] * 100 > 69 * S, "log 2 exceeds 0.69")
require(10**20 < 2**67, "the exponent-pair range covers r below 10^20")
require(log2[1] * 10 < 7 * S, 'log2[1] * 10 < 7 * S')
require(logint(3)[1] * 10 < 11 * S, 'logint(3)[1] * 10 < 11 * S')
require(logint(10)[1] * 20 < 47 * S, 'logint(10)[1] * 20 < 47 * S')
# C1(3)<=2^38; coefficient of (1+ln(4r))*(3+log_2(r)).
require(Q(2 ** 38 * 11 * 49, 1000) < 150000000000, 'Q(2 ** 38 * 11 * 49, 1000) < 150000000000')
require(150000000000 * 50 * 72 < Q(58, 1000) * 10 ** 20 - 3, '150000000000 * 50 * 72 < Q(58, 1000) * 10 ** 20 - 3')


def distance_lo(a):
    lo, hi = a
    k = lo // S
    if hi >= (k+1)*S:
        return 0
    return min(lo-k*S, (k+1)*S-hi)


# Generate convergents by interval arithmetic, asserting every partial quotient.
xlo, xhi = Q(theta[0], S), Q(theta[1], S)
p0, p1, q0, q1 = 0, 1, 1, 0
convergents = []
while q1 < 10**35:
    a = xlo.numerator // xlo.denominator
    require(a == xhi.numerator // xhi.denominator, 'a == xhi.numerator // xhi.denominator')
    p0, p1 = p1, a*p1+p0
    q0, q1 = q1, a*q1+q0
    convergents.append((p1, q1))
    xlo, xhi = 1/(xhi-a), 1/(xlo-a)

logs = {k: logint(2**k-1) for k in range(1, 81)}
floor_bound = Q(1, 10**26)
records = []
for e, f in sorted({pair for s in (1, 2) for b in range(1, 81)
                    for pair in ((s, b), (b, s))}):
    A, B = 2**e-1, 2**f-1
    if A == B or A == 3*B or B == 3*A:
        # Shift n by 0 or +/-1; 1 <= n' <= M+1, since r>=201.
        i = next(i for i, (_, q) in enumerate(convergents) if q > M+1)-1
        p, q = convergents[i]
        lb = Q(distance_lo((q*theta[0], q*theta[1])), S)
        eps = None
    else:
        mu = divide((logs[e][0]-logs[f][1], logs[e][1]-logs[f][0]), log2)
        for p, q in convergents:
            if q <= 6*M:
                continue
            err = max(abs(q*theta[0]-p*S), abs(q*theta[1]-p*S))
            eps = distance_lo((q*mu[0], q*mu[1]))-M*err
            if eps > 0:
                lb = Q(eps, S*q)
                break
        else:
            raise ArithmeticError((e, f, 'no reduction'))
    require(lb > floor_bound, (e, f))
    records.append({'e': e, 'f': f, 'p': p, 'q': q, 'lower': str(lb)})

# Thus Lambda > log(2)*1e-26 > 6e-27. At r>=1200, DENS gives
# E < 1/(2^98-1) < 6e-27, since .08496*1200-3 > 98.
require(log2[0] > 6 * S // 10, 'log2[0] > 6 * S // 10')
require(Q(8496, 100000) * 1200 - 3 > 98, 'Q(8496, 100000) * 1200 - 3 > 98')
require(Q(1, 2 ** 98 - 1) < Q(6, 10 ** 27), 'Q(1, 2 ** 98 - 1) < Q(6, 10 ** 27)')

# r<1200 implies e,f<=13, d<4800, and j<13; scan a larger box.
# With f<=14, N>2^F(2^14-1) implies d>=F, so mod 2^F
# gives v2(3^(r+j)(2^e-1)+2^f-1)>=F>=r.
require(9 * 14 * 4800 < 3 ** 13, '9 * 14 * 4800 < 3 ** 13')
worst = (-10**9,)
max_v = 0
finite_checks = 0
for r in range(201, 1201):
    for j in range(17):
        power = 3**(r+j)
        for e in range(1, 15):
            for f in range(1, 15):
                if min(e, f) > 2:
                    continue
                n = power*(2**e-1)+2**f-1
                v = (n & -n).bit_length()-1
                finite_checks += 1
                require(v < r, 'v < r')
                max_v = max(max_v, v)
                worst = max(worst, (v-r, r, j, e, f, v))
print(json.dumps({'distinct_pairs': len(records), 'M': M,
                  'logarithmic_floor': str(floor_bound),
                  'finite_window': [201, 1200], 'finite_checks': finite_checks, 'max_valuation': max_v,
                  'worst_margin': worst, 'reductions': records}))
