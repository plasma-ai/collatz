"""Exact ordinary controls for lifting the inverse density potential.

The specimens are known convergent: their displayed odd runs reach
an explicit power of two. Large exponents are retained as exponents, not huge logs.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from depth_forest_potential import phi, factor, A, need

HERE = Path(__file__).resolve().parent.parent/"output"


def full_depth(n):
    horizon = 13*(n+1).bit_length()
    value, best = n, 0
    for t in range(horizon+1):
        best = max(best, 3*valuation(value+1, 2)-2*t)
        value = (3*value+1)//2 if value % 2 else value//2
    return best


def valuation(n, p):
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def exponent(r, depth=6):
    # Lift the discrete log of the depth-dependent unit to modulus 3^(r+6), then select
    # a lift which fails at the next modulus. The elementary order
    # ord_(3^k)(2)=2*3^(k-1) proves existence at each finite step.
    target = 3**depth-2**(depth+1)
    m, b = r+depth, 0
    for k in range(2, m+1):
        period = 2*3**(k-2)
        options = [b+j*period for j in range(3)
                   if pow(2, b+j*period, 3**k) == target % (3**k)]
        need(len(options) == 1, 'unique elementary ternary exponent lift')
        b = options[0]
    period = 2*3**(m-1)
    b = next(b+j*period for j in range(3)
             if pow(2, b+j*period, 3**(m+1)) != target % (3**(m+1)))
    if b < depth+3:
        b += 3*period
    return b-depth-1


def main():
    ordinary_branch = {n: full_depth(n) for n in (191, 382, 127)}
    need(ordinary_branch == {191: 18, 382: 16, 127: 21}, 'ordinary branch control')
    rows = []
    for r in range(1, 5):
        K = exponent(r)
        need(K >= 2 and K % 2 == 1, 'positive odd exponent')
        q, rem = divmod(2**K+1, 3**6)
        need(rem == 0 and q % 2 == 1 and q % 3 != 0, 'ordinary root q')
        x = 64*q-1
        need(valuation(x+1, 2) == 6 and valuation(x+1, 3) == 0,
             'boundary root coordinates')
        need(valuation(2*x+1, 3) == r, 'exact unbounded even-step recharge')
        z = x
        for j in range(6):
            need(z % 2 == 1 and valuation(z+1, 2) == 6-j,
                 'six literal odd steps')
            z = (3*z+1)//2
        need(z == 2**K, 'known convergent endpoint')
        gain = 3**r * phi(16, 0)/phi(18, 6)
        need(gain == F(800*3**r, 7137), 'exact content-weighted potential gain')
        if r >= 2:
            need(gain > 1, 'arithmetic recharge defeats pointwise contraction')
        rows.append(dict(r=r, K=K, source_bits=x.bit_length(),
                         source_formula='64*(2^K+1)/729-1',
                         D_x=18, D_even_inverse=16, gain=str(gain)))
    # All-positive convergent odd inverse chains force an unbounded
    # correction to any depth-only potential that grows along them.
    L, M = 8, 3**7
    power = 2**M
    points = [F(2**j*(power+1), 3**j)-1 for j in range(L+1)]
    for j, p in enumerate(points):
        need(p.denominator == 1 and p > 0, 'ordinary inverse chain')
        if j:
            need(p.numerator % 2 == 1 and (3*p+1)/2 == points[j-1],
                 'literal odd inverse edge')
            need(valuation(p.numerator+1, 2) == j, 'exact inverse-chain depth')
    need(phi(21, 7)/phi(18, 6) > F(54, 25), 'growing pure-odd potential')
    live = []
    for r in (6, 8, 12):
        depth = 10
        K = exponent(r, depth)
        target = 3**depth-2**(depth+1)
        need(K >= 2 and K % 2 == 1, 'live-block positive power')
        need((pow(2, K, 3**(depth+1))+1) % (3**depth) == 0 and
             (pow(2, K, 3**(depth+1))+1) % (3**(depth+1)) != 0,
             'exact depth-many ternary factors of the power plus one')
        m = depth+r
        need((pow(2, K+depth+1, 3**(m+1))-target) % (3**m) == 0 and
             (pow(2, K+depth+1, 3**(m+1))-target) % (3**(m+1)) != 0,
             'exact live recharge valuation')
        states = [(28, 0)]+[(max(3*j, 28-2*j), j) for j in range(1, r+1)]
        need(all(D > 15 for D, _ in states), 'pruning kills the proposed live block')
        gain = phi(3*r, r)/phi(30, 10)
        price = F(2**(r+1), 3**r)
        paid_gain = gain*price**3
        closed_paid_gain = 4*(F(64, 125)**r+F(96, 125)**r)/phi(30, 10)
        need(paid_gain == closed_paid_gain < 1, 'cubic full-block price repair')
        live.append(dict(r=r, K=K, source_formula='1024*(2^K+1)/59049-1',
                         full_depth_states=states, collapsed_block_gain=str(gain),
                         inverse_price_factor=str(price),
                         cubic_price_gain=str(paid_gain)))
    need(F(live[-1]['collapsed_block_gain']) > 1, 'long live block did not beat local potential')
    even_control = 2*(2**10-1)
    need(even_control % 6 == 0 and valuation(even_control+1, 3) == 0 and
         valuation(2*even_control+1, 3) == 0, 'unchanged even-edge content')
    report = dict(ordinary_branch=ordinary_branch,
                  recharge=rows, live_recharge_blocks=live,
                  cubic_price_even_factor=str(8/A**2),
                  cubic_price_even_control=even_control,
                  odd_chain=dict(L=L, M=M, full_D='3j for j>=1',
                  initial_D=0, first_return_boundary_j=6,
                  phi_edge_6_to_7=str(phi(21, 7)/phi(18, 6))))
    (HERE/'depth_forest_arithmetic.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()
