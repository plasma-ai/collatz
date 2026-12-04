"""Finite terminal reduction and exact constants for the all-length proof."""
from fractions import Fraction as F
from itertools import product
import random
from support import info, T, require

RECIPES = [(F(1, 4), F(-15, 4), '110', '111001'), (F(3, 8), F(-41, 8), '101', '110011'), (F(11, 16), F(-57, 16), '101', '011110'), (F(9, 16), F(-115, 16), '011', '100111')]

def minus_orbit(z):
    path = []
    seen = {}
    while z not in seen:
        require(z > 0, 'z > 0')
        seen[z] = len(path)
        path.append(z)
        z = T(z, -1, 3)
        require(len(path) < 10000, 'len(path) < 10000')
    return (path, seen[z])

def run():
    require(5 ** 40 < 2 ** 55 * 3 ** 24 and 3 ** 24 < 2 ** 39 and (3 ** 40 < 2 ** 79), '5 ** 40 < 2 ** 55 * 3 ** 24 and 3 ** 24 < 2 ** 39 and (3 ** 40 < 2 ** 79)')
    require(2 * 59 ** 40 > 60 ** 40, '2 * 59 ** 40 > 60 ** 40')
    require(89 < 3 ** 5 and 1 + 3 ** 6 < 3 ** 7, '89 < 3 ** 5 and 1 + 3 ** 6 < 3 ** 7')
    require(9 ** 2503 > 8 ** 2503 * 8 * 3 ** 256, '9 ** 2503 > 8 ** 2503 * 8 * 3 ** 256')
    rows = []
    targets = set()
    for p, q, _, _ in RECIPES:
        beta = -7 * p + q
        e = beta.denominator.bit_length() - 1
        require(beta.denominator == 2 ** e and e <= 3 and (abs(beta) < 12), 'beta.denominator == 2 ** e and e <= 3 and (abs(beta) < 12)')
        local = []
        for bs in product('01', repeat=e):
            w = ''.join(bs)
            _, P, C = info(w)
            a = (2 ** e * beta - C) / 3 ** P
            if a.denominator == 1:
                require(a < 0, 'a < 0')
                z = -int(a)
                targets.add(z)
                path, cycle_start = minus_orbit(z)
                require(cycle_start > 0, 'cycle_start > 0')
                local.append(dict(tail=w, terminal=z, path=path, cycle_start=cycle_start))
        rows.append(dict(slope=str(p), offset=str(q), beta=str(beta), e=e, integral_terminals=local))
    require(max(targets) == 89, 'max(targets) == 89')
    random.seed(5503)
    rational_checks = 0
    for row in rows:
        beta = F(row['beta'])
        e = row['e']
        terminals = {r['terminal'] for r in row['integral_terminals']}
        for _ in range(400):
            M = random.randrange(e, 25)
            w = ''.join((random.choice('01') for _ in range(M)))
            _, P, C = info(w)
            a = (2 ** M * beta - C) / 3 ** P
            require(a.denominator % 2, 'a.denominator % 2')
            wrong = None
            z = a
            integer_before_cut = False
            for j, b in enumerate(map(int, w)):
                require(z < 0, 'z < 0')
                if j <= M - e and z.denominator == 1:
                    integer_before_cut = True
                if j == M - e and integer_before_cut:
                    require(-z in terminals, '-z in terminals')
                if z.denominator % 2 and z.numerator % 2 != b and (wrong is None):
                    wrong = j
                z = (3 * z + 1) / 2 if b else z / 2
            require(z == beta and wrong == M - e, 'z == beta and wrong == M - e')
            rational_checks += 1
    report = dict(shadows=rows, targets=sorted(targets), r_max=6, rational_parity_checks=rational_checks, bound='H < 3^256 and H*abs(alpha) < 3^256', nonrepeat_reciprocal_bound='K < 480', excluded_prefix='(110)^3 (101)^s, s >= 2500', head_scope='all M >= 0, all P <= 2*s+6, entire endpoint guard', clock_certificate='9^2503 > 8^2503 * 8 * 3^256')
    return report
