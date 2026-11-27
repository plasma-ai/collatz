"""Short general quadratic images, with fixed-source zeros kept visible."""

import importlib.util
import json
from pathlib import Path
from flint import fmpz_mat

from . import division as m


def bound(j):
    return 6 * (j + 1) * (j + 2) ** 2 * (4 * j + 5) * (12 * j * (j + 1) + 1) ** 2


def inspect(word, j, p=243, q=128, endpoints=None):
    d, k = j + 1, 2 * j
    basis, monos, _ = m.full_basis(word, d)
    contact = m.qd.efficient_contacts(word, basis, monos, k)
    kernel = m.qd.kernel(contact)
    candidates = []
    for effective in kernel.tolist():
        row = [
            sum(int(a) * int(basis[i, h]) for i, a in enumerate(effective))
            for h in range(basis.ncols())
        ]
        tr = m.qd.triple(row, monos, word, d)
        original_height = sum(abs(a) for poly in tr for a in poly)
        multiplicity = 0
        while all(m.eval_numerator(poly, p, q) == 0 for poly in tr):
            old = sum(abs(a) for poly in tr for a in poly)
            tr = tuple(m.divide(poly, p, q) for poly in tr)
            m.s.need(
                (p - q) * sum(abs(a) for poly in tr for a in poly) <= old,
                'l1 contraction with exact divisor',
            )
            multiplicity += 1
            m.s.need(multiplicity <= 2 * d, 'finite universal-factor removal')
        row = m.reconstruct(tr, word, d, monos)
        norm = sum(map(abs, row))
        m.s.need(
            norm <= (4 * d + 1) * original_height, 'one final integral reconstruction'
        )
        candidates.append((norm, row, multiplicity, tr))
    norm, row, multiplicity, tr = min(candidates, key=lambda item: item[0])
    m.s.need(norm <= bound(j), 'finite row within proved existential ceiling')
    all_contacts, _ = m.qd.contact(word, d, 2, k)
    m.s.need(not any(all_contacts * fmpz_mat([[x] for x in row])), 'preserved contacts')
    R = p - q
    if endpoints is None:
        endpoints = m.qd.native(word)
    m.s.need(
        all(
            q * endpoints[i + 1] == p * endpoints[i] + R * bit
            for i, bit in enumerate(word)
        ),
        'one positive integer and every endpoint',
    )
    value = sum(a * endpoints[i] * endpoints[h] for a, (i, h) in zip(row, monos))
    source = m.qd.source_matrix(word, d, monos, p, q, R)
    image = [int(x) for x in (fmpz_mat([row]) * source.transpose()).tolist()[0]]
    m.s.need(any(image), 'nonzero source polynomial')
    m.s.need(value % q**k == 0, 'actual source contact precision')
    m.s.need(
        sum(a * endpoints[0] ** i for i, a in enumerate(image)) == q ** (2 * d) * value,
        'full quadratic source substitution',
    )
    return dict(
        J=j,
        p=p,
        q=q,
        word=word,
        coefficient_norm=norm,
        proved_norm_bound=str(bound(j)),
        universal_factors_removed=multiplicity,
        source=str(endpoints[0]),
        endpoints=[str(y) for y in endpoints],
        quadratic=row,
        source_polynomial=[str(a) for a in image],
        useful=value != 0,
        source_value=str(value),
    )
