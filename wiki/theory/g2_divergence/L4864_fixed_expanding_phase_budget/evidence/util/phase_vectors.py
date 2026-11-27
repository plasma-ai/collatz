"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F
from math import lcm

def v(p, n):
    n = abs(n)
    need(n, 'exact obligation: n')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def coeff(w, multiplier=3, correction=1):
    a, c = (1, 0)
    for i, e in enumerate(w):
        if e == '1':
            a *= multiplier
            c = multiplier * c + correction * 2 ** i
    return (a, c, 2 ** len(w))

def source(w, multiplier=3):
    a, c, d = coeff(w, multiplier)
    return -c * pow(a, -1, d) % d or d

def apply(x, w, multiplier=3, correction=1):
    for e in w:
        need(x % 2 == int(e), 'exact obligation: x % 2 == int(e)')
        x = (multiplier * x + correction) // 2 if e == '1' else x // 2
    return x

def budget_vector(words, repeats, multiplier=3):
    full = ''.join((w * k for w, k in zip(words, repeats)))
    n = source(full, multiplier)
    data = [coeff(w, multiplier) for w in words]
    centers = [F(c, a - d) for a, c, d in data]
    need(all((c > 0 for c in centers)), 'exact obligation: all((c > 0 for c in centers))')
    denom = lcm(*(c.denominator for c in centers))
    x = n
    A, P = ([0], [0])
    states = [n]
    for w, k, (aa, cc, dd), c in zip(words, repeats, data, centers):
        z = (aa - dd) * x + cc
        need(z > 0 and z % dd ** k == 0, 'exact obligation: z > 0 and z % dd ** k == 0')
        xx = apply(x, w * k, multiplier)
        need(xx + c == F(aa, dd) ** k * (x + c), 'exact obligation: xx + c == F(aa, dd) ** k * (x + c)')
        if multiplier == 3:
            need(((aa - dd) * xx) ** 5 < z ** 8, 'exact obligation: ((aa - dd) * xx) ** 5 < z ** 8')
        x = xx
        A.append(A[-1] + len(w) * k)
        P.append(P[-1] + w.count('1') * k)
        states.append(x)
    X = denom * multiplier ** P[-1] * (n + centers[0])
    need(X.denominator == 1, 'exact obligation: X.denominator == 1')
    X = int(X)
    offsets = []
    for j in range(1, len(words)):
        c = denom * (centers[j] - centers[j - 1])
        need(c.denominator == 1, 'exact obligation: c.denominator == 1')
        offsets.append(int(c) * 2 ** A[j] * multiplier ** (P[-1] - P[j]))
    total = X + sum(offsets)
    need(total == denom * 2 ** A[-1] * (states[-1] + centers[-1]) > 0, 'exact obligation: total == denom * 2 ** A[-1] * (states[-1] + centers[-1]) > 0')
    partial = X
    for j, u in enumerate(offsets, 1):
        partial += u
        need(partial == denom * 2 ** A[j] * multiplier ** (P[-1] - P[j]) * (states[j] + centers[j]), 'exact obligation: partial == denom * 2 ** A[j] * multiplier ** (P[-1] - P[j]) * (states[j] + centers[j])')
        need(partial % 2 ** A[j + 1] == 0, 'exact obligation: partial % 2 ** A[j + 1] == 0')
    coords = [X] + [u for u in offsets if u]
    product = F(1, 2 ** v(2, total))
    for i, z in enumerate(coords):
        product *= F(abs(z), multiplier ** v(multiplier, z))
        if i:
            product /= 2 ** v(2, z)
    const = F(denom)
    for j in range(1, len(words)):
        d = int(denom * (centers[j] - centers[j - 1]))
        if d:
            const *= F(abs(d), 2 ** v(2, d) * multiplier ** v(multiplier, d))
    need(product <= const * (n + centers[0]) / 2 ** A[-1], 'exact obligation: product <= const * (n + centers[0]) / 2 ** A[-1]')
    grouping_checks = 0
    for s in range(1, len(words)):
        for t in range(s, len(words)):
            factor = 2 ** A[s] * multiplier ** (P[-1] - P[t])
            g = sum(offsets[s - 1:t])
            cs = sum((int(denom * (centers[j] - centers[j - 1])) * 2 ** (A[j] - A[s]) * multiplier ** (P[t] - P[j]) for j in range(s, t + 1)))
            need(g == factor * cs, 'exact obligation: g == factor * cs')
            grouping_checks += 1
    return dict(words=words, repeats=repeats, multiplier=multiplier, bits=n.bit_length(), total_length=A[-1], offset_signs=[(z > 0) - (z < 0) for z in offsets], grouping_checks=grouping_checks, form_product=str(product))
