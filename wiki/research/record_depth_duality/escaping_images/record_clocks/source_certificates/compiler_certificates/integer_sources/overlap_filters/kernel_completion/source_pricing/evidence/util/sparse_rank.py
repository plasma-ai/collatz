"""Exact sparse-source and rank tests; no claim of an E9 solution.

Checks the omitted census witnesses, exact sparse-cylinder minima used by
the one-minority-digit affordability exclusion, finite Cramer certificates,
and rational-continuation stitching on rank-deficient binary prefixes.
The entry point declares the environment and scope. No output files are written.
"""
import json
from fractions import Fraction
from pathlib import Path
from sympy import Matrix, Poly, Rational, Symbol, cancel
HERE = Path(__file__).resolve().parent
X = Symbol('x')
Z = Symbol('z')

def native(g):
    out = []
    while g % 8 in (0, 7):
        e = int(g % 8 == 7)
        out.append(e)
        g = (9 * g + e) // 8
        if not len(out) < 10000:
            raise ValueError('exact arithmetic obligation failed')
    return out

def sparse_minimum(N):
    """All words with <=1 ones or <=1 zeros, preserving zero residues."""
    modulus = 8 ** N
    inv9 = pow(9, -1, modulus)
    term = -inv9 % modulus
    best = modulus - 1
    witness = ('all_one', None)
    for t in range(N):
        for label, c in (('single_one', term), ('single_zero', (-1 - term) % modulus)):
            positive = c or modulus
            if positive < best:
                best = positive
                witness = (label, t)
        term = term * 8 * inv9 % modulus
    return (best, witness)

def matrix(word, m, n):
    if not len(word) == m + n:
        raise ValueError('exact arithmetic obligation failed')
    return Matrix(m, n, lambda i, j: word[i + j + 1] - word[i + j])

def cramer(Q):
    independent_rows = list(Q.T.rref()[1])
    q = len(independent_rows)
    n = Q.cols
    if q == 0:
        return (Matrix.eye(n), 1)
    A = Q[independent_rows, :]
    pivot_columns = list(A.rref()[1])
    P = A[:, pivot_columns]
    det = int(P.det())
    adj = P.adjugate()
    cols = []
    for j in range(n):
        if j in pivot_columns:
            continue
        c = Matrix.zeros(n, 1)
        c[j] = det
        v = -adj * A[:, j]
        for i, p in enumerate(pivot_columns):
            c[p] = v[i]
        cols.append(c)
    C = Matrix.hstack(*cols)
    if not Q * C == Matrix.zeros(Q.rows, C.cols):
        raise ValueError('exact arithmetic obligation failed')
    if not C.rank() == n - q:
        raise ValueError('exact arithmetic obligation failed')
    height = max((abs(int(v)) for v in C))
    if not height * height <= q ** q:
        raise ValueError('exact arithmetic obligation failed')
    return (C, height)

def continuation(word, m, n):
    Q = matrix(word, m, n)
    rels = Q.T.nullspace()
    if not rels:
        return None
    rel = rels[0]
    q = max((i for i, a in enumerate(rel) if a))
    delta = [word[j + 1] - word[j] for j in range(len(word) - 1)]
    if q == 0:
        if not all((delta[j] == 0 for j in range(n))):
            raise ValueError('exact arithmetic obligation failed')
        return (0, 0, n)
    denominator = sum((rel[q - i] / rel[q] * Z ** i for i in range(q + 1)))
    initial = sum((delta[j] * Z ** j for j in range(q)))
    numerator = Poly((initial * denominator).expand(), Z)
    numerator = sum((numerator.nth(j) * Z ** j for j in range(q)))
    F = cancel(numerator / denominator)
    for j in range(n):
        if not sum((rel[i] * delta[i + j] for i in range(q + 1))) == 0:
            raise ValueError('exact arithmetic obligation failed')
    return (F, q, n + q)

