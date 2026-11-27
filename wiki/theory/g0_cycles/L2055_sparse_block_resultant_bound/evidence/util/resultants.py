"""First exact test of the sparse-rotation repair beyond mechanical words."""
from fractions import Fraction as F
from math import gcd
import json
from sympy import Poly, Symbol, resultant
from balanced import floor_word, rho_base
X = Symbol('X')

def check(bits, n=36, m=57, H=21):
    k = len(bits)
    h = sum(bits)
    if not gcd(k, h) == 1:
        raise ValueError('Required exact check failed: gcd(k, h) == 1')
    prefix = 0
    Q = 0
    ds = []
    for j, b in enumerate(bits):
        Q += 2 ** prefix * X ** (k - 1 - j)
        ds.append(F(prefix) - F(j * h, k))
        prefix += b
    f = X ** k - 2 ** h
    Res = abs(int(resultant(f, Q, X)))
    if not Res > 0:
        raise ValueError('Required exact check failed: Res > 0')
    v = (Res & -Res).bit_length() - 1
    predicted = F(h * (k - 1)) + k * min(ds)
    if not (predicted.denominator == 1 and v == predicted.numerator):
        raise ValueError('Required exact check failed: predicted.denominator == 1 and v == predicted.numerator')
    odd = Res >> v
    width = max(ds) - min(ds)
    kw = k * width
    if not kw.denominator == 1:
        raise ValueError('Required exact check failed: kw.denominator == 1')
    if not odd <= k ** k * 2 ** kw.numerator:
        raise ValueError('Required exact check failed: odd <= k ** k * 2 ** kw.numerator')
    if not odd ** 2 <= k ** k * 2 ** (2 * kw.numerator):
        raise ValueError('Required exact check failed: odd ** 2 <= k ** k * 2 ** (2 * kw.numerator)')
    N = 3 ** n
    a = m * k + h
    D = 2 ** a - N ** k
    P = rho_base([m + b for b in bits], N)
    dd = gcd(D, P)
    if not odd % dd == 0:
        raise ValueError('Required exact check failed: odd % dd == 0')
    rem = D // gcd(D, odd)
    R = N - 2 ** n
    C = 2 ** H + 1
    if not rem > C * R:
        raise ValueError('Required exact check failed: rem > C * R')
    print(json.dumps({'bits': bits, 'k': k, 'h': h, 'gcd': dd, 'odd_resultant': odd, 'valuation': v, 'width': str(width), 'remaining_D_bits': rem.bit_length(), 'source_upper_bits': (C * R).bit_length()}), flush=True)
    return dd, odd, rem.bit_length(), (C * R).bit_length()
if __name__ == '__main__':
    rows = []
    for bits in [(0, 0, 0, 1, 1, 0, 1), (0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1), (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1), tuple((x - 57 for x in floor_word(13, 57 * 13 + 3)))]:
        rows.append(check(bits))
    if rows != [(7, 35, 399, 79), (71, 355, 625, 79),
                (1595, 1595, 734, 79), (1, 1, 744, 79)]:
        raise ValueError('Resultant witness table changed')
