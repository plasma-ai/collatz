"""Exact arithmetic for the modular-remainder construction.

All functions fail explicitly under optimized Python. Polynomial products
with a large operand use signed limbs, bounding temporary storage.
"""

from __future__ import annotations

import math

from flint import ctx, fmpz_mat, fmpz_poly, nmod_poly

ctx.threads = 1


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def connection(values, prime):
    """Propose a normalized connection by discrepancy updates.

    Minimality is checked separately by certify_connection at each consumed
    prefix, rather than inferred merely from this implementation's length.
    """
    current, previous = [1], [1]
    length, delay, old_discrepancy = 0, 1, 1
    for position, value in enumerate(values):
        discrepancy = (
            value
            + sum(current[j] * values[position - j] for j in range(1, len(current)))
        ) % prime
        if not discrepancy:
            delay += 1
            continue
        saved = current[:]
        ratio = discrepancy * pow(old_discrepancy, -1, prime) % prime
        current += [0] * max(0, len(previous) + delay - len(current))
        for j, coefficient in enumerate(previous):
            current[j + delay] = (current[j + delay] - ratio * coefficient) % prime
        if 2 * length <= position:
            length, previous, old_discrepancy, delay = (
                position + 1 - length,
                saved,
                discrepancy,
                1,
            )
        else:
            delay += 1
    return length, [c if c <= prime // 2 else c - prime for c in current]


def certify_connection(values, prime, order, coefficients):
    """Exact existence and minimality certificate when N>=2L-1.

    For a smaller pair (E,J), CJ-EP has degree <N and order >=N,
    so vanishes. Coprimality then forces a polynomial multiple, whose
    pair order cannot be smaller. This is a proof, not a rank heuristic.
    """
    size = len(values)
    cp = nmod_poly(coefficients, prime)
    product = (cp * nmod_poly(values, prime)).truncate(size)
    require(cp[0] == 1 and cp.degree() <= order, "normalized connection")
    require(product.degree() < order, "all recurrence equations")
    if order == 0:
        require(product.is_zero() and cp == nmod_poly([1], prime), "zero order")
        return
    require(size >= 2 * order - 1, "minimality certificate has enough terms")
    require(cp.gcd(product).degree() == 0, "coprime connection pair")
    require(max(cp.degree(), product.degree() + 1) == order, "exact pair order")


def qualify(signs, level, prime, jump_index):
    """Certify the actual jump, surplus, and the pivot's two rank consequences."""
    values = [signs[j] - signs[j - 1] for j in range(2, 3 * level + 1)]
    order, cp = connection(values[:jump_index], prime)
    certify_connection(values[:jump_index], prime, order, cp)
    discrepancy = sum(cp[j] * values[jump_index - j] for j in range(len(cp))) % prime
    require(discrepancy != 0, "actual next discrepancy")
    require(2 * order <= jump_index and (jump_index + 2) // 2 == level, "jump level")
    post_order, post = connection(values[: jump_index + 1], prime)
    post_poly = nmod_poly(post, prime)
    require(
        post_poly[0] == 1 and post_poly.degree() <= post_order,
        "normalized post-jump connection of the stated order",
    )
    post_product = post_poly * nmod_poly(values[: jump_index + 1], prime)
    require(
        post_product.truncate(jump_index + 1).degree() < post_order,
        "post-jump recurrence exists",
    )
    require(
        post_order == jump_index + 1 - order and post_order > order,
        "cross-polynomial lower bound attains post order",
    )
    surplus, sc = connection(values, prime)
    certify_connection(values, prime, surplus, sc)
    require(5 * surplus >= 6 * level - 5, "complexity surplus")
    gp = fmpz_poly(cp) * fmpz_poly([1, -1])
    product = gp * fmpz_poly(signs[: 3 * level + 1])
    start = jump_index + 2
    require(1 <= gp.degree() <= order + 1 <= level, "connection degree")
    require(gp[0] == 1 and gp(1) == 0, "connection endpoints")
    require(
        all(int(product[j]) % prime == 0 for j in range(order + 2, start)),
        "every modular prefix error",
    )
    require(int(product[start]) % prime != 0, "pivot diagonal is a prime unit")
    require(start - level + 1 >= order + 2, "whole upper triangle is in the zero range")
    return {
        "r": level,
        "prime": prime,
        "jump_index": jump_index,
        "pre_order": order,
        "post_order": post_order,
        "surplus": surplus,
        "C": cp,
        "G_degree": gp.degree(),
        "G_leading": int(gp.leading_coefficient()),
        "delta": int(product[start]),
        "ranks": [level, level + 1],
    }


def signed_score(signs, level):
    """Scan both signs and every maximal run in the full [1,3r] window."""
    end = 3 * level
    best = None
    count = 0
    for lag in range(1, end):
        position = 1
        while position + lag <= end:
            orientation = signs[position] * signs[position + lag]
            start = position
            position += 1
            while (
                position + lag <= end
                and signs[position] * signs[position + lag] == orientation
            ):
                position += 1
            numerator = 1750 * (position - start) - 231 * (start + lag)
            if best is None or numerator > best["numerator"]:
                best = {
                    "numerator": numerator,
                    "i": start,
                    "lag": lag,
                    "length": position - start,
                    "sign": orientation,
                }
            count += 1
    require(best is not None, "nonempty score domain")
    return {"r": level, "maximum": best, "maximal_runs": count}


def extended_gcd(a, b):
    x, y, u, v = 1, 0, 0, 1
    while b:
        quotient = a // b
        a, b = b, a - quotient * b
        x, u = u, x - quotient * u
        y, v = v, y - quotient * v
    return a, x, y


def congruence_lattice(rows, denominator):
    """Complete column basis of {z: rows*z=0 modulo denominator}."""
    dimension = len(rows[0])
    basis = fmpz_mat(
        [[int(i == j) for j in range(dimension)] for i in range(dimension)]
    )
    for row in rows:
        residues = [
            sum(row[i] * int(basis[i, j]) for i in range(dimension)) % denominator
            for j in range(dimension)
        ]
        if not any(residues):
            continue
        initial = residues[:]
        change = fmpz_mat(
            [[int(i == j) for j in range(dimension)] for i in range(dimension)]
        )
        for j in range(1, dimension):
            if not residues[j]:
                continue
            a, b = residues[0], residues[j]
            divisor, x, y = extended_gcd(a, b)
            require(a * x + b * y == divisor > 0, "Bezout identity")
            for i in range(dimension):
                first, other = int(change[i, 0]), int(change[i, j])
                change[i, 0] = x * first + y * other
                change[i, j] = (-b // divisor) * first + (a // divisor) * other
            residues[0], residues[j] = divisor, 0
        require(abs(int(change.det())) == 1, "congruence change is unimodular")
        require(
            [
                sum(initial[i] * int(change[i, j]) for i in range(dimension))
                for j in range(dimension)
            ]
            == residues,
            "complete gcd row reduction",
        )
        scale = denominator // math.gcd(denominator, residues[0])
        for i in range(dimension):
            change[i, 0] *= scale
        raw = (basis * change).transpose()
        hermite, transform = raw.hnf(transform=True)
        require(
            transform * raw == hermite and abs(int(transform.det())) == 1,
            "Hermite change preserves the entire lattice",
        )
        basis = hermite.transpose()
    require(
        all(
            sum(row[i] * int(basis[i, j]) for i in range(dimension)) % denominator == 0
            for row in rows
            for j in range(dimension)
        ),
        "all lattice congruences",
    )
    return basis


def multiply_small(big, small, limit=None):
    """Exact signed-limb product; one operand has small integer coefficients."""
    big, small = list(map(int, big)), list(map(int, small))
    bits = 256
    length = len(big) + len(small) - 1
    if limit is not None:
        length = min(length, limit)
    result = [0] * length
    mask = (1 << bits) - 1
    remaining = [abs(x) for x in big]
    signs = [1 if x >= 0 else -1 for x in big]
    small_poly = fmpz_poly(small)
    offset = 0
    while any(remaining):
        digits = [signs[j] * (x & mask) for j, x in enumerate(remaining)]
        product = fmpz_poly(digits) * small_poly
        for j in range(min(length, len(product))):
            result[j] += int(product[j]) << offset
        remaining = [x >> bits for x in remaining]
        offset += bits
    return result


def reduce_rows(rows):
    """Reduce in the original coefficient metric; certify every basis change."""
    dimension = len(rows)
    gram = fmpz_mat(
        [
            [sum(x * y for x, y in zip(row, other, strict=True)) for other in rows]
            for row in rows
        ]
    )
    if dimension == 2:
        aa, bb, ab = int(gram[0, 0]), int(gram[1, 1]), int(gram[0, 1])
        change = [[1, 0], [0, 1]]
        while True:
            if bb < aa:
                aa, bb = bb, aa
                change[0], change[1] = change[1], change[0]
            quotient = (2 * ab + aa) // (2 * aa)
            if not quotient:
                break
            bb, ab = (
                bb - 2 * quotient * ab + quotient * quotient * aa,
                ab - quotient * aa,
            )
            change[1] = [
                y - quotient * x for x, y in zip(change[0], change[1], strict=True)
            ]
        transform = fmpz_mat(change)
        reduced_gram = transform * gram * transform.transpose()
        require(reduced_gram == fmpz_mat([[aa, ab], [ab, bb]]), "exact Gauss Gram")
        require(aa <= bb and 2 * abs(ab) <= aa, "Gauss shortest-vector certificate")
    else:
        reduced_gram, transform = gram.lll(transform=True, rep="gram")
        require(
            reduced_gram == transform * gram * transform.transpose(), "exact LLL Gram"
        )
    require(abs(int(transform.det())) == 1, "original lattice basis preserved")
    raw = fmpz_mat(rows)
    reduced = transform * raw
    out = [[int(x) for x in row] for row in reduced.tolist()]
    check_gram = fmpz_mat(
        [
            [sum(x * y for x, y in zip(row, other, strict=True)) for other in out]
            for row in out
        ]
    )
    require(check_gram == reduced_gram, "reconstructed original-coordinate Gram")
    return out, reduced_gram


def toeplitz_section(moments, right_sides):
    """Return a common integral denominator and numerator columns.

    T[i,j] = moments[n-1+i-j]. All leading principal minors must be
    nonzero. Fraction-free forward/backward prediction recursions use
    O(n * number_of_rhs) coefficient storage instead of a dense inverse.
    The caller independently checks the final section by convolution.
    """
    size = len(right_sides[0])
    require(len(moments) == 2 * size - 1, "complete Toeplitz moment domain")
    require(all(len(rhs) == size for rhs in right_sides), "equal RHS lengths")
    xpoly = fmpz_poly([0, 1])
    forward = backward = fmpz_poly([1])
    numerators = [fmpz_poly() for _ in right_sides]
    previous_det, next_det = 1, int(moments[size - 1])

    def divide_exact(poly, divisor):
        quotient = poly // divisor
        require(quotient * divisor == poly, "fraction-free polynomial division")
        return quotient

    for length in range(size):
        require(next_det != 0, "nonzero leading Toeplitz minor")
        for j, rhs in enumerate(right_sides):
            row = numerators[j]
            residual = rhs[length] * previous_det - sum(
                int(row[k]) * moments[size - 1 + length - k] for k in range(length)
            )
            numerators[j] = divide_exact(
                next_det * row + residual * backward,
                previous_det,
            )
        if length == size - 1:
            break
        alpha = sum(
            int(forward[k]) * moments[size + length - k] for k in range(length + 1)
        )
        delta = sum(int(backward[k]) * moments[size - 2 - k] for k in range(length + 1))
        shifted = xpoly * backward
        forward, backward = (
            divide_exact(next_det * forward - alpha * shifted, previous_det),
            divide_exact(next_det * shifted - delta * forward, previous_det),
        )
        det_numerator = next_det * next_det - alpha * delta
        require(det_numerator % previous_det == 0, "fraction-free determinant division")
        previous_det, next_det = next_det, det_numerator // previous_det
    divisor = abs(next_det)
    for poly in numerators:
        divisor = math.gcd(divisor, int(poly.content()))
    if next_det < 0:
        divisor = -divisor
    denominator = next_det // divisor
    numerators = [divide_exact(poly, divisor) for poly in numerators]
    return denominator, numerators
