"""Exact first tests and the retained fixed-input operator image certificate."""

from __future__ import annotations

import itertools
import math
from collections import defaultdict
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import C0, C1, CS, Z0, Z1, Q, R, comb, heads, read, thue
from .refinements import introws, kernel, matrix, pair, tape, valuation, weights


def ceil_log2(x: F) -> int:
    """Enclose a rational weight by the next power of two exactly."""
    x = F(x)
    require(x >= 1, 'positive increasing weights')
    exponent = max(0, x.numerator.bit_length() - x.denominator.bit_length())
    if F(2) ** exponent < x:
        exponent += 1
    require(x <= 2**exponent < 2 * x, 'exact dyadic weight enclosure')
    return exponent


def gram_diagonal(basis: list[list[int]]) -> list[F]:
    """Compute exact Gram--Schmidt squared lengths from the Gram matrix."""
    gram = [[F(sum(x * y for x, y in zip(v, w))) for w in basis] for v in basis]
    lengths, coeffs = [], []
    for i in range(len(basis)):
        row = []
        for j in range(i):
            row.append(
                (gram[i][j] - sum(row[t] * coeffs[j][t] * lengths[t] for t in range(j)))
                / lengths[j]
            )
        length = gram[i][i] - sum(row[t] ** 2 * lengths[t] for t in range(i))
        require(length > 0, 'independent exact Gram-Schmidt vectors')
        lengths.append(length)
        coeffs.append(row)
    return lengths


def replay_operator_image() -> dict[str, object]:
    """Reconstruct the complete operator image and check its useful-vector lower bound."""
    row = read('banded_image.json')
    n, d, start, width, loss = (row[k] for k in ('n', 'd', 'J', 'width', 'loss'))
    require((n, d, start, width, loss) == (8, 14, 19, 3, 0), 'specified operator class')
    h, partial = heads(thue(100), 100)
    aa, output = matrix(h, n, d, start), matrix(h, n - loss, d + width, start)
    ker = kernel(aa)
    vec, basis = row['selected_input'], row['saturated_image_basis']
    require(len(vec) == d + 1 and any(vec), 'fixed nonzero input')
    require(
        all(sum(x * y for x, y in zip(r, vec)) == 0 for r in aa),
        'input kernel membership',
    )
    require(pair(vec, partial, start)[:2] == (0, 0), 'input coefficient pair zero')
    cols = [(s, j) for s in range(width + 1) for j in range(d + 1)]
    constraints = introws(
        [[v[j] * r[j + s] for s, j in cols] for r in output for v in ker]
    )
    prime = 2147483647
    modrank = flint.nmod_mat(
        [[x % prime for x in r] for r in constraints], prime
    ).rank()
    null, dim = flint.fmpz_mat(constraints).nullspace()
    ops = [[int(null[j, i]) for j in range(len(cols))] for i in range(dim)]
    require(dim == len(cols) - modrank == 4, 'complete rational operator dimension')
    require(flint.fmpz_mat(ops).rank() == dim, 'independent rational operator basis')
    images = []
    for op in ops:
        require(
            all(sum(x * y for x, y in zip(r, op)) == 0 for r in constraints),
            'operator preserves the whole input kernel',
        )
        image = [0] * (d + width + 1)
        for coefficient, (s, j) in zip(op, cols):
            image[j + s] += coefficient * vec[j]
        images.append(image)
    require(
        len(basis) == 4 and all(len(r) == d + width + 1 for r in basis),
        'image basis dimensions',
    )
    require(flint.fmpz_mat(images).rank() == 4, 'full rational image rank')
    require(
        flint.fmpz_mat(images + basis).rank() == 4,
        'retained basis has the full rational image span',
    )
    smith = flint.fmpz_mat(basis).snf()
    require(
        all(abs(int(smith[i, i])) == 1 for i in range(4)),
        'retained integral image is saturated',
    )
    for v in basis:
        require(
            all(sum(x * y for x, y in zip(r, v)) == 0 for r in output),
            'whole output kernel membership',
        )
    require(
        pair(basis[0], partial, start)[:2] == (0, 0),
        'first image basis line is joint zero',
    )
    require(
        any(pair(v, partial, start)[:2] != (0, 0) for v in basis[1:]),
        'useful image directions exist',
    )
    ww = weights(d + width + 1, start)
    exponents = [ceil_log2(w) for w in ww]
    weighted = [[x << e for x, e in zip(v, exponents)] for v in basis]
    diagonal = gram_diagonal(weighted)
    require(row['strict_log2_lower'] == 18133, 'retained strict lower bound')
    require(
        min(diagonal[1:]) > 4 * len(ww) * F(2) ** (2 * 18133),
        'every nonzero-pair integral image has norm strictly above 2^18133',
    )
    return {
        'operator_dimension': dim,
        'full_image_rank': 4,
        'output_kernel_rank': len(ww) - n,
        'strict_log2_lower': 18133,
    }


