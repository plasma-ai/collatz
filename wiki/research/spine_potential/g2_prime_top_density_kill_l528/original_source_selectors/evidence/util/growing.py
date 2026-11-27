"""A fully paid full-D-zero selector whose halving cofactor grows.

This repairs bounded cofactors, but supplies no common future, output
divergence, or cofinal outputs at one original source.
"""
from .common import J, T, depth, envelope, need
R = 59049
STEP = 497664
N0 = 71071
WORD = '111111010100110'

def select(n):
    need(n >= 1 << 55 and (n - N0) % STEP == 0, 'original cylinder')
    b = n.bit_length() - 1
    k = (3 * b + 13) // 5
    need(5 * k >= 3 * b + 9 and k <= b - 20, 'precision inequalities')
    need((4131 * n - 1213) % 2048 == 0, 'integral endpoint')
    q = (4131 * n - 1213) // 2048
    need((272 * n - 419) % 243 == 0, 'integral source')
    m0 = (272 * n - 419) // 243
    i = -q * pow(R, -1, 1 << k) % (1 << k)
    m = m0 + (1 << 15) * i
    y = q + R * i
    need(depth(n) == 5 and depth(m) == 6, 'fixed source depths')
    need(32 * J(m) < J(n), 'whole original source payment')
    x = m
    actual_word = ''
    for _ in WORD:
        actual_word += str(x % 2)
        x = T(x)
    need(actual_word == WORD and x == y, 'literal original prefix')
    need(y % (1 << k) == 0 and 16 * n < 8 * y < 17 * n, 'output size')
    u = y >> k
    need(1 << b + 1 - k < u < 1 << b - k + 3, 'growing cofactor bounds')
    need((u + 1) ** 3 <= 1 << 2 * k, 'complete even-head certificate')
    dy, at, cut = envelope(y)
    need(dy == 0, 'full envelope, not an observed prefix')
    for _ in range(k):
        need(x % 2 == 0, 'literal even head')
        x = T(x)
    need(x == u, 'actual cofactor after halving')
    return dict(n=n, m=m, bits=b, k=k, phase=i, output=y, cofactor=u, full_D=dy, full_D_cut=cut)

def main():
    results = []
    for bits in [55, 64, 96, 128, 256, 512, 1024, 2048]:
        h = ((1 << bits) - N0 + STEP - 1) // STEP
        results.append(select(N0 + STEP * h))
    data = dict(results=results, theorem='paid finite full-D-zero output with a cofactor tending to infinity as the original tends to infinity', gap='varying original sources; no divergence transfer or fixed-original cofinality')
    return data
