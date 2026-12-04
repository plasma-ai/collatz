"""Pivotal checks: minimum-window coverage, honest controls and unsafe seams."""
from fractions import Fraction as F
from math import gcd
from util.terminal_linkage import data, step, cycle, full_prefix

def rational_phases(w, d=1, a=3):
    A, S, Q = data(w, a)
    z = F(d * S, Q - A)
    initial = z
    out = []
    for c in w:
        out.append(z)
        if not z.denominator % 2:
            raise ValueError('Failed obligation: z.denominator % 2')
        if not z.numerator % 2 == int(c):
            raise ValueError('Failed obligation: z.numerator % 2 == int(c)')
        z = (a * z + d) / 2 if c == '1' else z / 2
    if not z == initial:
        raise ValueError('Failed obligation: z == initial')
    return out

def minimum_window():
    tests = 0
    for X in range(3, 152, 2):
        for N in range(X, 3 * X + 1, 2):
            R = min(X - 1, (N - 1) // 2)
            L, U = (X - R, X + R)
            if not 2 * L - 1 <= U:
                raise ValueError('Failed obligation: 2 * L - 1 <= U')
            for y in range(1, min(U, N - 1) + 1, 2):
                t, e = (y, 0)
                while t < L:
                    t *= 2
                    e += 1
                b = X - t
                if not (-R <= b <= R and X - b == 2 ** e * y):
                    raise ValueError('Failed obligation: -R <= b <= R and X - b == 2 ** e * y')
                tests += 1
            if X >= 7:
                t, e = (3, 0)
                while t < L:
                    t *= 2
                    e += 1
                if not abs(X - t) <= R:
                    raise ValueError('Failed obligation: abs(X - t) <= R')
                if not full_prefix(3, 1, 1) == '11000':
                    raise ValueError("Failed obligation: full_prefix(3, 1, 1) == '11000'")
                if not max([3, 5, 1]) < N:
                    raise ValueError('Failed obligation: max([3, 5, 1]) < N')
    print('MINIMUM WINDOW', tests, 'exact inclusions')

def controls():
    for a, s, x, h in [(3, -1, 5, '1'), (3, -1, 17, '1'), (5, 1, 13, '11000'), (5, 1, 17, '11000')]:
        ph = cycle(x, s, a)
        w = ''.join((str(z % 2) for z in ph))
        A, S, Q = data(w, a)
        Ah, Sh, Qh = data(h, a)
        if not F(s * Sh, Qh - Ah) == 1:
            raise ValueError('Failed obligation: F(s * Sh, Qh - Ah) == 1')
        D = Q - A
        Dr = Q * Qh - A * Ah
        num = D * (x - 1)
        if not abs(Dr) > abs(num) > 0:
            raise ValueError('Failed obligation: abs(Dr) > abs(num) > 0')
        print('NATIVE CONTROL', a, s, x, w, abs(Dr), abs(num))
    for w, x in [('11100', F(19, 5)), ('1100', F(5, 7))]:
        A, S, Q = data(w)
        if not x == F(S, Q - A):
            raise ValueError('Failed obligation: x == F(S, Q - A)')
        num = S - (Q - A)
        if not 4 * Q - 3 * A > abs(num) > 0:
            raise ValueError('Failed obligation: 4 * Q - 3 * A > abs(num) > 0')
        print('RATIONAL CONTROL', str(x), 4 * Q - 3 * A, num)
    if not all((rational_phases('10' * (r + 1))[0] == 1 for r in range(1, 8))):
        raise ValueError("Failed obligation: all((rational_phases('10' * (r + 1))[0] == 1 for r in range(1, 8)))")
    ph = cycle(893, 235)
    w = ''.join((str(x % 2) for x in ph))
    if not (ph == [893, 1457, 2303, 3572, 1786] and w == '11100'):
        raise ValueError("Failed obligation: ph == [893, 1457, 2303, 3572, 1786] and w == '11100'")
    A, S, Q = data(w)
    num = (Q - A) * (893 - 235)
    admissible = []
    for r in range(1, 5):
        Dr = 4 ** r * Q - 3 ** r * A
        if Dr <= num:
            admissible.append(r)
        if r == 1:
            z = 235 + F(3 ** r * num, Dr)
            if not z == 445:
                raise ValueError('Failed obligation: z == 445')
    if not admissible == [1, 2, 3]:
        raise ValueError('Failed obligation: admissible == [1, 2, 3]')
    if not [r for r in admissible if num % (4 ** r * Q - 3 ** r * A) == 0] == [1]:
        raise ValueError('Failed obligation: [r for r in admissible if num % (4 ** r * Q - 3 ** r * A) == 0] == [1]')
    out = rational_phases(w + '10', 235)
    if not out == [445, 785, 1295, 2060, 1030, 515, 890]:
        raise ValueError('Failed obligation: out == [445, 785, 1295, 2060, 1030, 515, 890]')
    if not max(out) == 2060 < max(ph) == 3572:
        raise ValueError('Failed obligation: max(out) == 2060 < max(ph) == 3572')
    print('OFFSET235', admissible, [int(z) for z in out])

def unsafe_cut():
    w = '101011100'
    v = w[:7] + '10' + w[7:]
    ph = rational_phases(w)
    vp = rational_phases(v)
    if not max(ph) == F(1972, 269):
        raise ValueError('Failed obligation: max(ph) == F(1972, 269)')
    if not max(vp) == F(12856, 1319) > max(ph):
        raise ValueError('Failed obligation: max(vp) == F(12856, 1319) > max(ph)')
    keep = vp[:7] + vp[9:]
    if not all((a < b for a, b in zip(keep, ph))):
        raise ValueError('Failed obligation: all((a < b for a, b in zip(keep, ph)))')
    print('UNSAFE H', w, v, str(max(ph)), str(max(vp)))

def suffix_factor():
    d, c, s = (1, 5, '1000')
    As, Ss, Qs = data(s)
    if not As * c + d * Ss == Qs:
        raise ValueError('Failed obligation: As * c + d * Ss == Qs')
    for y, u in [(3, '1'), (13, '100')]:
        Au, Su, Qu = data(u)
        A, S, Q = data(u + s)
        for z in [F(y), F(y + 1), F(19, 5)]:
            if not A * z + d * S - Q == As * (Au * z + d * Su - Qu * c):
                raise ValueError('Failed obligation: A * z + d * S - Q == As * (Au * z + d * Su - Qu * c)')
    print('COMMON SUFFIX exact residual factor checked')

def unit_prefix():
    if not full_prefix(3, 4, 1) == '110':
        raise ValueError("Failed obligation: full_prefix(3, 4, 1) == '110'")
    if not data('110') == (9, 5, 8):
        raise ValueError("Failed obligation: data('110') == (9, 5, 8)")
    for R, expected in [('0', F(5, 7)), ('10', F(23, 5)), ('11100', F(287, 13))]:
        a, s, q = data(R)
        Delta = 8 * q - 9 * a
        E = s + 4 * a - 3 * q
        ph = rational_phases('110' + R)
        if not ph[0] == 3 + F(8 * E, Delta) == expected:
            raise ValueError('Failed obligation: ph[0] == 3 + F(8 * E, Delta) == expected')
        if not 3 * Delta + 8 * E == 5 * a + 8 * s:
            raise ValueError('Failed obligation: 3 * Delta + 8 * E == 5 * a + 8 * s')
        print('UNIT PREFIX FILTER', R, Delta, E, str(ph[0]))
def main():
    minimum_window()
    controls()
    unsafe_cut()
    suffix_factor()
    unit_prefix()
    print('ALL CHECKS PASSED')

if __name__ == '__main__':
    main()
