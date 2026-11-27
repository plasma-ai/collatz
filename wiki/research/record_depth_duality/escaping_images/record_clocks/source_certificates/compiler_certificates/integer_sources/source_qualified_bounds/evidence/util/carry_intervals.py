"""Exact complete rational carry intervals for one unchanged native pair.

The Stern--Brocot neighbors certify the minimum denominator over the
entire rational interval. No denominator census or floating pruning is used.
"""
from .check_support import need, output_path
from fractions import Fraction as F
from math import gcd
import json

def orbit(g):
    values = [g]
    digits = []
    while g % 8 in (0, 7):
        e = int(g % 8 == 7)
        g = (9 * g + e) // 8
        digits.append(e)
        values.append(g)
    return (values, digits)

def simplest(lower, upper):
    need(0 < lower <= upper < 1, '0 < lower <= upper < 1')
    ln, ld, rn, rd = (0, 1, 1, 0)
    while True:
        mn, md = (ln + rn, ld + rd)
        med = F(mn, md)
        if lower <= med <= upper:
            need(rn * ld - ln * rd == 1 and gcd(mn, md) == 1, 'rn * ld - ln * rd == 1 and gcd(mn, md) == 1')
            need(ln * lower.denominator < lower.numerator * ld, 'ln * lower.denominator < lower.numerator * ld')
            need(rn * upper.denominator > upper.numerator * rd, 'rn * upper.denominator > upper.numerator * rd')
            return (med, ((ln, ld), (rn, rd)))
        if med < lower:
            a, b = (lower.numerator, lower.denominator)
            k = (a * ld - b * ln - 1) // (b * rn - a * rd)
            need(k >= 1, 'k >= 1')
            ln += k * rn
            ld += k * rd
        else:
            a, b = (upper.numerator, upper.denominator)
            k = (b * rn - a * rd - 1) // (a * ld - b * ln)
            need(k >= 1, 'k >= 1')
            rn += k * ln
            rd += k * ld

def brute_small():
    for a in range(1, 20):
        for b in range(a + 2, 25):
            L = F(a, b + 1)
            U = F(a + 1, b)
            theta, neighbors = simplest(L, U)
            for v in range(1, theta.denominator):
                lo = (L.numerator * v + L.denominator - 1) // L.denominator
                hi = U.numerator * v // U.denominator
                need(lo > hi, 'lo > hi')

def main():
    brute_small()
    G = 434769975929407
    A = 4281226692487
    g, e = orbit(G)
    a, eta = orbit(A)
    need(len(e) == 23 and len(eta) == 22 and (0 < A < G), 'len(e) == 23 and len(eta) == 22 and (0 < A < G)')
    rows = []
    previous = None
    for N in range(len(eta) + 1):
        L = F(a[N], g[N] + 1)
        U = F(a[N] + 1, g[N])
        if previous:
            need(previous[0] <= L <= U <= previous[1], 'previous[0] <= L <= U <= previous[1]')
        previous = (L, U)
        theta, neighbors = simplest(L, U)
        u, v = (theta.numerator, theta.denominator)
        c = [v * a[t] - u * g[t] for t in range(N + 1)]
        need(all((-v <= x <= u for x in c)), 'all((-v <= x <= u for x in c))')
        need(all((8 * c[t + 1] == 9 * c[t] + v * eta[t] - u * e[t] for t in range(N))), 'all((8 * c[t + 1] == 9 * c[t] + v * eta[t] - u * e[t] for t in range(N)))')
        need(F(a[N], g[N]) >= L and F(a[N], g[N]) <= U, 'F(a[N], g[N]) >= L and F(a[N], g[N]) <= U')
        need(v <= g[N], 'v <= g[N]')
        odd_theta = F(a[N], g[N] + int(g[N] % 2 == 0))
        ou, ov = (odd_theta.numerator, odd_theta.denominator)
        oc = [ov * a[t] - ou * g[t] for t in range(N + 1)]
        need(L <= odd_theta <= U and 0 < odd_theta < 1, 'L <= odd_theta <= U and 0 < odd_theta < 1')
        need(ov % 2 == 1 and ov <= g[N] + 1, 'ov % 2 == 1 and ov <= g[N] + 1')
        need(all((-ov <= x <= ou for x in oc)), 'all((-ov <= x <= ou for x in oc))')
        (ln, ld), (rn, rd) = neighbors
        need(v == ld + rd and rn * ld - ln * rd == 1, 'v == ld + rd and rn * ld - ln * rd == 1')
        rows.append(dict(N=N, lower=str(L), upper=str(U), theta=str(theta), min_denominator=v, neighbors=neighbors, carry0=c[0], last_carry=c[-1], terminal_ratio=str(F(a[N], g[N])), odd_theta=str(odd_theta), odd_denominator=ov))
    result = dict(source=G, donor=A, input_digits=''.join(map(str, e)), output_digits=''.join(map(str, eta)), original_price=str(F(A, G)), rows=rows)
    with open(output_path(__file__), 'w') as stream:
        json.dump(result, stream, indent=2)
