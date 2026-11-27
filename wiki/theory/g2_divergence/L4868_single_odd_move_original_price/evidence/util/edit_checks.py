"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F

def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

def coeff(w):
    a, c = (1, 0)
    for i, e in enumerate(w):
        if e == '1':
            a *= 3
            c = 3 * c + 2 ** i
    return (a, c, 2 ** len(w))

def run(n, w):
    for e in w:
        need(n % 2 == int(e), 'exact obligation: n % 2 == int(e)')
        n = T(n)
    return n
edits = []
for p in range(7):
    d = 2 * 3 ** p
    u = '1' * p
    w = u + '1' + '0' * d
    v = u + '0' * d + '1'
    a, c, M = coeff(w)
    aa, cc, MM = coeff(v)
    need((a, M) == (aa, MM), 'exact obligation: (a, M) == (aa, MM)')
    delta = F(2 ** p * (2 ** d - 1), 3 ** (p + 1))
    need(delta.denominator == 1, 'exact obligation: delta.denominator == 1')
    n = -c * pow(a, -1, M) % M + M
    m = n - int(delta)
    need(0 < m < n and run(n, w) == run(m, v), 'exact obligation: 0 < m < n and run(n, w) == run(m, v)')
    edits.append(dict(prior_ones=p, gap=d, source_bits=n.bit_length(), same_future=True))
prices = []
for r in range(2, 9):
    K = 2 * 3 ** (r - 1)
    u = (2 ** K - 1) // 3 ** r
    need(3 ** r * u + 1 == 2 ** K and u % 2, 'exact obligation: 3 ** r * u + 1 == 2 ** K and u % 2')
    n = 2 ** r * u - 1
    a = K - 2
    need(2 ** (2 * a) < (n + 1) ** 3, 'exact obligation: 2 ** (2 * a) < (n + 1) ** 3')
    prices.append(dict(r=r, K=K, center_exponent=a, original_bits=n.bit_length()))
out = dict(integral_same_weight_moves=edits, initial_large_center_price_tests=prices)
