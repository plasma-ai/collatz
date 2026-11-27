"""Natural coefficients, two-shift identities and price-domain counterexamples."""

from fractions import Fraction
import random

from flint import arb, ctx, fmpq, fmpq_mat, fmpz_mat

from core import (NATIVE, content_and_cycles, finish, hankel, next_normal,
                  realized, require, valuation, word)


def check_window(digits, states, p, q, n, shift):
    matrix = fmpz_mat(hankel(digits, n, n, shift))
    determinant = int(matrix.det())
    if not determinant:
        return False
    c, beta, a = p-q, Fraction(q, p), valuation(q)
    inverse = fmpq_mat(matrix).inv()
    y = fmpq_mat([[states[shift+r]] for r in range(n)])
    tail = fmpq_mat([[states[shift+n+r]] for r in range(n)])
    coefficients = [Fraction(str((inverse*y)[i, 0])) for i in range(n)]
    mu = [-Fraction(c, p)*beta**i for i in range(n)]
    error = inverse*tail
    for i in range(n):
        require(coefficients[i]-mu[i] == beta**n*Fraction(str(error[i, 0])),
                'complete natural coefficient identity')
        bound = n*a-valuation(determinant)
        require(valuation(coefficients[i]-mu[i]) >= bound, 'adjugate error valuation')
        if i*a < bound:
            require(valuation(coefficients[i]) == i*a, 'strict natural coefficient valuation')
    k, j = n//2, (n+1)//2
    shifted_y = fmpq_mat([[states[shift+j+r]] for r in range(n)])
    nu = fmpq_mat([[str(Fraction(c, q)*Fraction(p, q)**(j-1-i))] for i in range(j)])
    h_j = fmpq_mat(hankel(digits, n, j, shift))
    rho_j = Fraction(p, q)**j
    require(shifted_y == fmpq(str(rho_j))*y+h_j*nu, 'two-shift exact state recurrence')
    require(fmpz_mat(hankel(digits, n, j+k, shift)).rank() == n,
            'disjoint first-j and last-k column spaces')
    return True


def rational_price_counterexample():
    y = [Fraction(440, 729), Fraction(55, 81), Fraction(8, 9), Fraction(1)]
    e = [0, 1, 0]
    require(all(8*y[i+1] == 9*y[i]+e[i] for i in range(3)),
            'rational counterexample retains every endpoint')
    require(int(fmpz_mat(hankel(e, 2, 2)).det()) == -1, 'rational window is normal')
    require(y[0] < 8 < 729*y[0] and valuation(y[0]) == 3,
            'common odd denominator is a real price obligation')


def conditional_ceilings():
    ctx.prec = 160
    for (p, q, _), k in zip(NATIVE, (73, 6687, 5412938)):
        # Logarithm of the displayed conditional upper ceiling for y_m+1.
        log_bound = (k*arb(q).log()+arb(p-q).log()-arb(p).log()
                     -(k+1)*(arb(p)/q).log()
                     -arb(k+1)*(arb(k+1).log()/2)+k*arb(2).log())
        require(log_bound > 0, 'conditional Cramer source ceiling is nontrivial')


def main():
    rng = random.Random(6937)
    digits = [rng.randrange(2) for _ in range(100)]
    count = 0
    for p, q, chart in NATIVE:
        states = realized(p, q, digits, chart)
        for shift in (0, 3):
            for n in (6, 12, 18, 24):
                count += check_window(digits, states, p, q, n, shift)
    e, z = word('q2', 100)
    for shift in (0, 3):
        n = next_normal(e, 12, shift)
        count += check_window(e, z, 3, 2, n, shift)
    require(count >= 18, 'declared natural-coefficient finite coverage')
    rational_price_counterexample()
    conditional_ceilings()
    content_and_cycles()
    print('Exact coefficient and two-shift windows:', count, flush=True)
    return finish()


if __name__ == '__main__':
    raise SystemExit(main())
