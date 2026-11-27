"""No large register is materialized: exact bounds for the symbolic family.

The accompanying proof uses a cube-fibre kernel vector and the qualified
8x-9 stripping lemma, then prices the resulting informative vector anew.
This check tests the explicit inequalities, not an absent large matrix.
"""
from .check_support import need, output_path
from fractions import Fraction as F
from math import comb
from .native import original

def check_bound(m):
    L = (3 * m + 1) // 2
    H = (2 * L + 1) ** 2
    P = L * H
    need(m % 2 == 1 and 2 * L == 3 * m + 1 and (L < 2 * m), 'm % 2 == 1 and 2 * L == 3 * m + 1 and (L < 2 * m)')
    need((H + 1) ** L > (2 * L * H + 1) ** m, '(H + 1) ** L > (2 * L * H + 1) ** m')
    need(P < 8 ** m, 'P < 8 ** m')
    r = F(9, 8)
    bound = F(2 * P, 9) * r ** (-(m - 1) // 2) + F(P, 8 ** m) * r ** L
    need(bound < F(1, 2 ** 300), 'bound < F(1, 2 ** 300)')
    ratio_poly = F(3 * m + 7, 3 * m + 1) * F(3 * m + 8, 3 * m + 2) ** 2
    need(ratio_poly * F(8, 9) < 1, 'ratio_poly * F(8, 9) < 1')
    need(ratio_poly * r ** 3 / F(64) < 1, 'ratio_poly * r ** 3 / F(64) < 1')

def check_dilated_signed(j):
    eta0 = [0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1]
    eta = [x for x in eta0 for _ in range(j)]
    N = len(eta) - 2 * j
    e = [eta[t] - eta[t + j] + eta[t + 2 * j] for t in range(N)]
    need(all((x in (0, 1) for x in e)), 'all((x in (0, 1) for x in e))')
    a = original(eta)
    g = [a[t] - a[t + j] + a[t + 2 * j] for t in range(N + 1)]
    v = 8 ** (2 * j) - 8 ** j * 9 ** j + 9 ** (2 * j)
    u = 8 ** (2 * j)
    need(g[0] > a[0] > 0 and v * a[0] == u * g[0], 'g[0] > a[0] > 0 and v * a[0] == u * g[0]')
    need(all((8 * g[t + 1] == 9 * g[t] + e[t] for t in range(N))), 'all((8 * g[t + 1] == 9 * g[t] + e[t] for t in range(N)))')
    c = [v * a[t] - u * g[t] for t in range(N + 1)]
    need(all((-(v - u) <= x <= 0 for x in c)), 'all((-(v - u) <= x <= 0 for x in c))')
    need(all((8 * c[t + 1] == 9 * c[t] + v * eta[t] - u * e[t] for t in range(N))), 'all((8 * c[t + 1] == 9 * c[t] + v * eta[t] - u * e[t] for t in range(N)))')

def main():
    for h in (1, 2, 3, 4):
        d = 6 * h + 1
        m = 2 ** (6 * h) - 1
        need(sum((comb(d, j) for j in range(1, 3 * h + 1))) == m, 'sum((comb(d, j) for j in range(1, 3 * h + 1))) == m')
    need(F(2, 9) + F(81, 512) ** 63 < F(1, 4), 'F(2, 9) + F(81, 512) ** 63 < F(1, 4)')
    check_bound(4095)
    for j in (1, 2, 3):
        check_dilated_signed(j)
