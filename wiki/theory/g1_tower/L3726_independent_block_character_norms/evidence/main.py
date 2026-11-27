"""Check exact block-character ranks and the symbolic deep-return family.

Run from the repository root with uv run --no-sync python and this path.
Allow ten seconds, one thread and 1 GiB. Default and --quick have the same
coverage. Retained matrices and minors are witnesses, recomputed from the
actual integer sources. No files are written and no floating ranks are used.
"""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'L3724_residual_block_moments/evidence/util'))
from residual_model import checker, require, orbit, zval


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def valuations(q, primes):
    result = []
    numerator, denominator = q.numerator, q.denominator
    for p in primes:
        e = 0
        while numerator % p == 0:
            numerator //= p
            e += 1
        while denominator % p == 0:
            denominator //= p
            e -= 1
        result.append(e)
    require(numerator == denominator == 1, 'complete prime factorization')
    return result


def rank(matrix):
    a = [list(map(F, row)) for row in matrix]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][j]
        a[r] = [v / q for v in a[r]]
        for i in range(r + 1, len(a)):
            q = a[i][j]
            a[i] = [x - q * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def determinant(matrix):
    a = [list(map(F, row)) for row in matrix]
    value = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            value = -value
        q = a[j][j]
        value *= q
        for i in range(j + 1, len(a)):
            f = a[i][j] / q
            a[i] = [x - f * y for x, y in zip(a[i], a[j])]
    return value


def main():
    evidence_parser(__doc__).parse_args()
    rows = json.loads((HERE / 'assets/block_ranks.json').read_text())
    require(len(rows) == 9, 'nine retained source cuts')
    deep = {}
    for row in rows:
        n, a, toll, N = int(row['n']), row['a'], row['c'], row['N']
        xs = orbit(n, a, toll, N)
        starts = [t for t in range(N) if t == 0 or xs[t] % 2 != xs[t-1] % 2]
        marks = [zval(xs[t], a, toll) for t in starts]
        require(starts == row['starts'] and marks == row['marks'], 'actual block starts')
        generators = [F(2), F(a)] + [F(z, marks[0]) for z in marks[1:]]
        require(generators == list(map(F, row['generators'])), 'actual generators')
        primes = row['primes']
        require(primes == sorted(set(primes)) and all(map(prime, primes)), 'prime coordinates')
        columns = [valuations(q, primes) for q in generators]
        matrix = list(map(list, zip(*columns)))
        require(matrix == row['matrix'], 'valuation matrix')
        r = rank(matrix)
        require(r == row['rank'] and len(generators) == row['columns'], 'exact rank')
        require(len(generators) - r == row['deficiency'], 'exact deficiency')
        minor = [[matrix[i][j] for j in row['pivot_columns']] for i in row['pivot_rows']]
        require(len(minor) == r and all(len(v) == r for v in minor), 'maximal square minor')
        require(determinant(minor) == row['nonzero_minor'] != 0, 'retained determinant')
        for relation in row['relations']:
            require(len(relation) == len(generators), 'relation dimension')
            require(all(sum(x*y for x, y in zip(line, relation)) == 0 for line in matrix), 'exact relation')
        if n == 65535:
            deep[N] = (r, len(generators), row['nonzero_minor'])
    require(deep == {23: (4, 4, 1), 40: (11, 11, -1)}, 'two full-rank complete returns')
    for d in range(3, 64, 2):
        xs = orbit(2**d - 1, 3, 1, d + 2)
        require([x % 2 for x in xs[:d+2]] == [1]*d + [0, 1], 'complete deep-return word')
        m, k = (3**d - 1)//2, (3**d + 1)//4
        require([zval(xs[t], 3, 1) for t in [0, d, d+1]] == [2**d, 2*m, 2*k], 'symbolic marks')
        require(m > 1 and k > 1 and gcd(m, k) == gcd(m*k, 6) == 1, 'separate nonbranch prime factors')
    print('All block ranks, exact minors and symbolic deep-return instances passed.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