def run():
    omitted = [{'g': 8 ** k, 'lifetime': len(native(8 ** k))} for k in (12, 13)]
    if not [row['lifetime'] for row in omitted] == [12, 13]:
        raise ValueError('exact arithmetic obligation failed')
    if not all((row['g'] < 2 ** 42 for row in omitted)):
        raise ValueError('exact arithmetic obligation failed')
    if not (9 ** 18 > 8 ** 19 and 9 ** 16 < 8 ** 17):
        raise ValueError('exact arithmetic obligation failed')
    sparse_rows = []
    examined = 0
    best_budget = Fraction(0)
    best_case = None
    for m in range(1, 36):
        n = m + 1
        N = m + n
        g, witness = sparse_minimum(N)
        label, position = witness
        expected = [1] * N if label in ('all_one', 'single_zero') else [0] * N
        if position is not None:
            expected[position] = int(label == 'single_one')
        current = g
        for e in expected:
            if not current % 8 == (7 if e else 0):
                raise ValueError('exact arithmetic obligation failed')
            current = (9 * current + e) // 8
        denominator = (9 ** n - 8 ** n) * (g + 1) + 2 * n * 8 ** n
        numerator = 8 ** N
        if not numerator <= denominator:
            raise ValueError((N, m, n, g, witness))
        budget = Fraction(numerator, denominator)
        if budget > best_budget:
            best_budget = budget
            best_case = {'N': N, 'm': m, 'n': n, 'g': str(g), 'word': witness}
        examined += 1
        sparse_rows.append({'N': N, 'g': str(g), 'word': witness})
    cramer_rows = []
    stitch_rows = []
    for pattern in ((0,), (1,), (0, 1), (1, 0, 1), (1, 0, 0, 1, 0, 1, 1)):
        continuations = []
        for m in (8, 9, 10):
            n = 2 * m
            word = [pattern[i % len(pattern)] for i in range(m + n)]
            Q = matrix(word, m, n)
            C, H = cramer(Q)
            cramer_rows.append({'pattern': pattern, 'm': m, 'rank': Q.rank(), 'height': H, 'nullity': C.cols})
            F, q, L = continuation(word, m, n)
            continuations.append(F)
            stitch_rows.append({'pattern': pattern, 'm': m, 'q': q, 'agreement': L, 'function': str(F)})
        if not all((cancel(F - continuations[0]) == 0 for F in continuations)):
            raise ValueError('exact arithmetic obligation failed')
    delayed = [0] * 12 + [1] + [0] * 32
    delayed_ranks = []
    for m in (3, 7, 8, 10, 13):
        Q = matrix(delayed[:3 * m], m, 2 * m)
        delayed_ranks.append({'m': m, 'rank': Q.rank()})
    if not delayed_ranks[0]['rank'] == 0:
        raise ValueError('exact arithmetic obligation failed')
    if not any((row['rank'] == row['m'] for row in delayed_ranks[1:])):
        raise ValueError('exact arithmetic obligation failed')
    word = delayed[:21]
    m, n = (7, 14)
    modulus = 8 ** len(word)
    deposit = sum((e * 8 ** j * 9 ** (len(word) - 1 - j) for j, e in enumerate(word)))
    source = -deposit * pow(9 ** len(word), -1, modulus) % modulus
    source = source or modulus
    current = source
    for e in word:
        if not current % 8 == (7 if e else 0):
            raise ValueError('exact arithmetic obligation failed')
        current = (9 * current + e) // 8
    if not modulus * current == 9 ** len(word) * source + deposit:
        raise ValueError('exact arithmetic obligation failed')
    if not modulus * current % 9 ** len(word) == deposit % 9 ** len(word):
        raise ValueError('exact arithmetic obligation failed')
    Q = matrix(word, m, n)
    if not Q.rank() == m:
        raise ValueError('exact arithmetic obligation failed')
    budget = Fraction(8 ** (m + n), (9 ** n - 8 ** n) * (source + 1) + 2 * n * 8 ** n)
    if not budget < 1:
        raise ValueError('exact arithmetic obligation failed')
    out = {'census_omitted': omitted, 'correct_positive_sources_below_2pow42_surviving_12': 2 ** 18 - 1, 'actual_old_census_survival_threshold': 14, 'positive_sources_surviving_14': 2 ** 14 - 1, 'sparse_scope': 'Every <=1-minority word on N=2m+1, m=1..35; monotonicity reduces arbitrary n>m to this prefix, and the analytic proof bounds m<=35', 'sparse_windows': examined, 'sparse_largest_budget': str(best_budget), 'sparse_largest_case': best_case, 'sparse_selected_minima': sparse_rows, 'cramer_checks': cramer_rows, 'stitch_checks': stitch_rows, 'delayed_impulse_ranks': delayed_ranks, 'ternary_register_control': {'word': ''.join(map(str, word)), 'g': source, 'endpoint': current, 'm': m, 'n': n, 'rank': m, 'budget': str(budget)}}
if __name__ == '__main__':
    run()
