"""The weak Monge identity and an explicit negative three-by-three minor."""
from fractions import Fraction as F
from itertools import permutations, product
from checks import require

def det(a):
    n = len(a)
    out = 0
    for p in permutations(range(n)):
        sign = (-1) ** sum((p[i] > p[j] for i in range(n) for j in range(i + 1, n)))
        value = sign
        for i in range(n):
            value *= a[i][p[i]]
        out += value
    return out

def check_monge():
    checks = 0
    for pattern in product((0, 1), repeat=8):
        C = [0]
        for bit in pattern:
            C.append(C[-1] + bit)
        m, n = (4, 3)
        e = [[k * (n - i) + k + C[m + i - k] - C[m + i] for k in range(1, n + 1)] for i in range(1, n + 1)]
        for i in range(n - 1):
            for k in range(n - 1):
                delta = e[i + 1][k + 1] + e[i][k] - e[i + 1][k] - e[i][k + 1]
                u = m + i - k
                require(delta == -1 + pattern[u - 1] - pattern[u], 'delta == -1 + pattern[u - 1] - pattern[u]')
                require(delta in (-2, -1, 0), 'delta in (-2, -1, 0)')
                checks += 1
    q = F(8, 9)
    e = [[3, 5, 8], [2, 4, 5], [1, 2, 3]]
    matrix = [[q ** v for v in row] for row in e]
    value = det(matrix)
    require(value == -q ** 10 * (1 - q) * (1 - q * q) < 0, 'value == -q ** 10 * (1 - q) * (1 - q * q) < 0')
    for i in range(2):
        for j in range(2):
            require(det([row[j:j + 2] for row in matrix[i:i + 2]]) >= 0, 'det([row[j:j + 2] for row in matrix[i:i + 2]]) >= 0')
    out = {'mixed_difference_checks': checks, 'counterexample_exponents': e, 'determinant': str(value), 'determinant_polynomial': '-q^10*(1-q)*(1-q^2)', 'standing': 'weak Monge is true; total positivity is false'}
    return out
