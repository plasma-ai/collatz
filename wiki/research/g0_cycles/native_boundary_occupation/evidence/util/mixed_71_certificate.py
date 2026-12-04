"""Complete two-chart q=71 closed strict descent, including its failed unit guard."""

from fractions import Fraction as F

q = 71
T = lambda x: (3 * x + q) // 2 if x % 2 else x // 2


def cycle(x):
    X = [x]
    z = T(x)
    while z != x:
        if not z not in X:
            raise ArithmeticError('Failed exact obligation: z not in X')
        X.append(z)
        z = T(z)
    return X


def affine(X, repeats=1):
    A = F(1)
    B = F(0)
    for x in X * repeats:
        a = F(3 if x % 2 else 1, 2)
        b = F(q, 2) if x % 2 else F(0)
        A, B = (a * A, a * B + b)
    return (A, B)


X = cycle(3985)
Y = cycle(29)
if not (len(X), sum((x % 2 for x in X))) == (27, 17):
    raise ArithmeticError(
        'Failed exact obligation: (len(X), sum((x % 2 for x in X))) == (27, 17)'
    )
if not (len(Y), sum((y % 2 for y in Y))) == (10, 5):
    raise ArithmeticError(
        'Failed exact obligation: (len(Y), sum((y % 2 for y in Y))) == (10, 5)'
    )
if not max(Y) == 262 < 52174 == max(X):
    raise ArithmeticError('Failed exact obligation: max(Y) == 262 < 52174 == max(X)')
rho, sigma = (F(5, 4), F(5, 288))
f0 = -91 * q + rho * 17 * q
f1 = -q + sigma * 25 * q
if not rho * 3985 + f0 == sigma * 3985 + f1 == 29:
    raise ArithmeticError(
        'Failed exact obligation: rho * 3985 + f0 == sigma * 3985 + f1 == 29'
    )
A, B = affine(X)
C, D = affine(Y, 3)
if not (C * rho == sigma * A and C * f0 + D == sigma * B + f1):
    raise ArithmeticError(
        'Failed exact obligation: C * rho == sigma * A and C * f0 + D == sigma * B + f1'
    )
if not (2**27 - 3**17) % 5 == 0:
    raise ArithmeticError('Failed exact obligation: (2 ** 27 - 3 ** 17) % 5 == 0')
xunit = F(90 + sigma * 25 - rho * 17, rho - sigma)
yunit = -91 + rho * (xunit + 17)
if not (xunit == F(3985, 71) and yunit == F(29, 71)):
    raise ArithmeticError(
        'Failed exact obligation: xunit == F(3985, 71) and yunit == F(29, 71)'
    )
if not (xunit.denominator != 1 and yunit.denominator != 1):
    raise ArithmeticError(
        'Failed exact obligation: xunit.denominator != 1 and yunit.denominator != 1'
    )
print('q=71 descent: input (27,17), output (30,15), maximum 52174 -> 262')
print('unit guards:', xunit, yunit, '; both fail ordinary integrality')
print('source word', ''.join((str(x % 2) for x in X)))
print('output word', ''.join((str(y % 2) for y in Y)))
if not F(18488, 7) < 2642:
    raise ArithmeticError('Failed exact obligation: F(18488, 7) < 2642')
if not F(2, 137) * F(2643, 2778) > F(1, 72):
    raise ArithmeticError(
        'Failed exact obligation: F(2, 137) * F(2643, 2778) > F(1, 72)'
    )
if not F(1051, 1199) < 1:
    raise ArithmeticError('Failed exact obligation: F(1051, 1199) < 1')
print('any 1/72 palette switch at positive unit output has input <=2641')
