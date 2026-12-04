"""Exact adjacent-character control; no target-count theorem is assumed."""
from math import gcd
from fractions import Fraction
from .exact import require

def jacobi(a, n):
    require(n > 0 and n % 2, 'n > 0 and n % 2')
    sign = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = (n, a)
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0

def product(values):
    ans = 1
    for x in values:
        ans *= x
    return ans

def weight(vals, word, d):
    n = len(vals)
    require(all((gcd(x, d) == 1 for x in vals)), 'all((gcd(x, d) == 1 for x in vals))')
    require(all((gcd(vals[i], vals[(i + 1) % n]) == 1 for i in range(n))), 'all((gcd(vals[i], vals[(i + 1) % n]) == 1 for i in range(n)))')
    left = product((jacobi(2, x) ** b for x, b in zip(vals, word)))
    forcing = product((jacobi(d, x) for x in vals))
    pairs = product((jacobi(vals[(i + 1) % n], x) for i, x in enumerate(vals)))
    parity = sum(((x - 1) // 2 * ((vals[(i + 1) % n] - 1) // 2) for i, x in enumerate(vals)))
    right = (-1) ** parity * product((jacobi(-3, x) for x in vals))
    require(pairs == left * forcing, 'pairs == left * forcing')
    require(left == right, 'left == right')
    require(product((jacobi(-3, x) for x in vals)) == jacobi(d, 3) ** n * (-1) ** sum(word), 'product((jacobi(-3, x) for x in vals)) == jacobi(d, 3) ** n * (-1) ** sum(word)')
    t, a = (n // 2, sum(word) // 2)
    U = []
    for i in range(n):
        h = sum((word + word)[i:i + t]) - a
        if h < 0:
            continue
        U.append(Fraction(abs(vals[i] - (1 << h) * vals[(i + t) % n]), d))
    return dict(xmin=vals[0], forcing_symbol=forcing, reciprocal_twist=left * (-1) ** parity, min_unit_value=str(Fraction(min(vals), d)), min_abs_normalized_U=str(min(U)), all_U_size_at_least_one=all((u >= 1 for u in U)), antipodal_nontrivial_gcd=sum((gcd(vals[i], vals[i + t]) > 1 for i in range(t))))
