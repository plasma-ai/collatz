"""Exact RREF replay of the declared native cumulative-volume witness.

This is an author check, not independent verification standing. Rational RREF
computes the real kernels, so no LLL or integral-basis assumption is used.
"""

def emit(**record):
    print(json.dumps(record))
import json
from fractions import Fraction as F
from pathlib import Path
from flint import ctx, fmpq_mat
ctx.threads = 1
P, Q, R = (243, 128, 115)
lam = F(Q, P)

def need(flag, message):
    if not flag:
        raise ArithmeticError(message)

def v2(n):
    need(n > 0, 'positive valuation input')
    return (n & -n).bit_length() - 1

def qm(a):
    return fmpq_mat([[str(x) for x in row] for row in a])

def kernel(a):
    mat, rank = qm(a).rref()
    n = mat.ncols()
    pivots = []
    for i in range(rank):
        pivots.append(next((j for j in range(n) if mat[i, j])))
    result = []
    for free in range(n):
        if free in pivots:
            continue
        v = [F(0)] * n
        v[free] = F(1)
        for i, j in enumerate(pivots):
            v[j] = -F(str(mat[i, free]))
        need(all((sum((x * y for x, y in zip(v, row))) == 0 for row in a)), 'RREF kernel equation')
        result.append(v)
    return result

def gramdet(bs):
    if not bs:
        return F(1)
    return F(str(qm([[sum((x * y for x, y in zip(a, b))) for b in bs] for a in bs]).det()))

def multiply(v):
    w = [-Q * x for x in v] + [F(0)]
    for i, x in enumerate(v):
        w[i + 1] += P * x
    return w

def run():
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets/native_cumulative.json').read_text())
    word = data['word']
    m = data['m']
    original = int(data['original'])
    y0 = int(data['source_y0'])
    need(y0 > 0 and y0 % R == 106, 'positive original coset')
    need(R * original == 36 * y0 - 251, 'complete original dictionary')
    need(len(word) == 2 * m, 'full horizon')
    n = original
    odd_endpoints = [n]
    native = []
    literal = []
    for bit in word:
        for k in (2, 3) if bit else (3, 2):
            need(v2(n + 1) == k, 'exact odd conductor')
            for _ in range(k):
                need(n % 2 == 1, 'literal odd input')
                literal.append(n)
                n = (3 * n + 1) // 2
            need(n % 2 == 0 and v2(n) == 1, 'complete even conductor')
            literal.append(n)
            n //= 2
            native.append((k, 1))
            odd_endpoints.append(n)
        y = (R * n + 251) // 36
        need(36 * y == R * n + 251, 'paired endpoint integer dictionary')
    need(min(literal + [n]) >= original, 'entire noncontracting literal prefix')
    need(len(literal) == 14 * m, 'all literal steps replayed')
    ks = [v2(x + 1) for x in odd_endpoints]
    vs = [x + 1 >> k for x, k in zip(odd_endpoints, ks)]
    a = K = 0
    qs = []
    for j, v in enumerate(vs):
        qs.append(F(2 ** a * v, 3 ** K) - vs[0])
        if j < len(native):
            K += ks[j]
            a += 1 + ks[j + 1]
    c = F(4, P * 2 ** ks[0])
    vv = [34 + 9 * bit for bit in word]
    need(all((qs[2 * j + 2] - qs[2 * j] == c * lam ** j * vv[j] for j in range(2 * m))), 'native normalized increments')
    good = F(str(qm([[vv[1 + i + j] for j in range(m)] for i in range(m)]).det()))
    need(good != 0 and str(good) == data['good_minor'], 'good final increment order')
    prod = F(1)
    pieces = []
    for t in range(m - 1):
        width = 2 * m - t - 1
        n = width - 1
        H = [[vv[n + h - i] for i in range(width)] for h in range(1, t + 2)]
        bs = kernel(H)
        need(len(bs) == 2 * m - 2 * t - 2, 'whole good ladder rank')
        ratio = gramdet([multiply(b) for b in bs]) / (gramdet(bs) * P ** (2 * len(bs)))
        need(ratio > 0, 'positive squared volume')
        prod *= ratio
        pieces.append(str(ratio))
    need(prod < 1, 'native cumulative inequality is false')
    need(prod == F(data['ratio_squared']), 'RREF agrees with the retained rational product')
    emit(**{'status': 'pass', 'm': m, 'native_bursts': len(native), 'literal_steps': len(literal), 'original': str(original), 'source_y0': str(y0), 'normalized_good_minor': str(good), 'whole_literal_prefix_noncontracting': True, 'product_less_than_one': True, 'kernel_method': 'rational RREF, no LLL or lattice saturation assumption'})
    for mult, carry, seed, expected in ((3, -1, 5, F(8, 9)), (3, -1, 17, F(2048, 2187)), (5, 1, 13, F(128, 125)), (5, 1, 17, F(128, 125))):
        n = seed
        odd = steps = 0
        for _ in range(100):
            odd += n % 2
            n = (mult * n + carry) // 2 if n % 2 else n // 2
            steps += 1
            if n == seed:
                break
        need(n == seed, 'actual affine control returns')
        ratio = F(2 ** steps, mult ** odd)
        need(ratio == expected, 'native homogeneous return multiplier')
        emit(**{'control': [mult, carry, seed], 'literal_period': steps, 'odd_count': odd, 'normalized_W_period_ratio': str(ratio), 'global_premise_missing': 'positive real limit' if ratio < 1 else 'finite real limit'})
