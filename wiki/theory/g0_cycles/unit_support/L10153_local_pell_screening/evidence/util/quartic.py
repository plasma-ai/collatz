"""Exact first tests for the norm and quartic junction repairs.

This checks algebra, rational operations and their integrality.  It does not
assert a complete integral-point search on any elliptic curve.
"""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

import sympy as sp


OUT = Path(__file__).resolve().parent.parent / 'output'


def check(cond, message):
    if not cond:
        raise ArithmeticError(message)


def rat(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else str(x)


def square_root(x):
    x = F(x)
    check(x >= 0, 'nonnegative rational square')
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    check(a * a == x.numerator and b * b == x.denominator, 'rational square')
    return F(a, b)


def factors(x):
    return {str(p): int(e) for p, e in sp.factorint(int(x)).items()}


def on_curve(P, A, B):
    if P is None:
        return True
    H = (A + 1) * (B - 1)
    x, y = P
    return y * y == x * (x + B * H) * (x - A * H)


def add(P, Q, A, B):
    check(on_curve(P, A, B) and on_curve(Q, A, B), 'addition inputs')
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    z, w = Q
    H = (A + 1) * (B - 1)
    a2, a4 = (B - A) * H, -A * B * H * H
    if x == z and y == -w:
        return None
    slope = (3 * x * x + 2 * a2 * x + a4) / (2 * y) if P == Q else (w - y) / (z - x)
    xx = slope * slope - a2 - x - z
    yy = slope * (x - xx) - y
    result = (xx, yy)
    check(on_curve(result, A, B), 'addition output')
    return result


def pell_point(A, B, t, R, S):
    A, B, t, R, S = map(F, (A, B, t, R, S))
    H = (A + 1) * (B - 1)
    check((A + 1) * R * R - A * t * t == 1, 'outgoing Pell')
    check(B * t * t - (B - 1) * S * S == 1, 'incoming Pell')
    P = (A * B * H * t * t, A * B * H * H * t * R * S)
    check(on_curve(P, A, B), 'quartic map')
    return P


def recover(P, A, B):
    check(P is not None and on_curve(P, A, B), 'recover curve point')
    H = (A + 1) * (B - 1)
    x, _ = P
    t = square_root(x / (A * B * H))
    R = square_root((x + B * H) / (B * (A + 1) * H))
    S = square_root((x - A * H) / (A * (B - 1) * H))
    pell_point(A, B, t, R, S)
    return t, R, S


def triple_base(A, B):
    A, B = F(A), F(B)
    den = 3 * A * A * B * B - 4 * A * A * B + 4 * A * B * B - 6 * A * B - 1
    t = (A * A * B * B + 6 * A * B - 4 * A + 4 * B - 3) / den
    R = (A * A * B * B + 4 * A * B * B - 6 * A * B + 4 * A + 1) / den
    S = (A * A * B * B - 4 * A * A * B - 6 * A * B - 4 * B + 1) / den
    pell_point(A, B, t, R, S)
    P = pell_point(A, B, 1, 1, 1)
    P3 = add(P, add(P, P, A, B), A, B)
    check(P3[0] == A * B * (A + 1) * (B - 1) * t * t, 'tripling x formula')
    return abs(t), abs(R), abs(S)


def poly_checks():
    A, B, t, R, S = sp.symbols('A B t R S')
    H = (A + 1) * (B - 1)
    den = 3 * A**2 * B**2 - 4 * A**2 * B + 4 * A * B**2 - 6 * A * B - 1
    tn = A**2 * B**2 + 6 * A * B - 4 * A + 4 * B - 3
    rn = A**2 * B**2 + 4 * A * B**2 - 6 * A * B + 4 * A + 1
    sn = A**2 * B**2 - 4 * A**2 * B - 6 * A * B - 4 * B + 1
    check(
        sp.expand((A + 1) * rn**2 - A * tn**2 - den**2) == 0,
        'first polynomial identity',
    )
    check(
        sp.expand(B * tn**2 - (B - 1) * sn**2 - den**2) == 0,
        'second polynomial identity',
    )
    x, y = A * B * H, A * B * H**2
    slope = (3 * A * B + 2 * B - 2 * A - 1) / 2
    x2 = (A * B + 1) ** 2 / 4
    y2 = (A * B + 1) * (A * B - 2 * A - 1) * (A * B + 2 * B - 1) / 8
    check(sp.expand(slope**2 - (B - A) * H - 2 * x - x2) == 0, 'doubling x')
    check(sp.expand(slope * (x - x2) - y - y2) == 0, 'doubling y')
    slope3 = (y2 - y) / (x2 - x)
    check(
        sp.cancel(slope3**2 - (B - A) * H - x2 - x - A * B * H * tn**2 / den**2) == 0,
        'tripling identity',
    )
    # The mixed-index quartic does not require the matched values of C,D.
    C, D = sp.symbols('C D')
    p1, p2 = C * R**2 - A * t**2 - 1, B * t**2 - D * S**2 - 1
    check(
        sp.expand(B * p1 + A * p2 - (B * C * R**2 - A * D * S**2 - A - B)) == 0,
        'norm elimination',
    )
    check(
        sp.expand((A * t**2 + 1) * (B * t**2 - 1) - (A * B * t**4 + (B - A) * t**2 - 1))
        == 0,
        'quartic elimination',
    )
    u, m, c = sp.symbols('u m c')
    Nu = m**2 * c**2 * u**4 + 6 * m * c * u**2 + 4 * (c - m) * u - 3
    Fu = 3 * m**2 * c**2 * u**4 + 4 * m * c * (c - m) * u**3 - 6 * m * c * u**2 - 1
    resultant = sp.factor(sp.resultant(Nu, Fu, u))
    check(resultant == 4096 * c**5 * m**5 * (c + m) ** 6, 'Sylvester determinant')
    check(sp.expand(sp.rem(den, A + 1, A) + (B - 1) ** 2) == 0, 'denominator at A=-1')
    check(sp.expand(sp.rem(den, B - 1, B) + (A + 1) ** 2) == 0, 'denominator at B=1')
    return {
        'symbolic_identities': 11,
        'resultant': str(resultant),
        'external_integral_point_theorem_used': False,
    }


def fundamental(X):
    fs = sp.factorint(X * X - 1)
    D = int(sp.prod(p for p, e in fs.items() if e % 2))
    y = isqrt((X * X - 1) // D)
    check(D * y * y == X * X - 1, 'squarefree Pell reconstruction')
    for z in range(1, y):
        xx = isqrt(1 + D * z * z)
        check(xx * xx != 1 + D * z * z, 'least positive norm-one unit')
    return {'X': X, 'squarefree_D': D, 'Y': y}


def run():
    out = {'algebra': poly_checks()}
    out['distinct_fields_first_tests'] = []
    for g, s, r, a in [(11, 1, 1, 1), (17, 1, 1, 1), (7, 3, 1, 4)]:
        outgoing, incoming = (
            fundamental(6 * g**s + 1),
            fundamental(2 ** (a + 1) * g**r - 1),
        )
        check(
            outgoing['squarefree_D'] != incoming['squarefree_D'],
            'distinct fundamental fields',
        )
        out['distinct_fields_first_tests'].append(
            {'g': g, 's': s, 'r': r, 'a': a, 'outgoing': outgoing, 'incoming': incoming}
        )
    out['tripling_controls'] = []
    # q47 and its normalized rational unit row have identical A,B.
    for label, m, q, u, a in [
        ('unit3_path_at_11', 3, 1, F(11), 1),
        ('unit3_fixed_1', 3, 1, F(1), 2),
        ('negative3_cycle_at_5', 3, -1, F(5), 2),
        ('negative3_cycle_at_17', 3, -1, F(17), 4),
        ('positive5_cycle_at_13', 5, 1, F(13), 5),
        ('positive5_cycle_at_17', 5, 1, F(17), 3),
        ('unit3_rational_at_65_over_47', 3, 1, F(65, 47), 4),
        ('offset47_ordinary_at_65', 3, 47, F(65), 4),
    ]:
        A, B = m * u / q, 2**a * u / q
        t, R, S = triple_base(A, B)
        predecessor = (2**a * u - q) / m
        check(predecessor > 0, 'positive predecessor')
        n = u * t * t
        before = predecessor * S * S
        # The outgoing exponent is fixed from the original rational row.
        raw = m * u + q
        e = 0
        z = raw
        while z.numerator % 2 == 0:
            z /= 2
            e += 1
        after = z * R * R
        check(m * before + q == 2**a * n, 'transformed literal incoming equation')
        check(m * n + q == 2**e * after, 'transformed literal outgoing equation')
        out['tripling_controls'].append(
            {
                'label': label,
                'm': m,
                'q': q,
                'u': rat(u),
                'A': rat(A),
                'B': rat(B),
                't_R_S': list(map(rat, (t, R, S))),
                't_denominator_factors': factors(t.denominator),
                'new_states': list(map(rat, (before, n, after))),
                'exponents': [a, e],
                'ordinary_integer_states': all(
                    z.denominator == 1 for z in (before, n, after)
                ),
            }
        )
    A, B = F(33), F(22)
    P = pell_point(A, B, 1, 1, 1)
    step = add(P, P, A, B)
    multiple = P
    out['matched_curve_odd_multiples'] = []
    for j in range(1, 16, 2):
        t, R, S = recover(multiple, A, B)
        out['matched_curve_odd_multiples'].append(
            {
                'multiple_of_curve_point': j,
                'not_a_Pell_index': True,
                't_R_S': list(map(rat, (t, R, S))),
                'integral': all(z.denominator == 1 for z in (t, R, S)),
                't_above_one': t > 1,
            }
        )
        multiple = add(multiple, step, A, B)
    # A genuine nontrivial *integral* common point in the general two-Pell
    # family. B is not a dyadic multiple of the source u, so this refutes
    # unrestricted integral descent only, not the commissioned junction law.
    A, B = F(1), F(11)
    P = pell_point(A, B, 1, 1, 1)
    Q = pell_point(A, B, 41, 29, 43)
    step = add(P, P, A, B)
    out['generic_integral_descent_control'] = {
        'A': 1,
        'B': 11,
        'input_t_R_S': [41, 29, 43],
        'outputs': [],
    }
    for sign in (1, -1):
        signed_step = (step[0], sign * step[1])
        t, R, S = recover(add(Q, signed_step, A, B), A, B)
        out['generic_integral_descent_control']['outputs'].append(
            {
                'sign': sign,
                't_R_S': list(map(rat, (t, R, S))),
                'smaller_t': t < 41,
                'integral': all(z.denominator == 1 for z in (t, R, S)),
            }
        )
    # First fixtures for the symbolic all-odd-u, incoming-exponent-one leak.
    out['exponent_one_denominator_leak'] = []
    for u in (5, 11, 17, 23, 29, 35, 41):
        N = 36 * u**4 + 36 * u**2 - 4 * u - 3
        den = 108 * u**4 - 24 * u**3 - 36 * u**2 - 1
        check(den > 0 and den % 8 == 7, 'denominator positivity and mod8')
        t = F(N, den)
        local_product = 6 * u * (3 * u + 1) * (2 * u - 1)
        fresh = [int(p) for p in sp.factorint(t.denominator) if local_product % p]
        check(fresh, 'a denominator prime outside the literal adjacent-row support')
        out['exponent_one_denominator_leak'].append(
            {'u': u, 't': rat(t), 'new_denominator_primes': fresh}
        )
    target = OUT / 'quartic.json'
    target.write_text(json.dumps(out, indent=2) + '\n')
    print('Exact norm, quartic and tripling identities passed.')
    print('Distinct field fixtures:', out['distinct_fields_first_tests'])
    for row in out['tripling_controls']:
        print(
            row['label'],
            row['t_R_S'],
            row['t_denominator_factors'],
            row['ordinary_integer_states'],
        )
    print(
        'Odd curve multiples:',
        [
            (r['multiple_of_curve_point'], r['integral'], r['t_above_one'])
            for r in out['matched_curve_odd_multiples']
        ],
    )
    print('Generic integral descent control:', out['generic_integral_descent_control'])

    return out


if __name__ == '__main__':
    run()
