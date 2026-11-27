"""Reconstruct the exact transfer defect and centered lower-bound certificate."""

from fractions import Fraction as F

from flint import fmpz_mat

from tools import Checker, evidence_parser


def require(checker, label, condition):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def defect_values(defect):
    h, n = 3, 6
    values = []
    for bank in range(n + 1):
        w = [bank - 1]
        for j in range(1, (h + 1) * (n - 1) + 1):
            exponent = 1 + (j + h - 1) // h + (j == defect)
            w.append((-1) ** exponent * w[-1] - 2**j)
        values.append(
            int(fmpz_mat([[w[i + h * j] for j in range(n)] for i in range(n)]).det())
        )
    return values


def atan_bounds(q, terms):
    partial = sum(
        ((-1) ** j * F(1, (2 * j + 1) * q ** (2 * j + 1)) for j in range(terms)), F(0)
    )
    next_term = F((-1) ** terms, (2 * terms + 1) * q ** (2 * terms + 1))
    return min(partial, partial + next_term), max(partial, partial + next_term)


def centered_bound(checker):
    a, b = atan_bounds(5, 12)
    c, d = atan_bounds(239, 4)
    pi_lower = 16 * a - 4 * d
    require(checker, 'positive rational Machin bound', pi_lower > F(314159, 100000))
    lower, upper = F(158496, 100000), F(158497, 100000)
    require(checker, 'lower log2(3) bound', 3**100000 > 2**158496)
    require(checker, 'upper log2(3) bound', 3**100000 < 2**158497)
    terms = 200
    content_upper = (
        sum((F(1, (2 * k - k // 5) ** 2) for k in range(1, terms + 1)), F(0))
        + F(25, 81 * terms)
    ) / (pi_lower * pi_lower)
    sigma = F(-2, 3)
    u = 1 + sigma
    r = F(6, 24) + sigma / 8
    e = F(25, 24) + F(5, 8) * sigma + sigma * sigma / 8
    beta = (u * u + 3 * u + 3 - u**3 / 6) / 40
    require(checker, 'coefficient has the required sign', e - beta - content_upper > 0)
    value_upper = r + e - lower * (e - beta - content_upper)
    derivatives = [
        F(1, 8) - (ell - 1) * (F(5, 8) + sigma / 4) + ell * (2 * u + 3 - u * u / 2) / 40
        for ell in (lower, upper)
    ]
    derivative_bound = max(abs(value) for value in derivatives)
    concavity = (8 * lower - 10) / 40
    require(checker, 'uniform strict concavity', concavity > 0)
    sup_upper = value_upper + derivative_bound**2 / (2 * concavity)
    require(
        checker,
        'specific sufficient lower estimate is negative',
        sup_upper < F(-9, 10000),
    )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    require(
        checker, 'regular polynomial vanishes at q=-1', not any(defect_values(None))
    )
    require(
        checker, 'literal internal defect witness', defect_values(5)[0] == 2609293295616
    )
    for defect in (7, 11):
        require(
            checker,
            'additional defect loses the same divisor',
            any(defect_values(defect)),
        )
    require(checker, 'not every defect has this witness', not any(defect_values(9)))
    centered_bound(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