E, C, G = ('000111110', '110', '0101000')

def U(q):
    return E + C * q + G
return_rows = []
for q in range(101):
    aa, cc, dd = coeff(U(q))
    s, L = (7 + 2 * q, 16 + 3 * q)
    need(aa == 3 ** s and dd == 2 ** L, 'exact obligation: aa == 3 ** s and dd == 2 ** L')
    need(cc == 472 * 3 ** (s - 3) - 31 * 2 ** (L - 7), 'exact obligation: cc == 472 * 3 ** (s - 3) - 31 * 2 ** (L - 7)')
    need((aa >= dd) == (q >= 29), 'exact obligation: (aa >= dd) == (q >= 29)')
    need(3 * s < 2 * L, 'exact obligation: 3 * s < 2 * L')
    x = source(U(q))
    y = apply(x, U(q))
    need(2 ** (3 * q + 9) * (128 * y + 31) == 3 ** (2 * q + 4) * (27 * x + 472), 'exact obligation: 2 ** (3 * q + 9) * (128 * y + 31) == 3 ** (2 * q + 4) * (27 * x + 472)')
    need(v(3, 128 * y + 31) == 2 * q + 4, 'exact obligation: v(3, 128 * y + 31) == 2 * q + 4')
    need(v(2, 27 * x + 472) == 3 * q + 9, 'exact obligation: v(2, 27 * x + 472) == 3 * q + 9')
    if q < 29:
        return_rows.append((F(cc, dd - aa), q))
fixed_bound, maximizing_q = max(return_rows)
need(maximizing_q == 28, 'exact obligation: maximizing_q == 28')
cases = []
for p in (3, 5):
    for words in (['1', '110'], ['110', '1'], ['1', '110', '1110', '110', '1'], ['110', '110', '1'], [U(29), C, '1']):
        for base in (1, 2, 5, 11):
            ks = [base + j % 3 for j in range(len(words))]
            cases.append(budget_vector(words, ks, p))
aa, cc, dd = coeff('110', correction=-1)
need((aa, cc, dd) == (9, -5, 8), 'exact obligation: (aa, cc, dd) == (9, -5, 8)')
need(apply(5, '110' * 20, correction=-1) == 5, "exact obligation: apply(5, '110' * 20, correction=-1) == 5")
need((aa - dd) * 5 + cc == 0, 'exact obligation: (aa - dd) * 5 + cc == 0')
need(3 ** 17 < 2 ** 27, 'exact obligation: 3 ** 17 < 2 ** 27')
need(4860 < 4913, 'exact obligation: 4860 < 4913')
need(43740 < 83521, 'exact obligation: 43740 < 83521')
out = dict(return_identity_checks=101, maximum_contracting_fixed_point=str(fixed_bound), maximum_contracting_fixed_point_float=float(fixed_bound), maximizing_q=maximizing_q, vector_cases=cases, negative_control=dict(word='110', source=5, fixed_point_numerator=0), exponents=dict(period_then_common_run_then_full_valuation='4860/4913', two_periods_then_common_run_then_half_valuation='43740/83521'))
