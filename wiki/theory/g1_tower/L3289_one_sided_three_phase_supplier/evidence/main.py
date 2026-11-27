"""Exact finite checks of one-sided three-phase decimation; no asymptotic inference."""

from fractions import Fraction
from math import gcd, lcm

from flint import fmpq, fmpq_mat, fmpz_poly

from tools import Checker, evidence_parser

from nonperiodic import check_nonperiodic


def require(checker, label, condition):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def phi(j):
    u, r = divmod(j, 3)
    return 3*u*(u+1)//2+r*(u+1)


def v2(value):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('finite valuation of zero')
    return (value & -value).bit_length()-1


def seed(precision, multiplier, sign):
    modulus = 1 << precision
    total, j = 0, 0
    while 2*j+phi(j) < precision:
        total -= sign*(1 << (2*j+phi(j)))*pow(
            multiplier, -(j+phi(j)+1), modulus
        )
        j += 1
    return total % modulus


def evaluate(coefficients, x, modulus):
    value = 0
    for coefficient in reversed(coefficients):
        value = (value*x+coefficient) % modulus
    return value


def q_order(polynomial):
    if not polynomial:
        return 10**9
    return next(i for i in range(polynomial.degree()+1) if polynomial[i])


def row_filters(checker):
    """Keep both bank coefficients as polynomials in the indeterminate q."""
    q = fmpz_poly([0, 1])
    a, b = [fmpz_poly(1)], [fmpz_poly(-1)]
    for j in range(1, 62):
        exponent = 1+(j+2)//3
        a.append(a[-1].left_shift(exponent))
        b.append(b[-1].left_shift(exponent)-2**j)
    for column in range(6):
        for coefficients in (a, b):
            previous = {i: coefficients[3*i+column] for i in range(19)}
            for level in range(1, 6):
                current = previous
                for r in range(3*(level-1), 3*level):
                    current = {
                        i: current[i]-8*current[i-1].left_shift(r)
                        for i in range(min(current)+1, max(current)+1)
                    }
                for i, value in current.items():
                    lower = level*(3*i+column+3)-6*level*level-3
                    require(checker, 'coefficientwise q-order bound', q_order(value) >= lower)
                    if i-4 in previous:
                        inside = (
                            previous[i-1].left_shift(6)
                            -8*(q**3+q**4+q**5)*previous[i-2]
                            +64*(q+q**2+q**3)*previous[i-3]
                            -512*previous[i-4]
                        )
                        require(
                            checker, 'exact shifted three-filter recurrence',
                            value.left_shift(6) == inside.left_shift(3*i+column+3),
                        )
                previous = current


def pencil(checker, n, multiplier=3, sign=1):
    q, z = fmpq(multiplier, 2), fmpq(4, multiplier)
    aa, bb = [fmpq(-sign*multiplier)], [fmpq(-1)]
    for j in range(1, 4*n-3):
        step = q**((j+2)//3)
        aa.append(step*aa[-1])
        bb.append(step*bb[-1]-z**j)
    # Build the canonical w family independently, including its sign convention.
    wa, wb = [fmpq(-multiplier)], [fmpq(-sign)]
    for j in range(1, len(aa)):
        ratio = q**(1+(j+2)//3)
        wa.append(ratio*wa[-1])
        wb.append(ratio*wb[-1]-sign*2**j)
    require(checker, 'canonical mixed-grid identity coefficientwise',
            all(wa[j] == sign*q**j*aa[j] and wb[j] == sign*q**j*bb[j]
                for j in range(len(aa))))
    A = fmpq_mat([[aa[3*i+j] for j in range(n)] for i in range(n)])
    B = fmpq_mat([[bb[3*i+j] for j in range(n)] for i in range(n)])
    leading = A.det()
    require(checker, 'nonzero Vandermonde leading coefficient', leading != 0)
    polynomial = (-A.solve(B)).charpoly()*leading
    for bank in (0, 1, 2):
        require(
            checker, 'exact same-bank pencil evaluation',
            polynomial(bank) == (A*bank+B).det(),
        )
    denominator = lcm(*(int(c.denominator) for c in polynomial))
    integers = [int(c*denominator) for c in polynomial]
    content = gcd(*integers)
    require(checker, 'nonzero full content', content > 0)
    primitive = [c//content for c in integers]
    require(checker, 'primitive integer coefficients', gcd(*primitive) == 1)
    H = sum(map(abs, primitive)).bit_length()
    R = (n**3-n)//6+5*n*n-3*n+n*phi(n)-sum(phi(j) for j in range(n))
    V = R+v2(denominator)-v2(content)
    precision = max(2*H+256, V+256)
    modulus = 1 << precision
    rho = seed(precision, multiplier, sign)
    value = evaluate(primitive, rho, modulus)
    require(checker, 'resolved nonzero seed evaluation', value != 0)
    require(checker, 'exact primitive seed valuation', v2(value) == V)
    E = sum(phi(4*i) for i in range(n))
    scalar = (1 << E)*multiplier**(2*n*(n-1))
    require(checker, 'integer polynomial normalization', scalar % denominator == 0)
    full_content = content*(scalar//denominator)
    ls = [min(i//3, (2*i+n+2)//12) for i in range(n)]
    Q = max(0, sum(l*(2*i+n+2)-6*l*l-3 for i, l in enumerate(ls)))
    require(checker, 'full-content q-power divisor', full_content % multiplier**Q == 0)
    one_value = sum(primitive)
    require(checker, 'bank one is not silently the compatible seed', one_value != 0)
    require(checker, 'bank-one precision differs', v2(one_value) < V)
    return primitive, (H, V)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    row_filters(checker)
    for n, expected in ((3, (46, 66)), (6, (314, 411)),
                        (9, (963, 1224)), (12, (2183, 2694))):
        plus, result = pencil(checker, n)
        require(checker, 'retained primitive height and valuation', result == expected)
        if n <= 6:
            minus, minus_result = pencil(checker, n, sign=-1)
            require(checker, 'all roots retained under sign transport',
                    minus == [(-1)**k*c for k, c in enumerate(plus)])
            require(checker, 'sign preserves height and valuation', minus_result == result)
            _, five_result = pencil(checker, n, multiplier=5)
            require(checker, 'multiplier-five finite deficit', five_result[0] > five_result[1])
    rate_lower = Fraction(7, 6)-Fraction(103, 144)*Fraction(8, 5)
    require(checker, 'exact positive rate certificate', 3**5 < 2**8 and rate_lower == Fraction(1, 45))
    check_nonperiodic(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
