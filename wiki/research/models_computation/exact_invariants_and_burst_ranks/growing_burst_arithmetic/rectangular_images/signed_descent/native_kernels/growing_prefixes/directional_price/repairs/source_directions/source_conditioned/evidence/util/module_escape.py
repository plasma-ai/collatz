"""Polynomial-module reduction of differential escape, with all primes paid.

Source-zero module basis has determinant a nonzero rational multiple of
X^M(pX-q). Rational row reduction is exact; both final polynomials are
cleared together and then reduced by their full integer coefficient gcd.
"""
from .common import need
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path
import json
from flint import fmpq_poly as QP, fmpz_poly as ZP, ctx
from .differential_escape import coeffs, order, paid_pair
from .source_budget_checks import realize, native
from .common import lift
ctx.threads = 1
X = QP([0, 1])

def ev(a, z):
    return sum((F(str(v)) * z ** i for i, v in enumerate(a.coeffs())))

def lp(v):
    if not v[0] and (not v[1]):
        return None
    return max(range(2), key=lambda j: (v[j].degree(), j))

def sub(v, w, a):
    return [v[j] - a * w[j] for j in range(2)]

def weak_popov(u, v):
    basis = [u, v]
    while lp(basis[0]) == lp(basis[1]):
        j = lp(basis[0])
        if basis[0][j].degree() < basis[1][j].degree():
            basis.reverse()
        d = basis[0][j].degree() - basis[1][j].degree()
        a = X ** d * (basis[0][j].leading_coefficient() / basis[1][j].leading_coefficient())
        basis[0] = sub(basis[0], basis[1], a)
        need(lp(basis[0]) is not None, 'Exact evidence obligation at source line 44')
    for i in range(2):
        j = lp(basis[i])
        lead = basis[i][j].leading_coefficient()
        basis[i] = [b / lead for b in basis[i]]
    return sorted(basis, key=lp)

def remainder(v, basis):
    out = [QP([]), QP([])]
    while lp(v) is not None:
        j = lp(v)
        degree = v[j].degree()
        if degree >= basis[j][j].degree():
            a = X ** (degree - basis[j][j].degree()) * (v[j].leading_coefficient() / basis[j][j].leading_coefficient())
            v = sub(v, basis[j], a)
        else:
            term = X ** degree * v[j].leading_coefficient()
            out[j] += term
            v[j] -= term
    return out

