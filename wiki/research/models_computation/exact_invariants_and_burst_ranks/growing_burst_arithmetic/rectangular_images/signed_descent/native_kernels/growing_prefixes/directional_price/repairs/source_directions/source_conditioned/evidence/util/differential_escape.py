"""Exact source-direction escape by two differentiated Pade pairs.

All displayed bounds pay both resulting polynomials, their full primitive
common factor, and the unchanged initial source. No finite result proves
an infinite-source exclusion. Rational operations use all primes.
"""
from .common import need
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
import json
from itertools import combinations
from flint import fmpz_mat, fmpz_poly, ctx
from .source_budget_checks import realize, chart_x, chart_y, WORDS, native
ctx.threads = 1
X = fmpz_poly([0, 1])

def ev(a, x):
    return sum((F(int(c)) * x ** i for i, c in enumerate(a.coeffs())))

def height(a, x):
    return sum((abs(int(c)) * x ** i for i, c in enumerate(a.coeffs())))

def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)

def coeffs(a):
    return list(map(int, a.coeffs()))

def order(a):
    return next((i for i, v in enumerate(a.coeffs()) if v), None)

def make_pairs(e, ys, N):
    b = N + 1
    M = len(e)
    T = [[e[b + t - i] for i in range(b)] for t in range(M - b)]
    K = fmpz_mat(T + [ys[1:b + 1][::-1]])
    H, U = K.transpose().hnf(transform=True)
    rows = [[int(U[j, i]) for i in range(b)] for j in range(b) if all((H[j, k] == 0 for k in range(H.ncols())))]
    B = fmpz_mat(rows).lll()
    pairs = []
    E = fmpz_poly(e)
    for j in range(B.nrows()):
        A = fmpz_poly([int(B[j, i]) for i in range(b)])
        P = fmpz_poly(coeffs(A * E)[:b])
        need(order(A * E - P) is None or order(A * E - P) >= M, 'Exact evidence obligation at source line 55')
        pairs.append((A, P))
    pairs.sort(key=lambda v: sum((abs(c) for c in coeffs(v[0]))))
    return pairs

