"""Exact finite witnesses for the residue-fairness failures of L7776."""
from .checks import need
from fractions import Fraction
import json
from .radial import odd_counts

def monomial_vector(odd, coefficient):
    out = [0] * 4
    out[odd % 4] = coefficient * 3 ** (odd // 4)
    return out

def add_to(target, increment):
    for k in range(4):
        target[k] += increment[k]

def algebraic_lower(polynomial, lower, upper):
    return sum((Fraction(c) * (lower if c >= 0 else upper) ** k for k, c in enumerate(polynomial)))

def run():
    need(odd_counts(2) == [0, 1, 1, 2], 'exact or declared numerical check: odd_counts(2) == [0, 1, 1, 2]')
    lower = Fraction(329, 250)
    upper = Fraction(1317, 1000)
    need(1 < lower < upper < 8, 'exact or declared numerical check: 1 < lower < upper < 8')
    need(lower ** 4 < 3 < upper ** 4, 'exact or declared numerical check: lower ** 4 < 3 < upper ** 4')
    depth = 9
    counts = odd_counts(depth)
    period = len(counts)
    polynomial = [1, 0, 0, 0]
    for source, odd in enumerate(counts):
        lift = (2 - source) * pow(period, -1, 3) % 3
        add_to(polynomial, monomial_vector(odd, 1 - lift))
    need(polynomial == [-2, -14, -11, 19], 'exact or declared numerical check: polynomial == [-2, -14, -11, 19]')
    limit_lower = algebraic_lower(polynomial, lower, upper)
    need(limit_lower == Fraction(473243553, 125000000), 'exact or declared numerical check: limit_lower == Fraction(473243553, 125000000)')
    need(limit_lower > 0, 'exact or declared numerical check: limit_lower > 0')
    radius_num, radius_den = (999, 1000)
    p, q, n = (radius_num, radius_den, period)
    ordinary = [0] * 4
    selected = [0] * 4
    for source, odd in enumerate(counts):
        lift = (2 - source) * pow(n, -1, 3) % 3
        exponent = source + lift * n
        add_to(ordinary, monomial_vector(odd, p ** source * q ** (n - source)))
        add_to(selected, monomial_vector(odd, p ** exponent * q ** (3 * n - exponent)))
    ordinary[0] -= q ** n - p ** n
    lift_factor = q ** (2 * n) + (p * q) ** n + p ** (2 * n)
    numerator = [x * (q * q + p * q + p * p) - p * q * y * lift_factor for x, y in zip(selected, ordinary)]
    fine_lower = Fraction(1316074012952492, 10 ** 15)
    fine_upper = Fraction(1316074012952493, 10 ** 15)
    need(fine_lower ** 4 < 3 < fine_upper ** 4, 'exact or declared numerical check: fine_lower ** 4 < 3 < fine_upper ** 4')
    need(algebraic_lower(numerator, fine_lower, fine_upper) > 0, 'exact or declared numerical check: algebraic_lower(numerator, fine_lower, fine_upper) > 0')
    need(Fraction(9, 4) > Fraction(5, 4) ** 4 / Fraction(2), 'exact or declared numerical check: Fraction(9, 4) > Fraction(5, 4) ** 4 / Fraction(2)')
    need(3 < 4, 'exact or declared numerical check: 3 < 4')
    need(Fraction(1, 2) - Fraction(2, 7) == Fraction(3, 14), 'exact or declared numerical check: Fraction(1, 2) - Fraction(2, 7) == Fraction(3, 14)')
    state = 5
    odd = 0
    for _ in range(3):
        if state & 1:
            odd += 1
            state = (3 * state - 1) // 2
        else:
            state //= 2
    need(state == 5 and odd == 2, 'exact or declared numerical check: state == 5 and odd == 2')
    need(Fraction(3 ** odd, 2 ** 3) == Fraction(9, 8), 'exact or declared numerical check: Fraction(3 ** odd, 2 ** 3) == Fraction(9, 8)')
    print(json.dumps({'two_step_unanchored_defect_positive': True, 'anchored_depth': depth, 'anchored_limit_polynomial': polynomial, 'limit_polynomial_rational_lower': str(limit_lower), 'anchored_explicit_radius': '999/1000', 'anchored_explicit_defect_positive': True, 'radial_kernel_contraction_enclosures': True, 'minus_cycle_coefficient': '9/8'}, indent=2))
