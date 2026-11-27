"""Finite transfer diagnostics; no asymptotic conclusion or integer realizer."""

from math import gcd, lcm

from flint import fmpq, fmpq_mat


def vp(integer, prime):
    integer = abs(int(integer))
    if not integer:
        raise ArithmeticError('valuation of zero')
    count = 0
    while integer % prime == 0:
        integer //= prime
        count += 1
    return count


def clock(j):
    u, r = divmod(j, 3)
    return 3*u*(u+1)//2+r*(u+1)+sum(k.bit_count() % 2 for k in range(1, j+1))


def check(checker, label, condition):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def pencil(checker, n, a=3, sign=1, row_step=3, column_step=1, shift=0):
    q, z = fmpq(a, 2), fmpq(4, a)
    last = (row_step+column_step)*(n-1)+shift
    aa, bb = [fmpq(-sign*a)], [fmpq(-1)]
    for j in range(1, last+1):
        step = q**(clock(j)-clock(j-1))
        aa.append(step*aa[-1])
        bb.append(step*bb[-1]-z**j)
    indices = [[row_step*i+column_step*j+shift for j in range(n)] for i in range(n)]
    A = fmpq_mat([[aa[k] for k in row] for row in indices])
    B = fmpq_mat([[bb[k] for k in row] for row in indices])
    leading = A.det()
    check(checker, 'transfer pencil nonzero leading coefficient', leading != 0)
    polynomial = (-A.solve(B)).charpoly()*leading
    for bank in (0, 1, 2):
        check(checker, 'transfer exact same-bank determinant',
              polynomial(bank) == (A*bank+B).det())
    denominator = lcm(*(int(c.denominator) for c in polynomial))
    integers = [int(c*denominator) for c in polynomial]
    content = gcd(*integers)
    primitive = [c//content for c in integers]
    check(checker, 'transfer full primitive division', gcd(*primitive) == 1)
    H = sum(map(abs, primitive)).bit_length()
    precision = 2*H+512
    modulus, rho, j = 1 << precision, 0, 0
    while 2*j+clock(j) < precision:
        rho -= sign*(1 << (2*j+clock(j)))*pow(a, -(j+clock(j)+1), modulus)
        j += 1
    value = 0
    for c in reversed(primitive):
        value = (value*rho+c) % modulus
    check(checker, 'transfer seed precision resolved', value != 0)
    V = vp(value, 2)
    check(checker, 'transfer bank one evaluated separately', sum(primitive) != 0)
    S = (row_step+column_step)*n*(n-1)//2+n*shift
    content_at_a = vp(content, a)+S-vp(denominator, a)
    return primitive, (H, V, content_at_a)


def check_nonperiodic(checker):
    # The row-moment identity already fails at (i,j,k)=(1,0,2).
    check(checker, 'nonperiodic moment-identity counterexample',
          clock(5)-clock(3) == 5 and 2+clock(2)-clock(0) == 6)
    fixtures = {3: (62, 69, 4), 6: (403, 372, 20),
                9: (1257, 1057, 49), 12: (2849, 2274, 91)}
    for n, expected in fixtures.items():
        plus, actual = pencil(checker, n)
        check(checker, 'nonperiodic primitive fixture', actual == expected)
        if n == 6:
            minus, minus_result = pencil(checker, n, sign=-1)
            check(checker, 'nonperiodic sign retains every coefficient',
                  minus == [(-1)**k*c for k, c in enumerate(plus)])
            check(checker, 'nonperiodic sign retains norm and valuation', minus_result == actual)
            _, five = pencil(checker, n, a=5)
            check(checker, 'nonperiodic multiplier-five fixture', five == (586, 372, 20))
    ls = [min(i//3, (2*i+11)//12) for i in range(9)]
    Q = max(0, sum(l*(2*i+11)-6*l*l-3 for i, l in enumerate(ls)))
    check(checker, 'periodic q-content divisor does not transfer', Q == 85 and 49 < Q)
    for n, rows, cols, shift, expected in (
        (6, 6, 1, 0, (996, 843, 37)),
        (9, 6, 1, 0, (3326, 2568, 80)),
        (6, 6, 2, 1, (1352, 1072, 38)),
        (9, 6, 2, 1, (4430, 3298, 91)),
        (6, 12, 2, 1, (3524, 2649, 74)),
        (9, 12, 2, 1, (12206, 8630, 155)),
    ):
        _, actual = pencil(checker, n, row_step=rows, column_step=cols, shift=shift)
        check(checker, 'binary-aligned sampling fixture', actual == expected)
        check(checker, 'binary-aligned finite deficit', actual[0] > actual[1])
