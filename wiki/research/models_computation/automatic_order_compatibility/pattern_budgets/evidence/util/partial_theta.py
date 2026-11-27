"""Exact checks for the partial-theta irrationality argument.

These finite checks validate the identities used in the written proof.
They do not substitute for its all-degree denominator and height bounds.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from core import H, J, affine, v2, terminal_source, replay, native_replay

def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if not out[k]:
            del out[k]
    return out

def shift(a, k, sign=1):
    return {i + k: sign * v for i, v in a.items()}

def mul(a, b):
    out = {}
    for i, ai in a.items():
        for j, bj in b.items():
            out[i + j] = out.get(i + j, 0) + ai * bj
    return {k: v for k, v in out.items() if v}

def evaluate(a, q):
    return sum((v * q ** k for k, v in a.items()), F(0))

def gaussians(N):
    row = [{0: 1}]
    for n in range(1, N + 1):
        row = [add(row[j] if j < len(row) else {}, shift(row[j - 1], n - j) if j else {}) for j in range(n + 1)]
    return row

def approximant(N):
    G = gaussians(N)
    Q = [shift(G[j], N * j, (-1) ** j) for j in range(N + 1)]
    P = []
    for n in range(N + 1):
        p = {}
        for j in range(n + 1):
            p = add(p, shift(Q[j], (n - j) * (n - j - 1) // 2))
        P.append(p)
    if not max((max(x, default=0) for x in P + Q)) <= N * N:
        raise ValueError('max((max(x, default=0) for x in P + Q)) <= N * N')
    return (P, Q)

def error_coefficient(Q, n):
    out = {}
    for j in range(min(n, len(Q) - 1) + 1):
        out = add(out, shift(Q[j], (n - j) * (n - j - 1) // 2))
    return out

def check():
    symbolic = []
    numerical = []
    for N in range(1, 13):
        P, Q = approximant(N)
        for n in range(N + 1, 2 * N + 1):
            if not not error_coefficient(Q, n):
                raise ValueError('not error_coefficient(Q, n)')
        for n in range(2 * N + 1, 2 * N + 5):
            e = n * (n - 1) // 2 - N * n + N * (3 * N + 1) // 2
            expected = {e: (-1) ** N}
            for k in range(N + 1, 2 * N + 1):
                expected = mul(expected, {0: 1, n - k: -1})
            if not error_coefficient(Q, n) == expected:
                raise ValueError('error_coefficient(Q, n) == expected')
        symbolic.append(dict(N=N, degree_bound=N * N, first_error_q_degree=N * (3 * N + 1) // 2))
        if N > 8:
            continue
        for base, m, d in ((3, 1, 1), (3, 2, 3), (5, 1, 1)):
            q = F(2 ** (25 * d), base ** (16 * d))
            z = F(2 ** (19 + 25 * m), base ** (12 + 16 * m))
            if not (0 < q < 1 and 0 < z < 1):
                raise ValueError('0 < q < 1 and 0 < z < 1')
            if not q.denominator ** 2 < 2 ** (3 * v2(q.numerator)):
                raise ValueError('q.denominator ** 2 < 2 ** (3 * v2(q.numerator))')
            pv = sum((evaluate(x, q) * z ** i for i, x in enumerate(P)), F(0))
            qv = sum((evaluate(x, q) * z ** i for i, x in enumerate(Q)), F(0))
            scale = q.denominator ** (N * N) * z.denominator ** N
            if not (scale * pv).denominator == (scale * qv).denominator == 1:
                raise ValueError('(scale * pv).denominator == (scale * qv).denominator == 1')
            trunc = sum((z ** n * q ** (n * (n - 1) // 2) for n in range(2 * N + 6)), F(0))
            err = scale * (qv * trunc - pv)
            expected = v2(q.numerator) * N * (3 * N + 1) // 2
            expected += v2(z.numerator) * (2 * N + 1)
            if not v2(err.numerator) - v2(err.denominator) == expected:
                raise ValueError('v2(err.numerator) - v2(err.denominator) == expected')
            numerical.append(dict(N=N, base=base, m=m, d=d, first_error_valuation=expected, cleared_P_bits=(scale * pv).numerator.bit_length(), cleared_Q_bits=(scale * qv).numerator.bit_length()))
    aH, dH, cH = affine(H)
    aJ, dJ, cJ = affine(J)
    lamH, lamJ = (F(aH, dH), F(aJ, dJ))
    rH, rJ = (F(cH, aH - dH), F(cJ, aJ - dJ))
    E = (lamH - 1) * (rH - rJ)
    if not E > 0:
        raise ValueError('E > 0')
    ladders = []
    for m, d, count in ((1, 1, 4), (3, 2, 5), (8, 3, 4), (31, 1, 3), (80, 1, 2)):
        exponents = [m + d * k for k in range(count)]
        word = ''.join((J * k + H for k in exponents))
        A, b = terminal_source(word)
        tops = replay(A, word)
        endpoint, native = native_replay(A, word)
        if not endpoint == b == tops[-1]:
            raise ValueError('endpoint == b == tops[-1]')
        q, z = (lamJ ** (-d), lamH ** (-1) * lamJ ** (-m))
        product = z ** count * q ** (count * (count - 1) // 2)
        series = sum((z ** j * q ** (j * (j - 1) // 2) for j in range(1, count + 1)), F(0))
        if not F(A) + rJ == product * (F(b) + rJ) - E * series:
            raise ValueError('F(A) + rJ == product * (F(b) + rJ) - E * series')
        ladders.append(dict(m=m, d=d, count=count, exponents=exponents, A=A, b=b, native_clock=native, initial_bits=A.bit_length(), recurrence_remainder_v2=v2(product.numerator)))
    out = dict(symbolic=symbolic, exact_approximants=numerical, H=[aH, dH, cH], J=[aJ, dJ, cJ], E=str(E), rH=str(rH), rJ=str(rJ), ladders=ladders, standing='author-recorded proof; no claim of general subsystem termination')
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
    print('symbolic degrees', len(symbolic), 'exact approximants', len(numerical), 'same-integer ladders', len(ladders), 'E', E)
if __name__ == '__main__':
    check()
