"""Verify exact stored primal/dual witnesses without rerunning a float search."""
import json
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from flint import fmpz_mat
from util.checks import need
from util.native import dot, kernel_row, lift, native


def main():
    path = Path(__file__).resolve().parents[1] / 'assets' / 'primal_dual.json'
    records = json.loads(path.read_text())
    need([(x['seed'], x['N']) for x in records] == [(27, 24), (837799, 80)],
         'both declared original-source LP certificates')
    summary = []
    for item in records:
        seed, n = item['seed'], item['N']
        ell, b = 3*n//4, n+1
        m = b+ell
        data = native(seed, m+1)
        _, gs, ys, ds = data[:4]
        t = [[ds[k-i] for i in range(b)] for k in range(b, m)]
        w, u = list(reversed(ys[1:b+1])), list(reversed(gs[1:b+1]))
        a = item['primal']
        need(len(a) == b and all(type(x) is int for x in a), 'integer primal domain')
        need(gcd(*a) == 1, 'primitive primal coordinates')
        price, lower = kernel_row(a, data, n, ell)
        full = lift(seed, a, data)
        gam = full['gamma']
        need(gam != 0 and gam == item['primitive_gamma'], 'native useful Gamma')
        primal = [F(x, gam) for x in a]
        raw = dot(list(map(abs, primal)), w)
        need(dot(primal, u) == 1 and all(dot(primal, row) == 0 for row in t),
             'exact rational primal feasibility')
        need(raw == F(item['raw_optimum']) and price == raw/2**ell,
             'primal objective equals stored raw and normalized values')
        need(price == F(item['normalized_price']) and lower == F(item['normalized_lower']),
             'exact price and finite native lower bound')
        sigma = [F(x) for x in item['exact_dual_subgradient']]
        need(len(sigma) == b and all(abs(x) <= 1 for x in sigma), 'all dual norm inequalities')
        need(all(not primal[i] or sigma[i]*primal[i] == abs(primal[i]) for i in range(b)),
             'dual equality at every nonzero primal coordinate')
        residual = [w[i]*sigma[i]-raw*u[i] for i in range(b)]
        denominator = lcm(*(x.denominator for x in residual))
        residual_integer = [int(x*denominator) for x in residual]
        rank = fmpz_mat(t).rank()
        need(fmpz_mat(t+[residual_integer]).rank() == rank,
             'exact dual residual belongs to the entire constraint row space')
        need(b-rank == item['dimension'], 'full rational kernel dimension')
        need(lcm(*(x.denominator for x in primal)) == int(item['rational_denominator']),
             'complete denominator of the rational optimum')
        need(full == item['full_lift'], 'every retained original affine coefficient and content')
        need((full['A']*seed+full['B']) % 2**m == 0, 'complete original conductor')
        future_y = sum(abs(primal[i])*ys[m-i] for i in range(b))
        future_g = sum(abs(primal[i])*gs[m-i] for i in range(b))
        factors = [F(3, 2)**ell*raw/future_y, future_y/future_g, future_g/3**ell]
        need(factors == [F(x) for x in item['factors']], 'all three exact factors')
        need(factors[0]*factors[1]*factors[2] == price, 'exact price factorization')
        need(factors[2] >= 1, 'signed cancellation factor')
        summary.append(dict(seed=seed, N=n, normalized_price=str(price),
                            finite_lower_bound=str(lower), primitive_gamma=str(gam),
                            coefficient_bits=max(abs(x).bit_length() for x in a),
                            original_content=str(full['content'])))
    need(F(records[0]['normalized_price']) == F(28393263606255, 27191803904),
         'explicit original27 exact optimum')
    return summary