def replay_narrow_operators() -> dict[str, object]:
    """Certify all finite narrow-operator dimensions and two stacked failures."""
    records = []
    for n in (8, 10):
        d, start = (5 * n + 2) // 3, 12 * n // 5
        for kind in ('thue', 'zero', 'random354'):
            bits = tape(kind, start + n + d + 8)
            h, partial = heads(bits, len(bits))
            aa = matrix(h, n, d, start)
            ker = kernel(aa)
            for v in ker:
                u, vv, _ = pair(v, partial, start)
                shifted = [F(0)] + [Q**j * x for j, x in enumerate(v)]
                require(
                    pair(shifted, partial, start)[:2]
                    == (Q ** (-start) * u, Q ** (-start) * vv),
                    'q-shift preserves the original pair line',
                )
            for width in (1, 2, 3):
                output = matrix(h, n, d + width, start)
                cols = [(s, j) for s in range(width + 1) for j in range(d + 1)]
                for loss in range(min(width, 2) + 1):
                    constraints = introws(
                        [
                            [v[j] * r[j + s] for s, j in cols]
                            for r in output[: n - loss]
                            for v in ker
                        ]
                    )
                    for shift in range(min(width, loss) + 1):
                        op = [
                            Q ** (shift * j + comb(shift)) if s == shift else F(0)
                            for s, j in cols
                        ]
                        require(
                            all(
                                sum(x * y for x, y in zip(r, op)) == 0
                                for r in constraints
                            ),
                            'all available independent q-shifts are solutions',
                        )
                    upper = min(len(constraints), len(cols) - min(width, loss) - 1)
                    prime = 2147483647
                    rank = flint.nmod_mat(
                        [[x % prime for x in r] for r in constraints], prime
                    ).rank()
                    require(
                        rank == upper,
                        'modular rank reaches the proved rational upper bound',
                    )
                    dimension = len(cols) - rank
                    expected = min(width, loss) + 1
                    if width == 3:
                        expected = (4, 11, 18)[loss] if n == 8 else (1, 2, 8)[loss]
                    require(dimension == expected, 'complete finite operator dimension')
                    records.append((n, kind, width, loss, dimension))
    require(len(records) == 48, 'complete narrow-operator finite grid')
    # Exact first failure of freezing the tape-aware recurrence at t=0.
    for n, d, start in ((6, 10, 14), (8, 14, 19)):
        bits = thue(start + n + d + 5)
        h, _ = heads(bits, len(bits))
        require(
            all(
                h[k + 2]
                == (Z0 + Z1) * R ** bits[k + 2] * h[k + 1]
                - Z0 * Z1 * R ** (bits[k + 1] + bits[k + 2]) * h[k]
                for k in range(start, start + n + d)
            ),
            'actual numerator recurrence',
        )
        aa, output = matrix(h, n, d, start), matrix(h, n, d + 2, start)
        adjoint = [[F(0)] * (d + 1) for _ in range(d + 3)]
        for j in range(d + 1):
            adjoint[j][j] = Z0 * Z1 * R ** (bits[start + j + 1] + bits[start + j + 2])
            adjoint[j + 1][j] = -(Z0 + Z1) * R ** bits[start + j + 2]
            adjoint[j + 2][j] = F(1)
        ar = [
            [sum(r[i] * adjoint[i][j] for i in range(d + 3)) for j in range(d + 1)]
            for r in output
        ]
        require(not any(ar[0]), 'frozen adjoint cancels the base row')
        require(
            len(kernel(aa + ar)) == 0,
            'requiring every row leaves no nonzero stacked repair',
        )
    return {'operator_cases': records, 'empty_stacked_repairs': 2}


def operator_product(q: F, ell: int) -> list[F]:
    """Expand the dyadic product in the dilation operator, retaining every coefficient."""
    coeffs = [F(1)]
    for j in range(ell):
        shift = 1 << j
        out = coeffs + [F(0)] * shift
        for k, coefficient in enumerate(coeffs):
            out[k + shift] -= coefficient * q ** (shift * k + comb(shift))
        coeffs = out
    return coeffs


