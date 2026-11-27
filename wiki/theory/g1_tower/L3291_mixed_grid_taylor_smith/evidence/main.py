"""Rebuild mixed grids and check exact Taylor, rank and Monge formulas.

All arithmetic is integral or rational, using python-flint. The owning
proof, not this finite domain, warrants the all-order assertions.
"""

from functools import lru_cache
from math import comb, gcd, lcm

from flint import fmpq, fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser


def require(checker, label, condition):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def phi(j, h):
    b, s = divmod(j, h)
    return h*b*(b+1)//2+s*(b+1)


def p(j, h, d=1):
    return d*j+phi(j, h)


def clearing(n, a, h, d=1):
    return sum(p(a+(h+1)*i, h, d) for i in range(n))


def lower(m, a, h, d=1):
    return (m*(a+1)+(h+2)*m*(m-1)//2+m*(m*m-1)//6
            +m*p(a+m, h, d)-sum(p(a+i, h, d) for i in range(m)))


def jet(n, a, k, h, d=1):
    return lower(n-k, a, h, d)-sum(
        p(a+(h+1)*i, h, d) for i in range(n-k, n))


def vp(value, prime=2):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('valuation of zero needs a precision bound')
    if prime == 2:
        return (value & -value).bit_length()-1
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return order


def evaluate(cs, x, modulus):
    result = 0
    for c in reversed(cs):
        result = (result*x+int(c)) % modulus
    return result


def odd_divide(value, divisor, precision):
    modulus = 1 << precision
    value %= modulus
    adjustment = (-value*pow(pow(2, precision, divisor), -1, divisor)) % divisor
    numerator = value+adjustment*modulus
    if numerator % divisor:
        raise ArithmeticError('odd modular division is not integral')
    return numerator//divisor


@lru_cache(maxsize=64)
def residue(c, d, eta, h, precision):
    """Backward Horner at decreasing precision; omitted terms are zero."""
    orders, exponents = [0], []
    j = 1
    while True:
        exponent = d+(j+h-1)//h
        order = orders[-1]+1+exponent
        if order >= precision:
            break
        orders.append(order)
        exponents.append(exponent)
        j += 1
    tail = 1
    for j in reversed(range(len(exponents))):
        exponent = exponents[j]
        remaining = precision-orders[j]
        tail = (1+odd_divide(tail << (1+exponent), c**exponent, remaining)) % (
            1 << remaining)
    return (-eta*odd_divide(tail, c**d, precision)) % (1 << precision)


def direct_residue(c, d, eta, h, precision):
    modulus, total, j = 1 << precision, 0, 0
    while j+p(j, h, d) < precision:
        total += (1 << (j+p(j, h, d)))*pow(c, -p(j, h, d)-d, modulus)
        j += 1
    return -eta*total % modulus


