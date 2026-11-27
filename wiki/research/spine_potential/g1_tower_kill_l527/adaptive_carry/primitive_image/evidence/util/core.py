"""Exact word, coefficient-kernel and affine-image arithmetic.

No mathematical check uses Python assertions. Callers check witnesses through
the shared Checker; structural impossibilities raise explicit exceptions.
"""

from fractions import Fraction
from math import gcd, isqrt, lcm

import flint


def v2(value):
    value = abs(value)
    return (value & -value).bit_length() - 1 if value else None


def word(kind, count=200):
    result = []
    depth = 4
    state = 1729
    for i in range(count):
        if kind in ('tm', 'ramp'):
            d = depth if kind == 'tm' else 4 + i
            result.extend([1] * d + [0])
            depth += 1 + (i.bit_count() & 1)
        elif kind == 'burst':
            d = 16 + i
            b = (3 * (d + 1) - (isqrt(d - 1) + 1) - 2) // 4
            result.extend([1] * d + [0] + [1, 0] * b)
        elif kind == 'density':
            s = i + 1
            result.extend([1] * (4 * s) + [0] + [1, 0] * (3 * s - isqrt(s - 1) - 1))
        elif kind == 'irregular':
            d = 16 + i
            clearance = isqrt(d - 1) + 9
            maximum = (3 * (d + 1) - clearance) // 2
            used = 1
            result.extend([1] * d + [0])
            while True:
                state = (1103515245 * state + 12345) % (2**31)
                short = 1 + ((state >> 16) & 1)
                if used + short + 1 > maximum:
                    break
                result.extend([1] * short + [0])
                used += short + 1
            if not clearance <= 3 * (d + 1) - 2 * used <= clearance + 5:
                raise ArithmeticError('irregular clearance')
        else:
            raise ValueError(kind)
    return result


def depth_word(depths):
    return [letter for d in depths for letter in [1] * d + [0]]


def coefficients(letters, limit):
    result = {}
    odd = even = 0
    for letter in letters:
        if letter:
            odd += 1
        else:
            if odd >= limit:
                break
            result[odd] = result.get(odd, 0) + 2**even
            even += 1
    if odd < limit:
        raise ValueError('word too short for coefficient cutoff')
    return result


def prefix(letters, multiplier=3):
    odds, deposits = [0], [0]
    for t, letter in enumerate(letters):
        if letter:
            odds.append(odds[-1] + 1)
            deposits.append(multiplier * deposits[-1])
        else:
            odds.append(odds[-1])
            deposits.append(deposits[-1] + 2**t)
    return odds, deposits


def residue(letters, bits, multiplier=3, sign=1):
    if len(letters) < bits:
        raise ValueError('word too short for residue')
    o, e = prefix(letters[:bits], multiplier)
    return (-sign * e[-1] * pow(multiplier**o[-1], -1, 2**bits)) % 2**bits


def convolution(p, f, n):
    return [sum(p[i] * f.get(k - i, 0) for i in range(min(k, len(p) - 1) + 1)) for k in range(n + 1)]


def affine(p, f, n=None, multiplier=3, sign=1):
    n = len(p) - 1 if n is None else n
    b = convolution(p, f, n)
    weights = [2**i * multiplier**(n - i) for i in range(n + 1)]
    alpha = sum((p[i] if i < len(p) else 0) * weights[i] for i in range(n + 1))
    beta = sign * sum(b[i] * weights[i] for i in range(n + 1))
    norm = sum(abs(p[i]) * weights[i] for i in range(len(p)))
    return alpha, beta, norm


def rows_of(matrix):
    return [[int(matrix[j, i]) for i in range(matrix.ncols())] for j in range(matrix.nrows()) if any(matrix[j, i] for i in range(matrix.ncols()))]


def full_kernel(rows, dimension):
    if not rows:
        return [[int(i == j) for i in range(dimension)] for j in range(dimension)]
    transposed = flint.fmpz_mat(rows).transpose()
    h, transform = transposed.hnf(transform=True)
    # HNF's integer row algorithm supplies a unimodular transformation.
    # Recomputing its determinant by a generic modular determinant algorithm
    # is prohibitively wasteful: that algorithm prices enormous ambient
    # Hadamard bounds although this determinant is one. Check its equation,
    # then reduce only the much smaller kernel before comparing lattices.
    if transform * transposed != h:
        raise ArithmeticError('incorrect HNF transformation')
    basis = [[int(transform[j, i]) for i in range(dimension)] for j in range(dimension) if all(h[j, k] == 0 for k in range(transposed.ncols()))]
    if not basis:
        return []
    return rows_of(flint.fmpz_mat(basis).lll())


