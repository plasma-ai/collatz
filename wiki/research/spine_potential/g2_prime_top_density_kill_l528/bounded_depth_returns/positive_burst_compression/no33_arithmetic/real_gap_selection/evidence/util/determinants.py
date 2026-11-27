"""Exact determinant polynomials and signed tropical extrema."""

from flint import fmpz_poly

from checks import require


def polynomial_determinant(exponents):
    """Fraction-free elimination over Z[X], with checked exact divisions."""
    size = len(exponents)
    mm = [[fmpz_poly([0] * e + [1]) for e in row] for row in exponents]
    previous = fmpz_poly([1])
    sign = 1
    for k in range(size - 1):
        if not mm[k][k]:
            pivot = next((j for j in range(k + 1, size) if mm[j][k]), None)
            if pivot is None:
                return fmpz_poly()
            mm[pivot], mm[k] = mm[k], mm[pivot]
            sign = -sign
        pivot = mm[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                value = mm[i][j] * pivot - mm[i][k] * mm[k][j]
                quotient, remainder = divmod(value, previous)
                require(not remainder, 'Exact polynomial Bareiss division')
                mm[i][j] = quotient
            mm[i][k] = fmpz_poly()
        previous = pivot
    return sign * mm[-1][-1]


def optimum(exponents, sign=1):
    """Subset DP: extreme assignment exponent, multiplicity, signed count."""
    size = len(exponents)
    data = {0: (0, 1, 1)}
    for i in range(size):
        following = {}
        for mask, (score, multiplicity, signed) in data.items():
            for j in range(size):
                if mask >> j & 1:
                    continue
                key = mask | 1 << j
                value = score + sign * exponents[i][j]
                parity = (mask >> (j + 1)).bit_count() % 2
                contribution = signed * (-1 if parity else 1)
                if key not in following or value < following[key][0]:
                    following[key] = value, multiplicity, contribution
                elif value == following[key][0]:
                    old = following[key]
                    following[key] = value, old[1] + multiplicity, old[2] + contribution
        data = following
    value, multiplicity, signed = data[(1 << size) - 1]
    return sign * value, multiplicity, signed
