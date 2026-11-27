"""Test usefulness guards after exact removal of a universal zero factor."""

import importlib.util
import itertools
import json
import math
import random
from pathlib import Path
from flint import fmpz_mat, fmpq_poly

from . import division as m


def divide_images(e, j):
    d, k = j + 1, 2 * j
    if not int(
        fmpz_mat([[e[i + h] for h in range(j + 1)] for i in range(j + 1)]).det()
    ):
        return None
    basis, monos, _ = m.full_basis(e, d)
    contact = m.qd.efficient_contacts(e, basis, monos, k)
    kernel = m.qd.kernel(contact)
    source = m.qd.source_matrix(e, d, monos)
    zero = (
        m.qd.kernel((kernel * basis * source.transpose()).transpose()) * kernel * basis
    )
    rows = []
    for row in zero.tolist():
        tr = m.qd.triple(list(map(int, row)), monos, e, d)
        rows.append(m.reconstruct(tuple(m.divide(poly) for poly in tr), e, d, monos))
    images = fmpz_mat(rows) * source.transpose()
    g = fmpq_poly([])
    for row in images.tolist():
        g = g.gcd(fmpq_poly(list(map(int, row))))
    m.s.need(bool(g), 'division image does not vanish identically')
    den = math.lcm(*(int(a.denominator) for a in g.coeffs()))
    coefficients = [int(a * den) for a in g.coeffs()]
    content = math.gcd(*coefficients)
    coefficients = [x // content for x in coefficients]
    if coefficients[-1] < 0:
        coefficients = [-x for x in coefficients]
    c = coefficients
    positive = (len(c) == 2 and c[0] * c[1] < 0) or (
        len(c) == 3 and c[1] ** 2 >= 4 * c[0] * c[2] and (c[0] < 0 or c[1] < 0)
    )
    return dict(
        J=j,
        word=e,
        rank=images.rank(),
        gcd=coefficients,
        positive_real_root=positive,
        max_divided_l1=max(sum(abs(int(x)) for x in row) for row in rows),
    )


def point_zero(fixture):
    e = [0, 1, 0, 1, 1, 1, 0]
    j, d, k = 2, 3, 4
    basis, monos, _ = m.full_basis(e, d)
    contacts = m.qd.efficient_contacts(e, basis, monos, k)
    kernel = m.qd.kernel(contacts)
    ys = m.qd.native(e)
    values = fmpz_mat([[ys[i] * ys[h] for i, h in monos]])
    null = m.qd.kernel(values * basis.transpose() * kernel.transpose()) * kernel * basis
    source = m.qd.source_matrix(e, d, monos)
    for row in [fixture['quadratic']]:
        row = list(map(int, row))
        m.s.need(
            not any(contacts * m.qd.kernel(contacts).transpose()), 'contact kernel'
        )
        jet, _ = m.qd.contact(e, d, 2, k)
        m.s.need(not any(jet * fmpz_mat([[x] for x in row])), 'retained zero contact')
        image = fmpz_mat([row]) * source.transpose()
        if not any(image):
            continue
        tr = m.qd.triple(row, monos, e, d)
        m.s.need(
            any(m.eval_numerator(poly) for poly in tr), 'no universal factor remains'
        )
        m.s.need(
            sum(a * ys[i] * ys[h] for a, (i, h) in zip(row, monos)) == 0,
            'actual positive source zero',
        )
        original = 36 * ((ys[0] + 9) // 115) - 5
        original_poly = [
            sum(a * b for a, b in zip(row, line))
            for line in m.qd.line_coeffs(e, d, 2, monos)
        ]
        content = math.gcd(*original_poly)
        primitive = [a // content for a in original_poly]
        m.s.need(
            sum(a * original**i for i, a in enumerate(primitive)) == 0,
            'complete primitive zero at unchanged original',
        )
        # This row already has no universal factor: division cannot remove its actual zero.
        return dict(
            J=j,
            word=e,
            source=str(ys[0]),
            original=str(original),
            endpoints=[str(y) for y in ys],
            quadratic=row,
            contact=k,
            source_polynomial=[str(x) for x in image.tolist()[0]],
            coefficient_norm=sum(map(abs, row)),
            universal_factor_multiplicity=0,
            original_content=str(content),
            primitive_original_polynomial=[str(a) for a in primitive],
        )
    raise RuntimeError('no fixed-source-only zero')


def adjacent_product(e, j):
    d = j + 1
    first = fmpz_mat([[e[i + t] for i in range(j + 1)] for t in range(j)])
    second = fmpz_mat([[e[i + t] for i in range(j + 2)] for t in range(j + 1)])
    aa = m.qd.kernel(first)
    bb = m.qd.kernel(second)
    m.s.need(aa.nrows() == bb.nrows() == 1, 'adjacent linear ranks')
    a = [int(x) for x in aa.tolist()[0]]
    b = [int(x) for x in bb.tolist()[0]]
    m.s.need(sum(x * e[i + j] for i, x in enumerate(a)) != 0, 'first contact exact')
    a0, ashift = a + [0], [0] + a
    ell = [128 * x - 243 * y for x, y in zip(ashift, a0)]
    _, monos, _ = m.full_basis(e, d)
    lookup = {pair: i for i, pair in enumerate(monos)}

    def product(x, y):
        row = [0] * len(monos)
        for i, u in enumerate(x):
            for h, v in enumerate(y):
                row[lookup[tuple(sorted((i, h)))]] += u * v
        return row

    zero, divided = product(ell, b), product(ashift, b)
    source = m.qd.source_matrix(e, d, monos)
    m.s.need(
        not any(fmpz_mat([zero]) * source.transpose()), 'product universal source zero'
    )
    tr = m.qd.triple(zero, monos, e, d)
    m.s.need(
        tuple(m.divide(poly) for poly in tr) == m.qd.triple(divided, monos, e, d),
        'exact adjacent product division',
    )
    contacts, _ = m.qd.contact(e, d, 2, 2 * j)
    m.s.need(not any(contacts * fmpz_mat([[x] for x in zero])), 'zero product contact')
    m.s.need(
        not any(contacts * fmpz_mat([[x] for x in divided])), 'divided product contact'
    )
    source_image = [
        int(x) for x in (fmpz_mat([divided]) * source.transpose()).tolist()[0]
    ]
    image = divide_images(e, j)
    quotient, remainder = divmod(fmpq_poly(source_image), fmpq_poly(image['gcd']))
    m.s.need(not remainder, 'common image roots among adjacent affine roots')
    ys = m.qd.native(e)
    return dict(
        J=j,
        word=e,
        first_linear=a,
        next_linear=b,
        divided_image=[str(x) for x in source_image],
        common_image_gcd=image['gcd'],
        first_value=str(sum(x * y for x, y in zip(a, ys))),
        next_value=str(sum(x * y for x, y in zip(b, ys))),
    )