def kernel(f, n, N):
    rows = [[f.get(k - i, 0) for i in range(n + 1)] for k in range(n + 1, N)]
    return full_kernel(rows, n + 1)


def is_full_kernel(rows, basis, dimension):
    """Certify equality by membership, saturation and exact rational dimension.

    The basis is primitive in Z^dimension iff its coordinate columns span
    Z^rank, checked by the HNF of its transpose. Membership then gives an
    upper bound for the constraint rank. A modular rank attaining that bound
    proves equality over Q. A primitive lattice in that rational nullspace
    is the entire integer kernel. No large ambient transformation is needed.
    """
    r = len(basis)
    if not r or any(len(p) != dimension for p in basis):
        return False
    if any(sum(x * y for x, y in zip(p, row)) for p in basis for row in rows):
        return False
    transposed_hnf = rows_of(flint.fmpz_mat(basis).transpose().hnf())
    if transposed_hnf != [[int(i == j) for i in range(r)] for j in range(r)]:
        return False
    if not rows:
        return r == dimension
    for prime in (101, 103, 107, 109, 113):
        reduced = flint.nmod_mat([[x % prime for x in row] for row in rows], prime)
        if reduced.rank() == dimension - r:
            return True
    return False


def same_lattice(left, right):
    return rows_of(flint.fmpz_mat(left).hnf()) == rows_of(flint.fmpz_mat(right).hnf())


def valuation_minimum(basis, f, n, rho, bits, multiplier=3, sign=1):
    values = []
    for p in basis:
        a, b, _ = affine(p, f, n, multiplier, sign)
        values.append((a * rho + b) % 2**bits)
    return v2(gcd(2**bits, *values)), values


def axes(basis):
    n = len(basis[0]) - 1
    reduced, rank = flint.fmpq_mat([list(reversed(p)) for p in basis]).rref()
    pivots = [next(i for i in range(n + 1) if reduced[j, i]) for j in range(rank)]
    result = []
    for j in range(rank):
        denominator = lcm(*(int(reduced[j, i].denominator) for i in range(n + 1)))
        p = [int(reduced[j, n - i] * denominator) for i in range(n + 1)]
        common = gcd(*p)
        result.append([x // common for x in p])
    return result, [n - i for i in pivots]


def gram_schmidt(basis):
    stars, norms = [], []
    for row in basis:
        new = list(map(Fraction, row))
        for old, norm in zip(stars, norms):
            mu = sum(x * y for x, y in zip(row, old)) / norm
            new = [x - mu * y for x, y in zip(new, old)]
        norm = sum(x * x for x in new)
        if norm <= 0:
            raise ArithmeticError('dependent Gram--Schmidt input')
        stars.append(new)
        norms.append(norm)
    return norms


def pow2(exponent):
    return Fraction(2**exponent) if exponent >= 0 else Fraction(1, 2**(-exponent))


def margin_between(valuation, height, low, high):
    ratio = pow2(valuation) / height
    return pow2(low) < ratio < pow2(high)


def macro_data(letters, start, r, k, length):
    blocks = [letters[start + j * length:start + (j + 1) * length] for j in range(r * k)]
    if any(len(b) != length or b.count(0) != 1 for b in blocks):
        raise ValueError('not common one-zero macros')
    deposits = [prefix(b)[1][-1] for b in blocks]
    rows = [[deposits[j + h * k] - deposits[h * k] for h in range(r)] for j in range(1, k)]
    return blocks, deposits, rows


def initial_image(letters, start, r, k, length):
    blocks, deposits, rows = macro_data(letters, start, r, k, length)
    p, q = 3**(length - 1), 2**length
    o, e = prefix(letters[:start])
    result = []
    for b in full_kernel(rows, r):
        c = sum(b[h] * deposits[h * k] for h in range(r))
        x = (p - q) * sum(b[h] * p**(h * k) * q**((r - 1 - h) * k) for h in range(r))
        z = (p - q) * sum(b[h] * q**((r - 1 - h) * k) * prefix(sum(blocks[:h * k], []))[1][-1] for h in range(r)) + q**((r - 1) * k) * c
        result.append([3**o[-1] * x, (3**o[-1] + e[-1]) * x + 2**start * z])
    return result


def direction_columns(letters, start, r, k, length):
    _, _, rows = macro_data(letters, start, r, k, length)
    end = start + (r * k - 1) * length
    o, e = prefix(letters[:end])
    columns = []
    for h in range(r):
        pair = [0, 0]
        for j, sign in [(k - 2, -1), (k - 1, 1)]:
            t = start + (j + h * k) * length
            scale = sign * 2**(end - t)
            pair[0] += scale * 3**o[t]
            pair[1] += scale * (3**o[t] + e[t])
        columns.append(pair)
    return rows, columns
