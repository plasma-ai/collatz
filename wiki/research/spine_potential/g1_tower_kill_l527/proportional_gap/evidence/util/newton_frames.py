"""Rebuild one-gap lattices and test their Newton frames without stored bases."""

from __future__ import annotations

from flint import fmpq, fmpq_poly, fmpz_mat

from .core import sequence, vp
from .exact import require
from .newton_constructions import primitive
from .rectangular import clocks, hermite_basis, primitive_minor


def vq(x, p=3):
    return None if not x else vp(x.p, p) - vp(x.q, p)


def rows_of(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def coords(row, nodes):
    poly = [fmpq(c) for c in row]
    result = []
    for z in nodes:
        quotient = [fmpq(0)] * (len(poly) - 1)
        acc = poly[-1]
        for j in range(len(poly) - 2, -1, -1):
            quotient[j] = acc
            acc = poly[j] + acc * z
        result.append(acc)
        poly = quotient
    result.append(poly[0])
    reconstructed = fmpq_poly([])
    product = fmpq_poly([1])
    for j, coefficient in enumerate(result):
        reconstructed += coefficient * product
        if j < len(nodes):
            product *= fmpq_poly([-nodes[j], 1])
    require(reconstructed == fmpq_poly(row), 'Newton reconstruction')
    return result


def lattice(n):
    windows = {tuple(range(s, s + n)) for s in range(n + 1)}
    windows |= {
        tuple(range(u)) + tuple(range(v, v + n - u))
        for u in range(1, n)
        for v in range(u, n + u + 1)
    }
    require(len(windows) == n * n + 1, 'one-gap generator domain')
    aa, bb = sequence(3, 1, 10, 22 * n + 20)
    lower = clocks(n)
    kk = lower(tuple(range(n, 2 * n)))
    rows = [
        [c << (kk - lower(jj)) for c in primitive_minor(aa, bb, n, jj)]
        for jj in sorted(windows)
    ]
    return fmpz_mat(hermite_basis(rows))


def run(n):
    hh = lattice(n)
    require(hh.rank() == n + 1, 'one-gap full rank')
    basis = rows_of(hh)
    eps = [min(vp(row[j], 3) for row in basis if row[j]) for j in range(n + 1)]
    require(eps == [vp(hh[j, j], 3) for j in range(n + 1)], 'local diagonal closure')
    reduced, transform = hh.lll(transform=True)
    require(
        transform * hh == reduced and abs(int(transform.det())) == 1,
        'exact Newton LLL transformation',
    )
    rows = rows_of(reduced)
    aa, bb = sequence(3, 1, 10, 10 * n)
    nodes = [-bb[10 * j] / aa[10 * j] for j in range(n)]
    values = [coords(row, nodes) for row in rows]
    orders = [min(vq(row[j]) for row in values if row[j]) for j in range(n + 1)]
    predicted = [
        eps[d]
        if d in (0, n)
        else min(eps[k] + (k - d) * vq(nodes[d]) for k in range(d, n + 1))
        for d in range(n + 1)
    ]
    require(orders == predicted, 'correct Newton-coordinate minimum formula')
    confluent = [fmpq(0)] + nodes[:-1]
    frame = []
    product = fmpq_poly([1])
    for d in range(n + 1):
        row = product * 3 ** eps[d]
        require(all(c.q == 1 for c in row), 'confluent integer coefficients')
        integers = [int(row[j]) for j in range(n + 1)]
        require(
            all(integers[j] % 3 ** eps[j] == 0 for j in range(n + 1)),
            'confluent diagonal-lattice inclusion',
        )
        frame.append(integers)
        if d < n:
            product *= fmpq_poly([-confluent[d], 1])
    frame = fmpz_mat(frame)
    diagonal = fmpz_mat(
        [[3 ** eps[i] if i == j else 0 for j in range(n + 1)] for i in range(n + 1)]
    )
    require(frame.hnf() == diagonal, 'confluent frame is the whole diagonal lattice')
    beta = [
        [c / 3 ** eps[d] for d, c in enumerate(coords(row, confluent))] for row in basis
    ]
    require(all(c.q == 1 for row in beta for c in row), 'integral frame coordinates')
    require(
        fmpz_mat([[int(c) for c in row] for row in beta]) * frame == hh,
        'confluent reconstruction of actual original-bank lattice',
    )
    return eps, orders


def controls():
    for a, eta, depth, gap in ((3, -1, 2, 1), (5, 1, 2, 3)):
        multiplier = fmpq(a**depth, 2 ** (depth + gap))
        aa, bb = [fmpq(2**depth)], [fmpq(0)]
        for _ in range(40):
            aa.append(multiplier * aa[-1])
            bb.append(multiplier * bb[-1] + fmpq(eta * (2**gap - 1), 2**gap))
        require(all(x + y == 2**depth for x, y in zip(aa, bb)), 'constant cyclic bank')
        sigma = [-y / x for x, y in zip(aa, bb)]
        require(
            all(z == 1 - multiplier ** (-j) for j, z in enumerate(sigma)),
            'distinct cyclic Newton nodes',
        )
        require(len(set(sigma)) == len(sigma), 'cycle nodes do not coincide')
        require((2**depth - eta) % (a - 2) == 0, 'positive integer cyclic chart')
        for n in (2, 4, 6, 8):
            poly = fmpq_poly([1])
            for j in range(n):
                poly *= fmpq_poly([-sigma[j], 1])
            coefficients = primitive(poly)
            val = abs(sum(coefficients))
            require(
                val == 2 ** ((depth + gap) * n * (n - 1) // 2), 'cyclic product value'
            )
            require(sum(map(abs, coefficients)) >= val, 'cyclic product cannot escape')
