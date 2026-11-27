"""Actual-source block guards and the fixed-period denominator obstruction."""
from fractions import Fraction as F

def require(test, message):
    if not test:
        raise AssertionError(message)

def valuation_two(n):
    require(n > 0, 'positive valuation input')
    return (n & -n).bit_length() - 1

def literal(n, M, a=3):
    x = n
    w = ''
    P = C = 0
    for i in range(M):
        bit = x & 1
        w += str(bit)
        if bit:
            C = a * C + 2 ** i
            P += 1
            x = (a * x + 1) // 2
        else:
            x //= 2
    require(2 ** M * x == a ** P * n + C, 'full literal affine guard')
    return (x, w, P, C)

def blocks(n, H, a=3):
    q = F(1, a - 2)
    x, t = (n, 0)
    rows = []
    while t < H:
        z = F(x) + q
        d = valuation_two((a - 2) * x + 1)
        xx, w, P, C = literal(x, d + 1, a)
        require(w == '1' * d + '0', 'maximal odd run followed by one even')
        require(F(xx) + q == F(a ** d, 2 ** (d + 1)) * z + q / 2, 'exact shifted block')
        rows.append(dict(time=t, start=x, odd_count=d, end=xx))
        x = xx
        t += d + 1
    return dict(start=n, multiplier=a, rows=rows)

def run():
    cases = [blocks(27, 59), blocks(31, 56), blocks(1567, 7), blocks(7, 30, 5), blocks(13, 7, 5)]
    require([r['odd_count'] for r in cases[0]['rows'][:3]] == [2, 5, 1], 'actual 27 variable run sequence')
    x, w, P, C = literal(27, 9)
    D = 3 ** P - 2 ** len(w)
    require((x, w, P, C, D) == (121, '110111110', 7, 2903, 1675), 'variable-block witness')
    require(27 + 5 < 2 ** 9, 'the old periodic height bound does not extend')
    require((D * 27 + C) % 2 ** 9 == 0 and (D * 27 + C) % 2 ** 18 != 0, 'own fixed-period guard, one repetition only')
    require(D * 27 + C == 2 ** 9 * (x - 27), 'varying-word guard is just its affine equation')
    require(literal(27, 18)[1] != w * 2, 'literal second repetition fails')
    period_tests = []
    for j in range(1, 6):
        modulus = 2 ** (len(w) * j)
        residue = -C * pow(D, -1, modulus) % modulus
        xx, ww, PP, CC = literal(residue, len(w) * j)
        require(residue > 0 and ww == w * j, 'complete repeated-period parity guard')
        require((D * residue + C) % modulus == 0, 'fixed denominator congruence')
        period_tests.append(dict(repetitions=j, source=residue, source_bits=residue.bit_length()))
    result = dict(blocks=cases, variable_witness=dict(start=27, word=w, endpoint=x, count=P, carry=C, denominator=D, guard_numerator=D * 27 + C), period_tests=period_tests)
    return result
