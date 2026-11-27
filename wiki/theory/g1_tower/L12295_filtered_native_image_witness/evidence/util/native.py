"""Exact coefficient operations for the retained native contact witnesses."""

import itertools
import math
from fractions import Fraction

from flint import fmpz_mat


def convolution(left, right, length):
    result = [0] * length
    for i, a in enumerate(left[:length]):
        if a:
            for j, b in enumerate(right[:length - i]):
                result[i + j] += a * b
    return result


def powers(coefficients, length):
    result = [[1] + [0] * (length - 1)]
    for _ in range(4):
        result.append(convolution(result[-1], coefficients, length))
    return result


def trim(poly):
    result = list(poly)
    while result and not result[-1]:
        result.pop()
    return result


def multiply_linear(polynomials, a, b):
    length = max(map(len, polynomials)) + max(len(a), len(b)) - 1
    result = [[0] * length for _ in range(len(polynomials) + 1)]
    for j, poly in enumerate(polynomials):
        for degree, factor in ((j, a), (j + 1, b)):
            for i, value in enumerate(convolution(poly, factor, length)):
                result[degree][i] += value
    return result


def norm(vector):
    return sum(map(abs, vector))


def image(full, n):
    return [sum(a * 2**i * 3**(n - 1 - i) for i, a in enumerate(poly))
            for poly in full]


def value(coefficients, source):
    # Coordinates are E_j=3^(n-1)Q_j(2/3); J(X)=sum E_j(-X)^j.
    return sum(a * (-source)**j for j, a in enumerate(coefficients))


def profile(coefficients, n):
    length = len(coefficients)
    result = min(max(2 * n - 2, ell) + (a & -a).bit_length() - 1
                 for power in powers(coefficients, length)[1:]
                 for ell, a in enumerate(power) if ell >= n and a)
    if result >= length:
        raise ValueError('coefficient prefix does not certify the infinite minimum')
    return result


def mass(coefficients, source, n):
    partial = sum(Fraction(a) * Fraction(2, 3)**i
                  for i, a in enumerate(coefficients[:n]))
    return source**4 + max(Fraction(1), partial)**4


def orbit_series(start, length):
    result = [0] * length
    x, odd, even, steps = start, 0, 0, 0
    while odd < length:
        if x == 0 or steps > 100000:
            raise ValueError('orbit prefix exceeded its stated finite domain')
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            result[odd] += 2**even
            x //= 2
            even += 1
        steps += 1
    return result


def row_hnf(vectors):
    matrix = fmpz_mat(vectors).hnf()
    return [[int(x) for x in row] for row in matrix.tolist() if any(row)]


class Contact:
    def __init__(self, coefficients, n):
        self.n, self.N = n, 2 * n - 2
        self.powers = powers(coefficients, self.N)
        self.columns = [(j, a) for j in range(1, 5) for a in range(n - 1)]
        self.rows = [[self.powers[j][ell - a] if ell >= a else 0
                      for j, a in self.columns] for ell in range(n, self.N)]

    def vector(self, full):
        return [full[j][a] if a < len(full[j]) else 0 for j, a in self.columns]

    def full(self, vector):
        result = [[0] * self.n for _ in range(5)]
        for (j, a), x in zip(self.columns, vector, strict=True):
            result[j][a] = x
        for j in range(1, 5):
            for a, x in enumerate(convolution(result[j], self.powers[j], self.n)):
                result[0][a] -= x
        return result

    def residual(self, full):
        result = [0] * self.N
        for j, poly in enumerate(full):
            for a, x in enumerate(convolution(poly, self.powers[j], self.N)):
                result[a] += x
        return result

    def image(self, vector):
        return image(self.full(vector), self.n)


def make_library(coefficients, scalars, n):
    contacts = {}
    for m in range(3, n + 1):
        a, b = scalars[str(m)]
        common = min(i for poly in (a, b) for i, x in enumerate(poly) if x)
        a, b = trim(a[common:]), trim(b[common:])
        if math.gcd(*(a + b)) != 1:
            raise ValueError('the retained scalar contact is not primitive')
        if next(x for x in a + b if x) < 0:
            a, b = [-x for x in a], [-x for x in b]
        key = tuple(a), tuple(b)
        if key in contacts:
            contacts[key]['orders'].append(m)
            continue
        residual = convolution(b, coefficients, 2 * n - 1)
        for i, x in enumerate(a):
            residual[i] += x
        first = next((i for i, x in enumerate(residual) if x), None)
        contacts[key] = dict(A=a, B=b, degree=max(len(a), len(b)) - 1,
                             contact_at_least=first if first is not None else 2 * n - 1,
                             contact_exact=first is not None, orders=[m])
    return sorted(contacts.values(), key=lambda r: (
        r['degree'], r['contact_at_least'], r['A'], r['B']))


def generators(coefficients, n, library):
    contact = Contact(coefficients, n)
    result, seen = [], set()
    for count in range(1, 5):
        for ids in itertools.combinations_with_replacement(range(len(library)), count):
            degree = sum(library[i]['degree'] for i in ids)
            order = sum(library[i]['contact_at_least'] for i in ids)
            if degree > n - 1 or order + n - 1 - degree < contact.N:
                continue
            full = [[1]]
            for i in ids:
                full = multiply_linear(full, library[i]['A'], library[i]['B'])
            full = [trim(poly) for poly in full] + [[] for _ in range(4 - count)]
            upper = min((n - 1 if j == 0 else n - 2) - (len(poly) - 1)
                        for j, poly in enumerate(full) if poly)
            for shift in range(max(0, contact.N - order), upper + 1):
                shifted = [([0] * shift + poly + [0] * n)[:n] for poly in full]
                vector = tuple(contact.vector(shifted))
                if vector in seen:
                    continue
                seen.add(vector)
                if contact.full(vector) != shifted:
                    raise ValueError('generator lost a coefficient of the original head')
                result.append(list(vector))
    return result


def nominal_generators(scalars, n):
    contact = Contact([0] * (2 * n), n)
    orders, result = [], []
    for indices in itertools.combinations_with_replacement(range(3, n - 5), 4):
        if sum(indices) != n + 3:
            continue
        full = [[1]]
        for m in indices:
            full = multiply_linear(full, *scalars[str(m)])
        orders.append(list(indices))
        result.append(contact.vector(full))
    return orders, result


def balanced_digits(coordinate, cap, degree):
    factor = 3**(degree - cap)
    if coordinate % factor:
        raise ValueError('coordinate is outside its integer evaluation lattice')
    residual, result = coordinate // factor, [0] * (cap + 1)
    for a in range(cap, 0, -1):
        digit = (residual * pow(pow(2, a, 3), -1, 3)) % 3
        if digit == 2:
            digit = -1
        result[a] = digit
        residual = (residual - digit * 2**a) // 3
    result[0] = residual
    return result
