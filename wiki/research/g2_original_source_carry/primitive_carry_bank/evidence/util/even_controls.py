"""Exact first tests for the paired-even envelope and its best repairs."""
from .core import require
from fractions import Fraction as F
from .even_alignment import evaluate, floor_certificate
from .affine import dep, verify_transition
from .tiles import I

def main():
    require(5 ** 40 < 2 ** 55 * 3 ** 24 and 3 ** 24 < 2 ** 39 and (3 ** 40 < 2 ** 79), '5 ** 40 < 2 ** 55 * 3 ** 24 and 3 ** 24 < 2 ** 39 and (3 ** 40 < 2 ** 79)')
    beta = F(39, 40)
    alpha = F(79, 80)
    require(alpha - beta == F(1, 80), 'alpha - beta == F(1, 80)')
    for j in (1, 2, 10, 40):
        P = F(3 ** 82, 2 ** 83) ** j
        Q = F(3 ** 81, 2 ** 82) ** j
        require(Q / P == F(2, 3) ** j, 'Q / P == F(2, 3) ** j')
        require(Q ** 80 / P ** 79 == F(9, 8) ** j, 'Q ** 80 / P ** 79 == F(9, 8) ** j')
        e = -j
        delta = -1
        require(3 * delta - 2 * e == 2 * j - 3, '3 * delta - 2 * e == 2 * j - 3')
    print('FORMAL_R82_R81: e_j=-j; E_0=infinity; both depth bounds constant; Q^80/P^79=(9/8)^j.')
    print('The formal periodic origins are negative rationals, not ordinary positive suppliers.')
    for p in (5, 17, 31, 63):
        evaluate('Mersenne_half_' + str(p), 2 ** p, F(1, 2), F(0))
    G = (F(17, 36), -F(19, 9))
    for r in (4, 6, 9, 10, 12, 20, 28):
        A = F(51, 512) * F(9, 8) ** r
        B = 4 * A - F(257, 512)
        u = I * r + '0' + I * 2 + '1110'
        verify_transition(A, B, *G, u, '1111')
    require(floor_certificate(I * 12 + '0' + I * 2 + '1110' + I) is None, "floor_certificate(I * 12 + '0' + I * 2 + '1110' + I) is None")
    require(F(51, 512) * F(9, 8) ** 12 < F(1, 2), 'F(51, 512) * F(9, 8) ** 12 < F(1, 2)')
    r = 12
    A = F(51, 512) * F(9, 8) ** r
    B = 4 * A - F(257, 512)
    u = I * r + '0' + I * 2 + '1110'

    def native_word(w, z, p, sign):
        for bit in w:
            z = (p * z + sign + 2 - p) / 2 if bit == '1' else (z + 1) / 2
        return z
    for p, sign, origins in ((3, 1, ()), (3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        residuals = []
        for z in (F(0), F(1)):
            residuals.append(G[0] * native_word(u, z, p, sign) + G[1] - native_word('1111', A * z + B, p, sign))
        require((residuals == [0, 0]) == (p == 3 and sign == 1), '(residuals == [0, 0]) == (p == 3 and sign == 1)')
        for origin in origins:
            x = origin
            seen = set()
            while x not in seen:
                seen.add(x)
                x = (p * x + sign) // 2 if x % 2 else x // 2
                require(len(seen) < 100, 'len(seen) < 100')
            require(x == origin, 'x == origin')
        print('R12_NATIVE_CONTROL', p, sign, list(map(str, residuals)), origins)
    u = ('11110111000', '11110110100')
    v = ('11101110001', '11011101010')
    rot = tuple((w[1:] + '1' for w in v))
    P = 3 ** 7
    Q = 2 ** 11

    def transform(u, v):
        a = F(dep(v[1]) - dep(v[0]), dep(u[1]) - dep(u[0]))
        b = F(dep(v[0]) - a * dep(u[0]), Q - P)
        for a_u, a_v in zip(u, v):
            verify_transition(a, b, a, b, a_u, a_v)
        return (a, b)
    a, b = transform(u, v)
    c, d = transform(v, rot)
    e, f = transform(rot, u)
    require((a, b) == (F(1, 32), F(-47, 2)) and (c, d) == (F(3, 2), F(0)), '(a, b) == (F(1, 32), F(-47, 2)) and (c, d) == (F(3, 2), F(0))')
    require((e * c * a, e * (c * b + d) + f) == (F(1), F(0)), '(e * c * a, e * (c * b + d) + f) == (F(1), F(0))')
    print('SAME_COUNT_LANGUAGE_LOOP:', str(a), str(c), str(e), 'composition is the identity; changing-count states remain outside.')
    print('ALL EXACT ENVELOPE, FLOOR, AND LOOP FIRST TESTS PASS.')
