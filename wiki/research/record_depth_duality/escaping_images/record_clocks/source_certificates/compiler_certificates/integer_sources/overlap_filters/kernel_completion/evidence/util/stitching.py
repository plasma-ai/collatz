"""Exact first tests of normalized finite recurrences and overlap stitching."""
from pathlib import Path
from fractions import Fraction as F
import json
from flint import fmpz_mat, fmpq_mat, nmod_mat
HERE = Path(__file__).resolve().parent
from util.helpers import need
R = F(9, 8)
PRIME = 1000003

def trim(c):
    while len(c) > 1 and (not c[-1]):
        c.pop()
    return c

def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)

def same(a, b):
    return mul(a['P'], b['Q']) == mul(b['P'], a['Q'])

def dual(word, g, m, n):
    need(len(word) >= m + n, 'exact finite obligation')
    es = word[:m + n]
    gs = [g]
    for e in es:
        gs.append((9 * gs[-1] + e) / 8)
    f = [b - a for a, b in zip(gs, gs[1:])]
    q = fmpz_mat([[es[i + j + 1] - es[i + j] for j in range(n)] for i in range(m)])
    qr = int(q.rank())
    if qr == 0:
        need(not any(f), 'exact finite obligation')
        y = [F(0)] * m
    else:
        red, rr = nmod_mat(q.transpose().tolist(), PRIME).rref()
        need(rr == qr, 'exact finite obligation')
        ii = [next((j for j in range(m) if red[i, j])) for i in range(qr)]
        rows = [[int(q[i, j]) for j in range(n)] for i in ii]
        red, rr = nmod_mat(rows, PRIME).rref()
        need(rr == qr, 'exact finite obligation')
        jj = [next((j for j in range(n) if red[i, j])) for i in range(qr)]
        mat = fmpq_mat([[int(q[i, j]) for i in ii] for j in jj])
        fy = fmpq_mat([[str(f[j])] for j in jj])
        yy = mat.solve(fy)
        y = [F(0)] * m
        for i, z in zip(ii, yy.tolist()):
            y[i] = F(str(z[0]))
        need(all((sum((y[i] * int(q[i, j]) for i in range(m))) == f[j] for j in range(n))), 'exact finite obligation')
    z = [F(0)] * (m + 1)
    z[0] = -1
    for i, v in enumerate(y):
        z[i] -= 9 * v
        z[i + 1] += 8 * v
    z = trim(z)
    d = len(z) - 1
    need(sum((c * R ** j for j, c in enumerate(z))) == -1, 'exact finite obligation')
    delta = [b - a for a, b in zip(es, es[1:])]
    need(all((sum((z[k] * delta[j + k] for k in range(d + 1))) == 0 for j in range(n - 1))), 'exact finite obligation')
    Q = [x / z[-1] for x in reversed(z)]
    need(Q[0] == 1, 'exact finite obligation')
    P = [sum((Q[k] * delta[j - k] for k in range(min(j, d) + 1))) for j in range(d)] or [F(0)]
    P = trim(P)
    L = n + d - 1
    need(all((sum((Q[k] * delta[j - k] for k in range(min(j, d) + 1))) == (P[j] if j < len(P) else 0) for j in range(L))), 'exact finite obligation')
    return dict(m=m, n=n, degree=d, agreement=L, y=y, zeta=z, P=P, Q=Q, y_norm=sum(map(abs, y)), source=g)

def periodic_source(period):
    p = 0
    for j, e in enumerate(period):
        p = 9 * p + e * 8 ** j
    return -F(p, 9 ** len(period) - 8 ** len(period))

def continuation(pair, count):
    out = []
    P, Q = (pair['P'], pair['Q'])
    for j in range(count):
        out.append((P[j] if j < len(P) else 0) - sum((Q[k] * out[j - k] for k in range(1, min(j, len(Q) - 1) + 1))))
    return out

def encode(obj):
    if isinstance(obj, F):
        return str(obj)
    if isinstance(obj, dict):
        return {k: encode(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [encode(x) for x in obj]
    return obj

def run():
    rows = []
    for txt in ['01', '001', '0011', '001011']:
        per = list(map(int, txt))
        w = (per * 200)[:200]
        g = periodic_source(per)
        pairs = [dual(w, g, m, 3 * m) for m in [6, 9, 13, 19, 28, 40]]
        for a, b in zip(pairs, pairs[1:]):
            need(a['n'] > b['m'] and b['n'] > a['m'], 'exact finite obligation')
            need(min(a['agreement'], b['agreement']) >= a['degree'] + b['degree'], 'exact finite obligation')
            need(same(a, b), 'exact finite obligation')
        need(continuation(pairs[0], 180) == [F(w[i + 1] - w[i]) for i in range(180)], 'exact finite obligation')
        rows.append(dict(period=txt, source=g, pairs=pairs))
    w = list(map(int, '101110110101001'))
    g = F(6487, 433)
    a = dual(w, g, 5, 10)
    delta = continuation(a, 40)
    es = [F(w[0])]
    for dd in delta:
        es.append(es[-1] + dd)
    need(es[:15] == w, 'exact finite obligation')
    bad = next((i for i, v in enumerate(es) if v not in (0, 1)))
    need(bad >= 15, 'exact finite obligation')
    num, den = (g.numerator, g.denominator)
    native = []
    for _ in range(40):
        e = -9 * num * pow(den, -1, 8) % 8
        if e > 1:
            break
        native.append(e)
        num = (9 * num + e * den) // 8
    need(native[:15] == w, 'exact finite obligation')
    positive = dict(word=''.join(map(str, w)), source=g, pair=a, predicted_first_nonbinary_index=bad, predicted_first_nonbinary_value=es[bad], native_rational_digits=''.join(map(str, native)), native_rational_length=len(native))
    q = 7
    boundary = dict(P=[F(0)] * (q - 1) + [F(1)], Q=[F(1)] * (q + 1))
    bd = continuation(boundary, 20)
    need(bd[:q - 1] == [0] * (q - 1) and bd[q - 1] == 1 and (bd[q] == -1), 'exact finite obligation')
    binary = [0]
    for d in bd:
        binary.append(binary[-1] + d)
    need(all((v in (0, 1) for v in binary)), 'exact finite obligation')
    zero = dict(P=[F(0)], Q=[F(1)])
    need(not same(zero, boundary), 'exact finite obligation')
    result = dict(periodic_chains=rows, positive_rational=positive, sharp_boundary=dict(q=q, P=boundary['P'], Q=boundary['Q'], binary=binary))
    need(encode(result) == json.loads((HERE.parent / 'assets/stitching_tests.json').read_text()), 'retained exact recurrence witnesses')
    pass
    pass
    return result