def test(row, peel_first=False):
    p, q, c, y0, M = (row['p'], row['q'], row['c'], int(row['y0']), row['M'])
    beta = F(q, p)
    if row['label'] == 'fixed ceiling':
        e, ys = ([], [y0])
        for _ in range(M):
            e.append(-p * ys[-1] % q)
            ys.append((p * ys[-1] + e[-1]) // q)
    elif row['label'] == 'guarded delayed binary':
        L = M - row['N'] - 1
        e = [int(j == L or (j >= L + 2 and (j - L - 2) % 4 < 2)) for j in range(M)]
        ys = realize(e, p, q, 106 if p == 243 else 0, p - q if p != 9 else 1)
        need(ys[0] == y0, 'Exact evidence obligation at source line 79')
    else:
        data = native(y0, M)
        e, ys = (data[3], data[2])
    E = QP(e)
    U = [QP([c]), c * E - p * ys[-1] * X ** M]
    V = [QP([]), (p * X - q) * X ** M]
    for A, P in (U, V):
        need(p * y0 * ev(A, beta) + c * ev(P, beta) == 0, 'Exact evidence obligation at source line 88')
    basis = weak_popov(U, V)
    det = basis[0][0] * basis[1][1] - basis[1][0] * basis[0][1]
    quotient, rem = divmod(det, X ** M * (p * X - q))
    need(rem == 0 and quotient.degree() == 0 and quotient, 'Exact evidence obligation at source line 92')
    for A, P in basis:
        need(p * y0 * ev(A, beta) + c * ev(P, beta) == 0, 'Exact evidence obligation at source line 94')
        residual = A * E - P
        need(not residual or next((i for i, v in enumerate(residual.coeffs()) if v)) >= M, 'Exact evidence obligation at source line 96')
    old = row['derivative_escape']
    a, b = (QP(old['primitive_A']), QP(old['primitive_P'])) if peel_first else (QP(old['A']), QP(old['P']))
    input_precision = old['precision'] if peel_first else M - 1
    before = p * y0 * ev(a, beta) + c * ev(b, beta)
    reduced = remainder([a, b], basis)
    after = p * y0 * ev(reduced[0], beta) + c * ev(reduced[1], beta)
    need(before == after and before != 0, 'Exact evidence obligation at source line 103')
    den = lcm(*(F(str(v)).denominator for poly in reduced for v in poly.coeffs()))
    ints = [[int(F(str(v)) * den) for v in poly.coeffs()] for poly in reduced]
    content = 0
    for arow in ints:
        for v in arow:
            content = gcd(content, v)
    need(content > 0, 'Exact evidence obligation at source line 110')
    A, P = (ZP([v // content for v in arow]) for arow in ints)
    paid = paid_pair(A, P, e, p, q, c, y0, input_precision)
    need(paid['useful'], 'Exact evidence obligation at source line 113')
    result = dict(label=row['label'], p=p, q=q, source=str(y0), N=row['N'], M=M, common_factor_removed_before_module=peel_first, popov_degrees=[basis[j][j].degree() for j in range(2)], basis=[[[str(v) for v in poly.coeffs()] for poly in brow] for brow in basis], original_specialization=str(before), rational_remainder=[[str(v) for v in poly.coeffs()] for poly in reduced], all_prime_denominator=str(den), coefficient_content=str(content), primitive_multiplier=str(F(den, content)), paid=paid)
    if row['label'] == 'guarded delayed binary':
        delta, c0 = {9: (2, 5), 243: (36, 251), 2187: (128, 2363)}[p]
        ordinary = int(row['original_guards']['x0'])
        aa = ZP(paid['primitive_A'])
        pp = ZP(paid['primitive_P'])
        d = paid['primitive_degree']
        left = p ** (d + 1) * c * ev(aa, beta)
        right = p ** (d + 1) * c0 * ev(aa, beta) + delta * c * p ** d * ev(pp, beta)
        need(left.denominator == right.denominator == 1, 'Exact evidence obligation at source line 130')
        need(left * ordinary + right == delta * F(paid['value']), 'Exact evidence obligation at source line 131')
        result['ordinary_pullback'] = dict(source=str(ordinary), A=str(left), B=str(right), denominator=delta, full_original_guard=True)
    if row['label'].startswith('native '):
        a = paid['primitive_A']
        degree = len(a) - 1
        b = degree + 1
        ell = 3 * degree // 4
        dd = native(y0, max(M, b + ell))
        need(all((sum((a[i] * dd[3][k - i] for i in range(b))) == 0 for k in range(b, b + ell))), 'Exact evidence obligation at source line 140')
        gamma = sum((a[i] * dd[1][b - i] for i in range(b)))
        bill = sum((abs(a[i]) * dd[2][b - i] for i in range(b)))
        result['native_gamma'] = str(gamma)
        result['native_dimension'] = degree
        result['native_L'] = ell
        result['native_bill'] = str(bill)
        if gamma:
            price = F(bill, 2 ** ell * abs(gamma))
            result['native_price'] = str(price)
            result['log2_native_price'] = log2(price.numerator) - log2(price.denominator)
        pad = row['N'] - degree
        padded = [0] * pad + a
        old_L = 3 * row['N'] // 4
        old_b = row['N'] + 1
        need(all((sum((padded[i] * dd[3][k - i] for i in range(old_b))) == 0 for k in range(old_b, old_b + old_L))), 'Exact evidence obligation at source line 155')
        bank = lift(y0, padded, dd)
        need(bank['gamma'] == gamma and bank['bill'] == bill, 'Exact evidence obligation at source line 158')
        result['original_window_row'] = padded
        result['original_window_bank'] = bank
        if gamma:
            original_price = F(bill, 2 ** old_L * abs(gamma))
            result['original_window_price'] = str(original_price)
            result['log2_original_window_price'] = log2(original_price.numerator) - log2(original_price.denominator)
    print(json.dumps(dict(label=row['label'], p=p, N=row['N'], peel_first=peel_first, popov_degrees=result['popov_degrees'], primitive_degree=paid['primitive_degree'], precision=paid['precision'], denominator_bits=den.bit_length(), content_bits=content.bit_length(), log2_bill_over_conductor=paid['log2_bill_over_conductor'], native_gamma=result.get('native_gamma'), log2_native_price=result.get('log2_native_price'))), flush=True)
    return result
