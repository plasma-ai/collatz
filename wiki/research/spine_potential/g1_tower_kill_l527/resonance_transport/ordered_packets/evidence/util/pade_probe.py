"""Finite exact Pade first test for a separate determinant direction."""

from fractions import Fraction
from math import gcd, lcm


def need(condition, message):
    if not condition:
        raise ValueError(message)


def v2(n):
    need(n != 0, 'nonzero valuation')
    return (abs(n) & -abs(n)).bit_length()-1


def kernel(matrix):
    rows, columns = len(matrix), len(matrix[0])
    a = [list(row) for row in matrix]
    pivots = []
    for j in range(columns):
        r = len(pivots)
        pivot = next((i for i in range(r, rows) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        divisor = a[r][j]
        a[r] = [x/divisor for x in a[r]]
        for i in range(rows):
            if i != r:
                factor = a[i][j]
                a[i] = [x-factor*y for x, y in zip(a[i], a[r])]
        pivots.append(j)
    free = next(j for j in range(columns) if j not in pivots)
    result = [Fraction(0) for _ in range(columns)]
    result[free] = Fraction(1)
    for i, j in enumerate(pivots):
        result[j] = -a[i][free]
    need(any(result) and all(sum(x*y for x, y in zip(row, result)) == 0
                            for row in matrix), 'nonzero exact kernel')
    return result, len(pivots)


def probe(family, n):
    def depth(i):
        if family == 'defect':
            return 3 if i == 2 else 2+i
        if family == 'thue_morse':
            return 2+i+(i.bit_count() % 2)
        return 2+i

    cutoff = 4*n+12
    s = 0
    terms = [Fraction(1)]
    valuations = [0]
    for i in range(1, cutoff+2):
        s += depth(i)
        terms.append(Fraction(2**(i+s), 3**s))
        valuations.append(i+s)
    m = n-1
    rows = [[terms[k-j] for j in range(n+1)] for k in range(m+1, m+n+1)]
    qs, rank = kernel(rows)
    ps = [sum(qs[j]*terms[k-j] for j in range(min(k, n)+1)) for k in range(m+1)]
    need(all(sum(qs[j]*terms[k-j] for j in range(n+1)) == 0
             for k in range(m+1, m+n+1)), 'exact Pade kernel')
    den = lcm(*(a.denominator for a in qs+ps))
    qints, pints = [int(den*a) for a in qs], [int(den*a) for a in ps]
    B, A = sum(qints), sum(pints)
    common = gcd(A, B)
    need(common != 0, 'nonzero evaluated pair')
    A //= common
    B //= common
    if B < 0:
        A, B = -A, -B
    need(B != 0, 'nonzero denominator value')
    remainder = B*sum(terms[:cutoff+1])-A
    need(remainder != 0, 'nonzero finite remainder')
    V = v2(remainder.numerator)-v2(remainder.denominator)
    tail_bound = v2(B)+valuations[cutoff+1]
    need(tail_bound > V, 'infinite-tail valuation certificate')
    H = max(abs(A), 3**depth(0)*abs(B))
    sign = (2**V > H)-(2**V < H) if V >= 0 else -1
    return dict(family=family, n=n, numerator_degree=m, denominator_rank=rank,
                kernel_dimension=n+1-rank, zero_constant=qs[0] == 0,
                A=A, B=B, V=V, height_bits=H.bit_length(),
                margin_sign=sign, tail_bound=tail_bound, cutoff=cutoff)



def run():
    data = [probe(family, n) for family in ('ramp', 'defect', 'thue_morse')
            for n in (2, 4, 6, 8)]
    expected = {
        'ramp': [(19,15), (50,39), (93,77), (148,126)],
        'defect': [(12,7), (49,53), (92,111), (147,200)],
        'thue_morse': [(23,11), (58,58), (96,131), (161,254)],
    }
    for family, pairs in expected.items():
        rows = [r for r in data if r['family'] == family]
        need([(r['V'], r['height_bits']) for r in rows] == pairs,
             'full stated Pade valuation and height table')
        need(all(r['kernel_dimension'] == 1 for r in rows), 'one-dimensional kernels')
    need([r['zero_constant'] for r in data] == [False]*4+[True]+[False]*7,
         'exceptional zero-constant denominator retained')
    return data
