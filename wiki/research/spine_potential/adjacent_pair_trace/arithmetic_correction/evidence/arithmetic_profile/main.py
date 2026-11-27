"""Exact finite checks of the arithmetic landing profile and its carry gap.

Integer orbits and rational logarithm intervals; embedded inputs only.
Run from the repository root. The general conditional theorem and canonical
chain repair use the written argument, not a finite reduction.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def log_bounds(z, terms=160):
    if not 0 <= z < 1:
        raise ValueError("series argument must lie in [0,1)")
    square, power, total = z*z, z, Fraction(0)
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= square
    return total, total+2*power/((2*terms+1)*(1-square))


def integer_log_bounds(x, two_bounds):
    """Reduce to [1,2], retaining 32 leading binary digits with outward bounds."""
    if x < 1:
        raise ValueError("positive integer required")
    exponent = x.bit_length()-1
    if exponent <= 32:
        low = high = Fraction(x, 2**exponent)
    else:
        leading = x >> (exponent-32)
        low, high = Fraction(leading, 2**32), Fraction(leading+1, 2**32)
    lower = log_bounds((low-1)/(low+1))[0]
    upper = log_bounds((high-1)/(high+1))[1]
    return lower+exponent*two_bounds[0], upper+exponent*two_bounds[1]


def descent(m, check):
    x, odds = m, 0
    for t in range(1, 100001):
        odds += x & 1
        x = (3*x+1)//2 if x & 1 else x//2
        if x < m:
            check.check(f"descent landing {m.bit_length()} bits {t}", 2*x >= m)
            return t, odds, x
    raise ValueError("finite-test trajectory cap exceeded")


def valuation(x, prime):
    result = 0
    while x % prime == 0:
        result += 1
        x //= prime
    return result


def potential_lifts(check):
    for length in (8, 65, 485):
        odds, power, two, intercept = 0, 1, 1, 0
        for t in range(1, length+1):
            bit = int(power < 2*two) if t < length else 0
            if bit:
                odds += 1
                power *= 3
                intercept = 3*intercept+two
            two *= 2
        residue = -intercept*pow(power, -1, two) % two
        for j in range(1, 7):
            m = residue+two*(two+j)
            y = (power*m+intercept)//two
            if y % 2 == 0 and (m+1) % 3:
                break
        else:
            raise ValueError("endpoint classes not found")
        actual_t, actual_a, actual_y = descent(m, check)
        check.check(f"unit lift actual first descent {length}",
                    (actual_t, actual_a, actual_y) == (length, odds, y))
        check.check(f"unit lift endpoint data {length}",
                    (valuation(m+1, 2), valuation(m+1, 3),
                     valuation(y+1, 2), valuation(y+1, 3)) == (2, 0, 0, 0))
        check.check(f"unit lift monotone obstruction {length}",
                    y+1 > (m+1)//4 and 2*odds-length >= 2)
    for j in (3, 5, 10, 20, 40, 80):
        x, y = 2**(j+1)-2, 2**j-1
        check.check(f"run lift even carry {j}",
                    x//2 == y and valuation(x+1, 2) == 0
                    and valuation(y+1, 2) == j and 3**j-1 > x)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    two = log_bounds(Fraction(1, 3))
    three = log_bounds(Fraction(1, 2))
    check.check("elementary logs", two[0] > Fraction(2, 3) and three[1] < Fraction(11, 10))
    for length in (8, 65, 485, 24727):
        check.check(f"canonical carry condition {length}", 2**length > 2*length)
        check.check(f"canonical length condition {length}",
                    2*length*two[0]-2*three[1] > Fraction(length, 2))
    check.check("canonical monotonicity", 2*8 > 8+1 and 2*two[0] > Fraction(1, 2))
    check.check("new counterexample carry base", 2**32 > Fraction(200, 3)*32**2)
    check.check("new counterexample length base", 8*two[0]-three[1] > 4)

    for k in (6, 8, 16, 32, 64, 128, 256, 512):
        m = 2**k-5
        t, odds, y = descent(m, check)
        ly, uy = integer_log_bounds(y, two)
        lm, um = integer_log_bounds(m, two)
        delta_low = t*two[0]-odds*three[1]
        delta_high = t*two[1]-odds*three[0]
        tax = Fraction(2*odds-t, 2)
        conditional = t <= 2*ly and 3*m*delta_low >= 2*t
        check.check(f"conditional payment expected regime K={k}", conditional == (k != 8))
        check.check(f"explicit profile pays active family K={k}",
                    conditional or 8*(lm**3-uy**3) > tax)
        if k == 8:
            check.check("active small-carry hypothesis fails", 3*m*delta_high < 2*t)
        print("active start K", k, "first descent", t, "tax", tax,
              "conditional profile" if conditional else "certified cubic base")

    t, odds, y = descent(47, check)
    l47, u47 = integer_log_bounds(47, two)
    l46, u46 = integer_log_bounds(46, two)
    check.check("47 exact landing", (t, odds, y) == (54, 34, 46))
    check.check("47 cubic base payment", 8*(l47**3-u46**3) > 7)
    check.check("47 word longer than profile clock", 54 > 2*u46)
    check.check("47 actual carry exceeds half gap",
                2*(u47-l46) < 54*two[0]-34*three[1])
    potential_lifts(check)
    print("The general landing and all-prefix estimates remain open.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