def primitive_rows(checker, h, n, d=1, eta=1, c=3, start=0):
    """Fresh exact recurrence and characteristic-polynomial determinant."""
    top = start+n+(h+1)*(n-1)
    aa, bb = {0: fmpq(-c**d)}, {0: fmpq(-eta)}
    for s in range(1, top+1):
        ratio = fmpq(c, 2)**(d+(s+h-1)//h)
        aa[s] = ratio*aa[s-1]
        bb[s] = ratio*bb[s-1]-eta*2**s
    for s in range(0, min(0, start), -1):
        ratio = fmpq(c, 2)**(d+(s+h-1)//h)
        aa[s-1] = aa[s]/ratio
        bb[s-1] = (bb[s]+eta*fmpq(2)**s)/ratio
    rows, contents, denominators = [], [], []
    for a in range(start, start+n+1):
        am = fmpq_mat([[aa[a+i+h*j] for j in range(n)] for i in range(n)])
        bm = fmpq_mat([[bb[a+i+h*j] for j in range(n)] for i in range(n)])
        determinant = am.det()
        require(checker, 'nonsingular homogeneous pencil', determinant != 0)
        polynomial = (-am.solve(bm)).charpoly()*determinant
        denominator = lcm(*(int(v.denominator) for v in polynomial))
        cs = [int(v*denominator) for v in polynomial]
        content = gcd(*cs)
        require(checker, 'nonzero polynomial content', content > 0)
        if start >= 0:
            require(checker, 'exact dyadic clearing exponent',
                    denominator == 2**clearing(n, a, h, d))
            require(checker, 'full content is odd', content % 2 == 1)
        rows.append([v//content for v in cs])
        contents.append(content)
        denominators.append(denominator)
    return rows, contents, denominators


def check_case(checker, h, n, d, eta, c, start):
    require(checker, 'rank kink hypothesis', (n+start) % h == 0)
    rows, _, _ = primitive_rows(checker, h, n, d, eta, c, start)
    precision = max(clearing(n, a, h, d)+lower(n, a, h, d)
                    for a in range(start, start+n+1))+128
    modulus, rho = 1 << precision, residue(c, d, eta, h, precision)
    for offset, cs in enumerate(rows):
        a = start+offset
        for k in range(n+1):
            coeffs = [comb(j, k)*cs[j] for j in range(k, n+1)]
            value = evaluate(coeffs, rho, modulus)
            actual = vp(value) if value else precision
            expected = clearing(n, a, h, d)+jet(n, a, k, h, d)
            require(checker, 'resolved Taylor precision', expected < precision)
            require(checker, 'Taylor lower bound', actual >= expected)
            if (a+n-k) % h == 0 or k == n:
                require(checker, 'Taylor equality at the kink', actual == expected)
    determinant = int(fmpz_mat(rows).det())
    require(checker, 'full coefficient rank', determinant != 0)
    expected = sum(clearing(n, start+a, h, d)+jet(n, start+a, a, h, d)
                   for a in range(n+1))
    require(checker, 'exact coefficient determinant order', vp(determinant) == expected)
    for a in range(start, start+n):
        for k in range(n):
            m = n-k
            difference = (jet(n, a+1, k+1, h, d)-jet(n, a+1, k, h, d)
                          -jet(n, a, k+1, h, d)+jet(n, a, k, h, d))
            jump = (a+m+h)//h-(a+m+h-1)//h
            formula = -1-m*jump-d-(a+(h+1)*(m-1)+h)//h
            require(checker, 'exact strict Monge difference',
                    difference == formula and difference < 0)
    print(f'h={h} n={n} d={d} eta={eta} c={c} start={start}: '
          f'determinant order {expected}', flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for c in (3, 5):
        for h in (1, 3, 4, 5, 6):
            for precision in (32, 128, 512, 2048):
                require(checker, 'Horner residue equals direct finite series',
                        residue(c, 1, 1, h, precision)
                        == direct_residue(c, 1, 1, h, precision))
    cases = [(h, n, 1, 1, 3, 0) for h, n in
             ((1, 1), (1, 4), (2, 2), (2, 4), (3, 3), (3, 6),
              (4, 4), (4, 8), (5, 5), (5, 10), (6, 6), (7, 7))]
    cases += [(5, 5, 2, 1, 3, 0), (3, 6, 3, -1, 3, 0),
              (5, 10, 1, 1, 5, 0), (5, 5, 2, -1, 5, 0),
              (5, 6, 1, 1, 3, 4), (3, 4, 2, -1, 3, 2),
              (4, 5, 1, 1, 5, 3)]
    if args.quick:
        cases = [cases[i] for i in (0, 5, 9, 13, 15, 16, 18)]
        print('QUICK: seven pencil cases; all forty residue comparisons retained')
    for case in cases:
        check_case(checker, *case)
    for n in (5, 10, 15, 20, 100):
        require(checker, 'five-phase first-jet formula',
                lower(n, n, 5)-jet(n, n, 1, 5) == (29*n*n+53*n)//5-11)
    require(checker, 'false floor phase witness',
            phi(5, 5)-phi(2, 5)-phi(3, 5) == 0 and (2*3)//5 == 1)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
