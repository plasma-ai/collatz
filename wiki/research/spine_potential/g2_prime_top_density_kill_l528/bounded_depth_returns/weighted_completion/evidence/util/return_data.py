"""Literal data, canonical normalization and saturated integer kernels."""

from __future__ import annotations

import math
from fractions import Fraction

from flint import fmpz_mat

from .common import need
from .normalization import orbit


def data(tag, seed, length=600):
    result = orbit(tag, seed, length)
    result.update(vals=result['z'], exps=result['e'], deps=result['d'])
    return result


def full_digit(length=600):
    return data('full_digit', 4, length)


def v2(value):
    need(value != 0, 'valuation needs a nonzero integer')
    return (abs(value) & -abs(value)).bit_length() - 1


def int_kernel(rows, ncols):
    """Saturated integer basis of {v in Z^ncols : row . v = 0 for all rows}."""
    M = fmpz_mat([[rows[s][j] for s in range(len(rows))] for j in range(ncols)])
    H, U = M.hnf(transform=True)
    rk = M.rank()
    basis = [[int(U[i, j]) for j in range(ncols)] for i in range(rk, ncols)]
    for b in basis:
        for r in rows:
            need(sum(x * y for x, y in zip(r, b)) == 0, 'kernel vector')
    return basis


def normalize(D):
    p, q = D['p'], D.get('q', 2)
    aa, rs, us, ww, ee, dd = [], [], [], [], [], []
    for t in range(len(D['vals'])):
        w = Fraction(D['P'][t] + abs(D['E'][t]), q**t)
        a = aa[-1] if aa else 0
        while p ** (a + 1) <= w:
            a += 1
        while p**a > w:
            a -= 1
        need(0 <= a <= D['O'][t], 'normalization level is available from prefix')
        M = p**a
        r = (D['E'][t] * pow(q, -t, M)) % M
        u = (D['vals'][t] - r) // M
        weight = Fraction(D['P'][t] + abs(D['E'][t] - q**t * r), M * q**t)
        need(r == D['vals'][t] % M, 'adaptive residues tape-computable')
        need(0 <= u < p * max(1, abs(D['vals'][0])), 'bounded actual quotient')
        need(weight < p + 1, 'flat complete source weight')
        aa.append(a)
        rs.append(r)
        us.append(u)
        ww.append(weight)
        if t:
            exp = D['exps'][t - 1] + aa[t - 1] - aa[t]
            need(exp >= 0, 'integral modified multiplier')
            num = p ** D['exps'][t - 1] * rs[t - 1] + D['deps'][t - 1] - q * rs[t]
            need(num % M == 0, 'adaptive digit integrality')
            digit = num // M
            need(q * us[t] == p**exp * us[t - 1] + digit, 'adaptive transport')
            need(digit % 2 == us[t - 1] % 2, 'adaptive output parity')
            if q == 2:
                need(exp in (0, 1), 'modified shortcut multiplier is 1 or p')
                need(-2 <= digit <= p, 'bounded modified digit')
            ee.append(exp)
            dd.append(digit)
    OO = [D['O'][t] - aa[t] for t in range(len(aa))]
    need(all(OO[t + 1] - OO[t] == ee[t] for t in range(len(ee))), 'modified count')
    return dict(a=aa, r=rs, u=us, w=ww, e=ee, d=dd, O=OO)


def ideal(p, z0, c, T):
    """Ideal shadow quantities for t < T, from xi = z0 + c."""
    xi = z0 + c
    one_c = 1 + c
    R = xi / one_c
    Ob, yb = [], []
    for t in range(T):
        # Ob_t = ceil(log_p(2^t/(1+c)))
        k = 0
        while Fraction(p) ** k * one_c < 2**t:
            k += 1
        while Fraction(p) ** (k - 1) * one_c >= 2**t:
            k -= 1
        Ob.append(k)
        y = xi * Fraction(p) ** k / 2**t
        need(R <= y < p * R, 'ideal value in [R,pR)')
        yb.append(y)
    ub = [math.floor(y) for y in yb]
    eb = [Ob[t + 1] - Ob[t] for t in range(T - 1)]
    db = []
    for t in range(T - 1):
        need(eb[t] in (0, 1), 'ideal clock increment')
        need(2 * yb[t + 1] == p ** eb[t] * yb[t], 'exact ideal multiplicative step')
        d = 2 * ub[t + 1] - p ** eb[t] * ub[t]
        need(-1 <= d <= p - 1, 'ideal digit range')
        need((d - ub[t]) % 2 == 0, 'ideal digit parity')
        db.append(d)
    return dict(xi=xi, R=R, Ob=Ob, yb=yb, ub=ub, eb=eb, db=db)


def integer_row(row):
    den = math.lcm(*(x.denominator for x in row))
    vals = [int(x * den) for x in row]
    g = math.gcd(*vals)
    return [x // g for x in vals] if g else vals