def evaluate(coeffs: list[F], z: F) -> F:
    """Evaluate a rational polynomial by Horner iteration."""
    value = F(0)
    for coefficient in reversed(coeffs):
        value = value * z + coefficient
    return value


def theta(length: int, q: F, z: F) -> F:
    """Evaluate the complete finite theta sum."""
    return sum(q ** comb(k) * z**k for k in range(length))


def decimated(length: int, z: F) -> F:
    """Evaluate both parity parts with their original coefficients."""
    ell = length.bit_length() - 1
    return (
        (1 + R) / 2 * theta(length, Q**4, R * Q * z * z)
        + (1 - R) / 2 * evaluate(operator_product(Q**4, ell), R * Q * z * z)
        + R * z * theta(length, Q**4, R * Q**3 * z * z)
    )


def replay_dyadic() -> dict[str, object]:
    """Check compression and the full original truncation bill."""
    margins = []
    for ell in range(1, 7):
        length = 1 << ell
        bits = thue(2 * length + 2)
        h, partial = heads(bits, len(bits))
        coeffs = operator_product(Q, ell)
        require(
            coeffs == [(-1) ** bits[k] * Q ** comb(k) for k in range(length)],
            'dyadic operator product is the full weighted Thue polynomial',
        )
        value = C0 * decimated(length, Z0) + C1 * decimated(length, Z1)
        require(
            value == partial[2 * length], 'complete two-component dyadic decomposition'
        )
        m = 2 * length
        braw = 35 + CS * value
        den = braw.denominator
        a, b = 27 * den, int(braw * den)
        require(math.gcd(a, b) == 1, 'entire source-pair content is one')
        d3 = 8 * comb(m - 1) + 30 * (m - 1) + sum(bits[:m]) + 22
        require(den == 3**d3, 'exact odd denominator of truncation')
        val = 11 + valuation(Q ** comb(m) * h[m], 2)
        margins.append(val - max(abs(a), abs(b)).bit_length())
    require(
        margins == [1, -46, -270, -1232, -5215, -21411], 'full-price truncation margins'
    )
    actual, scalar = operator_product(Q, 2), [F(1), F(-1), -Q, Q]
    require(
        actual[:3] == scalar[:3] and actual[3] - scalar[3] == Q**3 - Q != 0,
        'first false scalar-product coefficient',
    )
    return {'source_terms': [4, 8, 16, 32, 64, 128], 'margin_floors': margins}


def replay_minor_groups() -> dict[str, object]:
    """Find exact zero subsums and compare the regrouped minors independently."""
    observations = []
    for n in range(2, 7):
        start = 12 * n // 5
        bits = thue(start + 2 * n + 2)
        cumulative = list(itertools.accumulate(bits))
        h, _ = heads(bits, len(bits))
        groups = defaultdict(int)
        for perm in itertools.permutations(range(n)):
            sign = (-1) ** sum(
                perm[i] > perm[j] for i in range(n) for j in range(i + 1, n)
            )
            product_sum = sum(t * perm[t] for t in range(n))
            ks = [start + t + perm[t] for t in range(n)]
            total_k, total_e = sum(ks), sum(cumulative[k] for k in ks)
            for mask in range(1 << n):
                chosen = mask.bit_count()
                ksum = sum(ks[t] for t in range(n) if mask & (1 << t))
                a = 10 * product_sum + 38 * total_k + total_e + 5 * ksum + 28 * chosen
                b = -8 * product_sum - 27 * total_k - total_e - 3 * ksum - 15 * chosen
                groups[a, b] += sign * 7**chosen * (-51) ** (n - chosen)
        minb = min(b for a, b in groups)
        expansion = (
            F(sum(c * 2**a * 3 ** (b - minb) for (a, b), c in groups.items()), 5**n)
            * F(3) ** minb
        )
        entries = matrix(h, n, n - 1, start)
        mat = flint.fmpq_mat(
            [[flint.fmpq(x.numerator, x.denominator) for x in r] for r in entries]
        )
        determinant = mat.det()
        require(
            expansion == F(int(determinant.p), int(determinant.q)) != 0,
            'full grouped S-unit expansion equals the nonzero determinant',
        )
        row = (
            n,
            sum(c != 0 for c in groups.values()),
            sum(c == 0 for c in groups.values()),
        )
        observations.append(row)
    require(
        observations[1:] == [(3, 32, 0), (4, 174, 0), (5, 958, 30), (6, 4543, 319)],
        'exact proper zero subsums in the raw minor expansion',
    )
    return {'thue_minor_groups': observations}
