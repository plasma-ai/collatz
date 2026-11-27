"""Missing-final halving control, with genuine infinity semantics."""
from arithmetic import require, trits


def main():
    inf = float('inf')
    matrix = [[2, inf], [inf, 0]]
    comparison = [[-1, inf], [inf, 0]]
    final = [[0, inf]]

    def mul(a, b):
        return [[min(a[i][k] + b[k][j] for k in range(len(b)))
                 for j in range(len(b[0]))] for i in range(len(a))]

    def le(a, b):
        return all(x <= y for r, s in zip(a, b) for x, y in zip(r, s))

    def vector(n):
        ds = trits(n)
        v = [[ds[0] - 1], [0]]
        for _ in ds[1:]:
            v = mul(matrix, v)
        return v

    require(mul(matrix, comparison) == mul(comparison, matrix), 'whole-cone propagation')
    require(le(mul(final, comparison), [[-1, inf]]), 'whole-final strict payment')
    for n in range(3, 9):
        require(le(vector(n // 2), mul(comparison, vector(n))), 'actual seed pair')
    for n in range(2, 10001):
        require(mul(final, vector(n))[0][0] > mul(final, vector(n // 2))[0][0],
                'literal halving descent')
    require(mul([[0, 0]], vector(2)) == mul([[0, 0]], vector(1)),
            'missing-final-to-zero mutation fails')
    require(not le(mul(mul(final, matrix), comparison), [[-1, inf]]),
            'Collatz append-two boundary is rejected')