def paid_pair(A, P, e, p, q, c, y0, precision):
    beta = F(q, p)
    G = A.gcd(P)
    if not G:
        raise ValueError('zero pair')
    aa, pp = (A // G, P // G)
    nu = order(G)
    reduced_precision = precision - nu
    residual = aa * fmpz_poly(e) - pp
    need(order(residual) is None or order(residual) >= reduced_precision, 'Exact evidence obligation at source line 70')
    d = max(aa.degree(), pp.degree())
    value = p ** d * (p * y0 * ev(aa, beta) + c * ev(pp, beta))
    need(value.denominator == 1, 'Exact evidence obligation at source line 73')
    need(value.numerator % q ** reduced_precision == 0, 'Exact evidence obligation at source line 74')
    bill = p ** d * (p * y0 * height(aa, beta) + abs(c) * height(pp, beta))
    need(abs(value) <= bill, 'Exact evidence obligation at source line 76')
    record = dict(A=coeffs(A), P=coeffs(P), full_common_factor=coeffs(G), original_degree=max(A.degree(), P.degree()), primitive_A=coeffs(aa), primitive_P=coeffs(pp), primitive_degree=d, lost_origin_order=nu, precision=reduced_precision, value=str(value), exact_full_bill=str(bill), log2_bill_over_conductor=lg(bill / q ** reduced_precision), useful=bool(value), log2_abs_value_over_conductor=lg(abs(value) / q ** reduced_precision) if value else None)
    if value:
        need(bill >= q ** reduced_precision, 'Exact evidence obligation at source line 87')
    return record

def run_case(label, p, q, c, y0, e, ys, N, guards=None, saved_pairs=None):
    M = len(e)
    beta = F(q, p)
    pairs = saved_pairs or make_pairs(e, ys, N)
    for A, P in pairs:
        need(p * y0 * ev(A, beta) + c * ev(P, beta) == 0, 'Exact evidence obligation at source line 96')
        need(order(A * fmpz_poly(e) - P) is None or order(A * fmpz_poly(e) - P) >= M, 'Exact evidence obligation at source line 97')
    out = dict(label=label, p=p, q=q, c=c, y0=str(y0), N=N, M=M, zero_pair_count=len(pairs), original_guards=guards)
    if label in ('fixed ceiling', 'guarded delayed binary'):
        R = p - q
        for j, digit in enumerate(e):
            y, nxt = (ys[j], ys[j + 1])
            carry = c * digit
            h = p * (2 * carry - R) * y + carry * (carry + q)
            need(q * q * nxt * (nxt + 1) == p * p * y * (y + 1) + h, 'Exact evidence obligation at source line 106')
            need(q * q * (nxt * (nxt + 1) - y * (y + 1)) > 0, 'Exact evidence obligation at source line 107')
            if label == 'guarded delayed binary':
                need(h == p * R * ((2 * digit - 1) * y + digit), 'Exact evidence obligation at source line 109')
        out['adjacent_product_identity_checked'] = True
    for A, P in pairs:
        if ev(A, beta) == 0 and ev(P, beta) == 0:
            paid = paid_pair(A, P, e, p, q, c, y0, M)
            if paid['useful']:
                out['common_factor_escape'] = paid
                break
    for (A1, P1), (A2, P2) in combinations(pairs, 2):
        W = A1 * P2 - A2 * P1
        if not W:
            continue
        need(order(W) >= M and ev(W, beta) == 0, 'Exact evidence obligation at source line 122')
        C = A1.derivative() * A2 - A1 * A2.derivative()
        D = P1.derivative() * A2 - P2.derivative() * A1
        v = p * y0 * ev(C, beta) + c * ev(D, beta)
        need(v == -c * ev(W.derivative(), beta), 'Exact evidence obligation at source line 126')
        if not v:
            continue
        divisor = X ** M * fmpz_poly([-q, p])
        R, rem = divmod(W, divisor)
        need(rem == 0, 'Exact evidence obligation at source line 132')
        need(v == -c * p * beta ** M * ev(R, beta), 'Exact evidence obligation at source line 133')
        paid = paid_pair(C, D, e, p, q, c, y0, M - 1)
        need(paid['useful'], 'Exact evidence obligation at source line 135')
        out['derivative_escape'] = dict(input_A1=coeffs(A1), input_P1=coeffs(P1), input_A2=coeffs(A2), input_P2=coeffs(P2), W=coeffs(W), residual_R=coeffs(R), simple_native_root=True, **paid)
        break
    print(json.dumps(dict(label=label, N=N, M=M, derivative={k: out['derivative_escape'][k] for k in ('primitive_degree', 'precision', 'log2_bill_over_conductor', 'log2_abs_value_over_conductor', 'full_common_factor')} if 'derivative_escape' in out else None, root_removal={k: out['common_factor_escape'][k] for k in ('primitive_degree', 'precision', 'log2_bill_over_conductor')} if 'common_factor_escape' in out else None)), flush=True)
    return out

def ceiling(p, q, N=48, saved=None):
    M = N + 1 + 3 * N // 4
    ys, e = ([1], [])
    for _ in range(M):
        a = -p * ys[-1] % q
        e.append(a)
        ys.append((p * ys[-1] + a) // q)
    pairs = [(fmpz_poly(saved['A']), fmpz_poly(saved['P'])), (fmpz_poly(saved['bezout']['A2']), fmpz_poly(saved['bezout']['P2']))] if saved else None
    return run_case('fixed ceiling', p, q, 1, 1, e, ys, N, saved_pairs=pairs)

def delayed(p, q, N=24):
    L = 3 * N // 4
    M = N + 1 + L
    e = [int(j == L or (j >= L + 2 and (j - L - 2) % 4 < 2)) for j in range(M)]
    ys = realize(e, p, q, 106 if p == 243 else 0, p - q if p != 9 else 1)
    x0 = chart_x(ys[0], p)
    need(x0.denominator == 1 and x0 > 0, 'Exact evidence obligation at source line 169')
    bits = [int(b) for v in e for b in WORDS[p][v]]
    data = native(int(x0), len(bits))
    need(data[4] == bits, 'Exact evidence obligation at source line 172')
    for j, y in enumerate(ys):
        need(chart_y(data[0][j * len(WORDS[p][0])], p) == y, 'Exact evidence obligation at source line 174')
    for j in range(len(bits) + 1):
        need(2 ** j * data[0][j] == 3 ** data[6][j] * int(x0) + data[5][j], 'Exact evidence obligation at source line 176')
    guards = dict(x0=str(x0), clocks=len(bits), terminal_odds=data[6][-1], terminal_offset=str(data[5][-1]), full_bank=True)
    return run_case('guarded delayed binary', p, q, p - q, ys[0], e, ys, N, guards)
