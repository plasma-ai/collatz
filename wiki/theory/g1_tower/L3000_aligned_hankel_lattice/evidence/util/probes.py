"""Exact finite norm, content, residual-sign, and countermodel tests."""

from fractions import Fraction
from math import factorial, log2

from flint import fmpz_mat, fmpz_poly

from .core import ck, coefficients, phi


def first_norm_test(n):
    cs, den, content = coefficients(n, 0)
    E = sum(phi(2*i) for i in range(n))
    scale = Fraction((1 << E)*3**(n*(n-1))*content, den)
    values = [c*scale for c in cs]
    ck(all(c.denominator == 1 for c in values), 'common integer normalization')
    values = [int(c) for c in values]
    norm = sum(abs(c) for c in values)
    ck(norm <= factorial(n)*12**n*3**(E+n*(n-1)), 'valid triangle bound using K at most 12')
    return dict(test='first_norm', n=n, log2_leading=log2(abs(values[-1])),
                log2_norm=log2(norm),
                log2_triangle_reference_K1=log2(factorial(n))+(E+n*(n-1))*log2(3))


def content29():
    n, p, precision = 49, 29, 10
    mod = p**precision
    q, z = 3*pow(2, -1, mod) % mod, 4*pow(3, -1, mod) % mod
    aa, bb = [-3 % mod], [-1 % mod]
    for j in range(1, 2*n-1):
        step = pow(q, (j+2)//3, mod)
        aa.append(step*aa[-1] % mod)
        bb.append((step*bb[-1]-pow(z, j, mod)) % mod)
    values = []
    for m in range(n+1):
        seq = [(a*m+b) % mod for a, b in zip(aa, bb)]
        matrix = fmpz_mat([[seq[i+j] for j in range(n)] for i in range(n)])
        values.append(int(matrix.det()) % mod)
    denominator, accumulated, falling = factorial(n), [0]*(n+1), [1]
    for k in range(n+1):
        scale = values[0]*(denominator//factorial(k))
        for i, c in enumerate(falling):
            accumulated[i] = (accumulated[i]+scale*c) % mod
        values = [(b-a) % mod for a, b in zip(values, values[1:])]
        new = [0]*(len(falling)+1)
        for i, c in enumerate(falling):
            new[i] -= k*c
            new[i+1] += c
        falling = new
    lost = 0
    while denominator % p == 0:
        denominator //= p
        lost += 1
    ck(lost == 1 and all(c % p == 0 for c in accumulated), 'interpolation denominator loss')
    coefficient_modulus = p**(precision-lost)
    cs = [(c//p)*pow(denominator, -1, coefficient_modulus) % coefficient_modulus
          for c in accumulated]
    ck(all(c % p**8 == 0 for c in cs) and any(c % p**9 for c in cs), 'exact full coefficient content at 29')
    ck(cs[0]//p**8 == 16, 'constant coefficient witnesses exact valuation')
    exponent = sum(max(0, n-21*(k+(k+1)//2)) for k in range(1, n+1))
    ck(exponent == 7 and sum(3**(6-i)*2**i for i in range(7)) == 29*71,
       'generic seventh cyclotomic dividend')
    ck(pow(2, 21, 29) == 17, 'nonresonant specialization')
    return dict(test='content29', n=n, precision=precision-lost, exact_content=8,
                generic_e7=exponent, constant_residue=cs[0]//p**8)


def polynomial_determinant(matrix):
    a = [row[:] for row in matrix]
    n, sign, previous = len(a), 1, fmpz_poly(1)
    for k in range(n-1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return fmpz_poly(0)
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                quotient, remainder = divmod(a[i][j]*pivot-a[i][k]*a[k][j], previous)
                ck(not remainder, 'exact Bareiss division')
                a[i][j] = quotient
        previous = pivot
    return sign*a[-1][-1]


def leading_signs(n):
    q = fmpz_poly([0, 1])
    seq = [q**phi(j) for j in range(2*n-1)]
    determinant = polynomial_determinant([[seq[i+j] for j in range(n)] for i in range(n)])
    if n in (2, 3):
        ck(not determinant, 'small-order homogeneous zero')
        return dict(test='leading_residual', n=n, zero=True)
    ck(bool(determinant), 'relevant homogeneous determinant nonzero')
    _, factors = determinant.factor()
    residual = fmpz_poly(1)
    for factor, exponent in factors:
        if factor != q and not factor.is_cyclotomic():
            residual *= factor**exponent
    negative = sum(c < 0 for c in residual)
    expected = {7: (6, 0), 14: (86, 4), 21: (323, 100)}
    ck((residual.degree(), negative) == expected[n], 'residual degree and mixed signs')
    if n == 14:
        ck([int(residual[k]) for k in range(4)] == [-3, -9, -20, -9], 'negative initial residual coefficients')
    return dict(test='leading_residual', n=n, degree=residual.degree(),
                negative=negative, positive=sum(c > 0 for c in residual))


def elementary_repair_checks():
    for j in range(-100, 101):
        ck(phi(j+3) == phi(j)+j+3 and phi(-j-3) == phi(j), 'bilateral exponent identities')
    # A rigorous loose bound suffices to test the explicitly conditional rank model.
    merged_upper = Fraction(1, 54)+Fraction(1, 50)
    model_upper = (Fraction(2, 3)+Fraction(7, 54))/(Fraction(2, 3)-Fraction(3, 32)-merged_upper)
    ck(model_upper < Fraction(3, 2) and 3**2 > 2**3, 'phase-merge model remains below log2(3)')
    return dict(test='bilateral_and_rank_model', merged_cost_upper=str(merged_upper),
                window_upper=str(model_upper))


def countermodel(n):
    V, loss = n**3, n*n
    x = fmpz_poly([0, 1])
    polynomials = [fmpz_poly([1 << V]), (1 << (V-loss))*(x-1)+(1 << V)]
    polynomials += [(x-1)**2*x**j+(1 << V) for j in range(n-1)]
    matrix = fmpz_mat([list(map(int, p.coeffs()))+[0]*(n+1-len(p)) for p in polynomials])
    ck(abs(int(matrix.det())) == 1 << (2*V-loss), 'countermodel covolume')
    ck(all(int(p(1)) == 1 << V for p in polynomials), 'countermodel exact nonzero generator values')
    ck(all(int(p.derivative()(1)) % (1 << (V-loss)) == 0 for p in polynomials), 'countermodel first jets')
    ck(all(p.gcd(p.derivative()).degree() == 0 for p in polynomials), 'countermodel generators squarefree')
    return dict(test='squarefree_countermodel', n=n, V=V, loss=loss, log2_covolume=2*V-loss)
