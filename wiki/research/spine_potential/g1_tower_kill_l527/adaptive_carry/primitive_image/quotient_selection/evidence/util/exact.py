"""Exact finite word generation and complete Euclidean coset enumeration."""

from fractions import Fraction as Q
from math import gcd, isqrt

import flint


def rows(matrix):
    return [[int(matrix[i, j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows())]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def orbit_word(seed, length):
    result = []
    x = seed
    for _ in range(length):
        bit = x % 2
        result.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return result


def slow_word(count):
    letters, anchors = [], []
    power, total_d, total_g = 1, 0, 0
    for i in range(count):
        d = 4 + ((i + 1).bit_length() - 1) // 4
        power *= 3**d
        next_d = total_d + d
        next_g = power.bit_length() - 1 - next_d - ((i + 2).bit_length() - 1) // 2
        g = next_g - total_g
        if not 1 <= g <= d:
            raise ArithmeticError('slow-word gap outside proved bounds')
        anchors.append((len(letters), d, g, total_d, total_g))
        letters.extend([1] * d + [0] * g)
        total_d, total_g = next_d, next_g
    return letters, anchors


def split(basis, values):
    """Unimodular splitting by one integral functional."""
    if not any(values):
        return 0, None, basis
    column = flint.fmpz_mat([[v] for v in values])
    h, u = column.hnf(transform=True)
    if u * column != h:
        raise ArithmeticError('functional HNF transformation')
    changed = u * basis
    nz = [j for j in range(h.nrows()) if h[j, 0]]
    if len(nz) != 1:
        raise ArithmeticError('functional HNF rank')
    j = nz[0]
    all_rows = rows(changed)
    return int(h[j, 0]), all_rows[j], flint.fmpz_mat(all_rows[:j] + all_rows[j + 1:])


def nearest(q):
    return (2 * q.numerator + q.denominator) // (2 * q.denominator)


def exact_cvp(s, lattice, node_limit=200000):
    """Return the exact minimum squared norm in s+lattice, or fail.

    Rational Gram--Schmidt bounds enumerate every integer coordinate
    inside the current sphere. No floating-point pruning is used.
    """
    basis = rows(flint.fmpz_mat(lattice).lll())
    stars, norms, mu = [], [], []
    for b in basis:
        v, coeffs = list(map(Q, b)), []
        for star, norm in zip(stars, norms):
            c = dot(b, star) / norm
            coeffs.append(c)
            v = [x - c * y for x, y in zip(v, star)]
        norm = dot(v, v)
        if norm <= 0:
            raise ArithmeticError('dependent CVP basis')
        stars.append(v)
        norms.append(norm)
        mu.append(coeffs)
    target = [-x for x in s]
    coeffs = [dot(target, star) / norm for star, norm in zip(stars, norms)]
    perp = Q(dot(target, target)) - sum(c * c * v for c, v in zip(coeffs, norms))
    if perp < 0:
        raise ArithmeticError('negative perpendicular square')
    z = [0] * len(basis)
    for i in range(len(basis) - 1, -1, -1):
        z[i] = nearest(coeffs[i] - sum(z[j] * mu[j][i] for j in range(i + 1, len(basis))))

    def vector():
        return [s[k] + sum(z[j] * basis[j][k] for j in range(len(basis)))
                for k in range(len(s))]

    best_vector = vector()
    best = dot(best_vector, best_vector)
    nodes = 0

    def search(i, cost):
        nonlocal nodes, best, best_vector
        nodes += 1
        if nodes > node_limit:
            raise ArithmeticError('CVP enumeration incomplete: node limit')
        room = Q(best) - perp - cost
        if room < 0:
            return
        if i < 0:
            candidate = vector()
            square = dot(candidate, candidate)
            if square < best:
                best, best_vector = square, candidate
            return
        center = coeffs[i] - sum(z[j] * mu[j][i] for j in range(i + 1, len(basis)))
        square_radius = room / norms[i]
        bound = isqrt(square_radius.numerator // square_radius.denominator) + 1
        middle = nearest(center)
        for delta in range(bound + 2):
            for value in ([middle] if delta == 0 else [middle - delta, middle + delta]):
                part = (Q(value) - center)**2 * norms[i]
                if part <= room:
                    z[i] = value
                    search(i - 1, cost + part)

    search(len(basis) - 1, Q(0))
    if dot(best_vector, best_vector) != best:
        raise ArithmeticError('CVP returned score mismatch')
    return best, best_vector


def online_module(f, cutoff):
    """Reconstruct reduced rational modules and check the complete content ledger."""
    q = flint.fmpz_poly([0, 1])

    def degree(row):
        return max(p.degree() for p in row)

    def position(row):
        return int(row[1].degree() >= row[0].degree())

    def primitive(row):
        content = gcd(*(int(c) for p in row for c in p.coeffs()))
        if not content:
            raise ArithmeticError('zero module row')
        if row[position(row)][degree(row)] < 0:
            content = -content
        return tuple(flint.fmpz_poly([int(c) // content for c in p.coeffs()]) for p in row)

    def image(row):
        d = degree(row)
        raw = [sum(int(p[i]) * 2**i * 3**(d - i) for i in range(d + 1)) for p in row]
        content = gcd(*raw)
        if not content:
            raise ArithmeticError('zero module image')
        return content, [c // content for c in raw]

    def det(a, b):
        return a[0] * b[1] - a[1] * b[0]

    def discrepancy(row, N):
        return sum(int(row[0][i]) * f.get(N - i, 0)
                   for i in range(row[0].degree() + 1)) - int(row[1][N])

    def odd(x):
        x = abs(x)
        if not x:
            raise ArithmeticError('zero determinant or reduced exchange coefficient')
        return x // (x & -x)

    basis = [(flint.fmpz_poly([1]), flint.fmpz_poly([])),
             (flint.fmpz_poly([]), flint.fmpz_poly([1]))]
    product_a, product_k, injections = 1, 1, {}
    for N in range(cutoff):
        e = [discrepancy(row, N) for row in basis]
        active = [i for i in (0, 1) if e[i]]
        if not active:
            raise ArithmeticError('module discrepancy functional unexpectedly zero')
        pivot = min(active, key=lambda i: (degree(basis[i]), position(basis[i])))
        other = 1 - pivot
        old = basis[:]
        old_images = [image(row) for row in old]
        basis[pivot] = tuple(q * p for p in old[pivot])
        if e[other]:
            new = tuple(e[pivot] * old[other][i] - e[other] * old[pivot][i] for i in (0, 1))
            grade = degree(new)
            if grade != degree(old[other]):
                raise ArithmeticError('module predictable degree')
            A = e[pivot] * 3**(grade - degree(old[other])) * old_images[other][0]
            B = -e[other] * 3**(grade - degree(old[pivot])) * old_images[pivot][0]
            common = gcd(A, B)
            A, B = A // common, B // common
            vector = [A * old_images[other][1][i] + B * old_images[pivot][1][i] for i in (0, 1)]
            k = gcd(*vector)
            old_det = det(old_images[pivot][1], old_images[other][1])
            basis[other] = primitive(new)
            new_z = image(basis[other])[1]
            new_det = det(old_images[pivot][1], new_z)
            if (gcd(A, B) != 1 or old_det % k or abs(new_det) * k != abs(A * old_det)
                    or new_z not in ([v // k for v in vector], [-v // k for v in vector])):
                raise ArithmeticError('primitive exchange content identity')
            product_a *= odd(A)
            product_k *= odd(k)
            if product_a != product_k * odd(new_det):
                raise ArithmeticError('telescoping odd-content ledger')
            if odd(A) > 1:
                injections[N] = (A, B, k, abs(old_det), abs(new_det))
        if image(basis[pivot])[1] != old_images[pivot][1]:
            raise ArithmeticError('q multiplication changed primitive image')
        determinant = det(basis[0], basis[1])
        if (determinant.degree() != N + 1 or any(determinant[i] for i in range(N + 1))
                or sum(map(degree, basis)) != N + 1 or position(basis[0]) == position(basis[1])
                or any(discrepancy(row, j) for row in basis for j in range(N + 1))):
            raise ArithmeticError('complete online module identity')
    return basis, injections
