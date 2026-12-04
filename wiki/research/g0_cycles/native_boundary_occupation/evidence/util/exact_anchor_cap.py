"""Coarse exact e<60000 cap for the published Bugeaud-Laurent specialization.
This replaces decimal boundary decisions by rational inequalities.  The proof
that the compared ratios decrease/increase after e=60000 is analytic, not a
finite test: if m(e)=log(Ae+B)+c>2 then (m(e)^2/e)'<0; the constant
branches in the maximum have the same property. The lower f(e)/e increases.
"""

from fractions import Fraction as F


def log_interval(n, terms=12):
    t = F(n - 1, n + 1)
    lo = 2 * sum((t ** (2 * j + 1) / F(2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return (lo, lo + tail)


l2, u2 = log_interval(2)
l3, u3 = log_interval(3)
if not F(69, 100) < l2 < u2 < F(7, 10):
    raise ArithmeticError('Failed exact obligation: F(69, 100) < l2 < u2 < F(7, 10)')
if not F(109, 100) < l3 < u3 < F(11, 10):
    raise ArithmeticError('Failed exact obligation: F(109, 100) < l3 < u3 < F(11, 10)')
if not (7 * F(69, 100) > 4 and 7 * F(7, 10) + F(9, 128) < 5):
    raise ArithmeticError(
        'Failed exact obligation: 7 * F(69, 100) > 4 and 7 * F(7, 10) + F(9, 128) < 5'
    )
if not sum((F(1, 1), F(1, 1), F(1, 2), F(1, 6), F(1, 24))) > F(8, 3):
    raise ArithmeticError(
        'Failed exact obligation: sum((F(1, 1), F(1, 1), F(1, 2), F(1, 6), F(1, 24))) > F(8, 3)'
    )
if not F(8, 3) ** 10 > 15001:
    raise ArithmeticError('Failed exact obligation: F(8, 3) ** 10 > 15001')
if not F(8, 3) ** 12 > 60000:
    raise ArithmeticError('Failed exact obligation: F(8, 3) ** 12 > 60000')
if not 72 * F(5) / F(109, 100) ** 3 < 278:
    raise ArithmeticError('Failed exact obligation: 72 * F(5) / F(109, 100) ** 3 < 278')
v_upper = 278 * 11**2
if not F(135, 2**11 - 135) < F(1, 10):
    raise ArithmeticError('Failed exact obligation: F(135, 2 ** 11 - 135) < F(1, 10)')
f_lower = (60000 * F(69, 100) - 5 - F(1, 10)) / F(11, 10)
if not f_lower > v_upper:
    raise ArithmeticError('Failed exact obligation: f_lower > v_upper')
if not f_lower > 13:
    raise ArithmeticError('Failed exact obligation: f_lower > 13')
if not 135 * 137 < 2**15:
    raise ArithmeticError('Failed exact obligation: 135 * 137 < 2 ** 15')
print(
    'e < 60000; x < 2^60014; f_lower at 60000 >',
    int(f_lower),
    '; independent v3 upper <',
    v_upper,
    '; dependent upper < 13',
)
