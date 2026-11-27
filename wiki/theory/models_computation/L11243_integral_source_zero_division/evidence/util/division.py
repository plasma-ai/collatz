"""Exact division of a universally source-zero formal quadratic.

All checks are integer identities.  No fixture is an infinite native source.
"""

import importlib.util
import json
import math
from pathlib import Path
from flint import fmpz_mat

SCHUR = (
    Path(__file__).resolve().parents[3]
    / 'L11242_lift_index_and_useful_quotient/evidence/util/schur.py'
)
spec = importlib.util.spec_from_file_location('source_schur', SCHUR)
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
qd = s.qd


def full_basis(e, d):
    red, monos, labels = qd.reduced_generators(e, d)
    lookup = {m: i for i, m in enumerate(monos)}
    rows = [list(map(int, row)) for row in red.tolist()[: d - 1]]
    for k in range(2 * d + 1):
        row = [0] * len(monos)
        row[lookup[(k // 2, (k + 1) // 2)]] = 1
        rows.append(row)
    return fmpz_mat(rows), monos, labels[: d - 1]


def reconstruct(triple, e, d, monos):
    a, b, c = triple
    lookup = {m: i for i, m in enumerate(monos)}
    row = [0] * len(monos)
    for k in range(2 * d + 1):
        row[lookup[(k // 2, (k + 1) // 2)]] = a[2 * d - k]
    ca, cb, cc = qd.triple(row, monos, e, d)
    s.need(ca == a, 'canonical A')
    residual_b = [x - y for x, y in zip(b, cb)]
    reduced, _, labels = qd.reduced_generators(e, d)
    for i, (_, k) in enumerate(labels[: d - 1]):
        w = residual_b[d + k]
        row = [x + w * int(reduced[i, h]) for h, x in enumerate(row)]
    s.need(qd.triple(row, monos, e, d) == triple, 'integral formal reconstruction')
    return row


def eval_numerator(poly, p=243, q=128):
    degree = len(poly) - 1
    return sum(a * q**k * p ** (degree - k) for k, a in enumerate(poly))


def divide(poly, p=243, q=128):
    work = list(poly)
    out = [0] * len(poly)
    for k in range(len(poly) - 1, 0, -1):
        s.need(work[k] % p == 0, 'Gauss integral quotient')
        out[k - 1] = -work[k] // p
        work[k] += p * out[k - 1]
        work[k - 1] -= q * out[k - 1]
    s.need(not any(work), 'exact factor division')
    return out


def inspect(word, j, keep=False):
    d, k = j + 1, 2 * j
    basis, monos, _ = full_basis(word, d)
    contacts = qd.efficient_contacts(word, basis, monos, k)
    kernel = qd.kernel(contacts)
    source = qd.source_matrix(word, d, monos)
    images = kernel * basis * source.transpose()
    zero = qd.kernel(images.transpose()) * kernel * basis
    s.need(zero.nrows() == j, 'universal source-zero rank')
    original_coefficients = qd.line_coeffs(word, d, 2, monos)
    ys = qd.native(word)
    original = 36 * ((ys[0] + 9) // 115) - 5
    checked = []
    for old in zero.tolist():
        old = list(map(int, old))
        tr = qd.triple(old, monos, word, d)
        original_sq = sum(a * a for poly in tr for a in poly)
        s.need(original_sq > 0, 'nonzero formal row')
        multiplicity = 0
        while all(eval_numerator(poly) == 0 for poly in tr):
            previous_sq = sum(a * a for poly in tr for a in poly)
            tr = tuple(divide(poly) for poly in tr)
            # qd.triple returns a tuple as well.
            new = reconstruct(tr, word, d, monos)
            new_sq = sum(a * a for poly in tr for a in poly)
            s.need(115**2 * new_sq <= previous_sq, 'Parseval contraction')
            jet, _ = qd.contact(word, d, 2, k)
            s.need(
                jet * fmpz_mat([[x] for x in new]) == fmpz_mat(k, 1),
                'all contacts retained',
            )
            multiplicity += 1
            s.need(multiplicity <= 2 * d, 'finite division')
        new = reconstruct(tr, word, d, monos)
        value = sum(a * ys[i] * ys[h] for a, (i, h) in zip(new, monos))
        s.need(value % 128**k == 0, 'native endpoint divisibility')
        coefficients = [
            sum(a * b for a, b in zip(new, line)) for line in original_coefficients
        ]
        content = math.gcd(*coefficients)
        s.need(content > 0, 'nonzero original polynomial after division')
        primitive = [a // content for a in coefficients]
        primitive_value = sum(a * original**i for i, a in enumerate(primitive))
        s.need(
            content * primitive_value == (36 * 128**d) ** 2 * value,
            'whole primitive original polynomial',
        )
        valuation_content = (content & -content).bit_length() - 1
        precision = 7 * (k + 2 * d) + 4 - valuation_content
        if primitive_value:
            absolute = abs(primitive_value)
            s.need(
                (absolute & -absolute).bit_length() - 1 >= precision,
                'primitive quadratic precision',
            )
        leading = sum(
            a * 243 ** (i + h) * 128 ** (2 * d - i - h) for a, (i, h) in zip(new, monos)
        )
        item = dict(
            multiplicity=multiplicity,
            old_l1=sum(map(abs, old)),
            new_l1=sum(map(abs, new)),
            old_triple_l2_squared=str(original_sq),
            new_triple_l2_squared=str(sum(a * a for poly in tr for a in poly)),
            leading_cancelled=leading == 0,
            native_useful=value != 0,
            original_content=str(content),
            primitive_polynomial=[str(a) for a in primitive],
            primitive_value=str(primitive_value),
            primitive_precision=precision,
        )
        if keep:
            item.update(
                old=old,
                divided=new,
                divided_triple=tr,
                source=str(ys[0]),
                endpoint_value=str(value),
            )
        checked.append(item)
    return dict(J=j, word=word, rows=checked)
