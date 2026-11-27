"""Exact original-value saturation and integral native cap repair, m3 control.

The image multiplier is minimal; the constructed norm is an upper bound.
"""
from .common import need, ASSETS, OUTPUT
from fractions import Fraction as Q
import math
from flint import fmpz_mat
from .literal_words import realize
from .lattice import Source, RHO, I_value, combo, flat, integer_source, lll, normal_basis, unflat, wnorm

def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))

def nearest(v, basis, m):
    reduced = lll(basis, m)
    stars = []
    vectors = [flat(A, m) for A in reduced]
    for b in vectors:
        s = list(map(Q, b))
        for t in stars:
            a = dot(s, t) / dot(t, t)
            s = [x - a * y for x, y in zip(s, t)]
        stars.append(s)
    target = flat(v, m)
    for b, s in reversed(list(zip(vectors, stars))):
        q = dot(target, s) / dot(s, s)
        k = (2 * q.numerator + q.denominator) // (2 * q.denominator)
        target = [a - k * t for a, t in zip(target, b)]
    return unflat(target, m)

def main():
    x = realize([0, 1, 1, 0, 0, 1, 0, 1])
    c, C, _ = integer_source(x, 15)
    need(x == 230 and C == 231 and (c[:4] == [1, 0, 6, 8]), 'x == 230 and C == 231 and (c[:4] == [1, 0, 6, 8])')
    src = Source(c, C)
    m = 3
    d = m - 1
    bs = normal_basis(src, m)
    values = fmpz_mat([[I_value(A, C, m)] for A in bs])
    H, U = values.hnf(transform=True)
    need(U * values == H and abs(int(U.det())) == 1, 'U * values == H and abs(int(U.det())) == 1')
    image = abs(int(H[0, 0]))
    need(image == 192, 'image == 192')
    S = [[-c[k] for k in range(4)], [1], [0]]
    value = sum((Q(a) * RHO ** k * (-C) ** j for j, p in enumerate(S) for k, a in enumerate(p)))
    native_value = 3 ** d * value
    multiplier = (native_value / image).denominator
    need(multiplier == 9 and native_value == -Q(6400, 3), 'multiplier == 9 and native_value == -Q(6400, 3)')
    target = int(multiplier * native_value)
    lift = combo(bs, [int(U[0, j]) * target // int(H[0, 0]) for j in range(len(bs))])
    kernel = [combo(bs, [int(U[i, j]) for j in range(len(bs))]) for i in range(1, len(bs))]
    output = nearest(lift, kernel, m)
    need(not any(src.series(output, 2 * m - 2)), 'not any(src.series(output, 2 * m - 2))')
    need(I_value(output, C, m) == target, 'I_value(output, C, m) == target')
    print('source', C, 'primitive image ideal', image, 'seed native value', native_value)
    print('minimal seed multiplier', multiplier, 'output norm upper', wnorm(output))
    print('scaled ambient seed norm', multiplier * wnorm(S), 'output', output)
    need(wnorm(output) == 350, 'wnorm(output) == 350')
    for s in [17, 18]:
        h = 25
        dcoef = 2 * s
        ecoef = -3 * s
        A = [[-3 * h + dcoef, 4 * h + ecoef, -18 * h], [3 * h - 2 * dcoef, -4 * h - 2 * ecoef, 0], [dcoef, ecoef, 0]]
        need(I_value(A, C, 3) == target and wnorm(A) == 350, 'I_value(A, C, 3) == target and wnorm(A) == 350')
    for r in [10, 12, 16]:
        C = 2 ** r - 25
        c, actual_C, _ = integer_source(C - 1, 10)
        need(actual_C == C and c[:4] == [1, 0, 6, 8], 'actual_C == C and c[:4] == [1, 0, 6, 8]')
        bs = normal_basis(Source(c, C), 3)
        g = math.gcd(*(I_value(A, C, 3) for A in bs))
        native = -Q(27 * C + 163, 3)
        need(g == 192 and (native / g).denominator == 9, 'g == 192 and (native / g).denominator == 9')
        lower = Q(8, 9) * (2 ** r - 48) * (Q(2 ** r, 64) - 8) - 216
        need(lower > 350, 'lower > 350')
        fresh = [[0, 1, 0], [0, -2, 0], [0, 1, 0]]
        need(wnorm(fresh) == Q(8, 3) and I_value(fresh, C, 3) != 0, 'wnorm(fresh) == Q(8, 3) and I_value(fresh, C, 3) != 0')
        print('same-prefix family r', r, 'value-fiber lower', lower, 'unrestricted escaping upper', wnorm(fresh))
if __name__ == '__main__':
    main()
