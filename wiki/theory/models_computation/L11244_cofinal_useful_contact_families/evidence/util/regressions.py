"""Exact finite rank, boundary, primitive-content and recurrence regressions."""

import itertools
import json
import math
from pathlib import Path

from flint import fmpq_poly, fmpz_mat

from . import families as f

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def census():
    counts, nonunit = [], []
    for j in (1, 2, 3, 4):
        normal = torsion = 0
        for word in itertools.product((0, 1), repeat=3 * j):
            if not any(word[: j + 1]):
                continue
            c, _, _, _, _, h = f.matrices(list(word), j)
            delta = abs(int(h.det()))
            if not delta:
                continue
            normal += 1
            index, scalar = f.image_invariants(c)
            torsion += scalar > 1
            residue = index
            while math.gcd(residue, delta) > 1:
                residue //= math.gcd(residue, delta)
            f.need(residue == 1, 'prime support of entire image index')
            height = (2 * j - 1).bit_length()
            f.need(
                delta ** (height + 1) % scalar == 0, 'balanced-product scalar divisor'
            )
        counts.append(normal)
        nonunit.append(torsion)
    return counts, nonunit


def boundary_words():
    cases = json.loads((ASSETS / 'boundary_words.json').read_text())
    normal = 0
    for case in cases:
        j, e = case['J'], case['word']
        d, k = j + 1, 2 * j
        _, _, _, monos, linear, h = f.matrices(e, j)
        lookup = {m: i for i, m in enumerate(monos)}
        rows, triples, chosen = [], [], []
        rank = 0
        for a in linear:
            for i in range(d + 1):
                unit = [int(i == j) for j in range(d + 1)]
                row = f.multiply(a, unit, lookup)
                shift = f.multiply(a[1:] + [0], unit, lookup)
                old, new = (
                    f.qd.triple(row, monos, e, d),
                    f.qd.triple(shift, monos, e, d),
                )
                f.need(
                    all(
                        not x[-1] and [0] + list(x[:-1]) == list(y)
                        for x, y in zip(old, new)
                    ),
                    'integral boundary multiplication',
                )
                f.need(f.norm(shift) <= 4 * f.norm(row), 'boundary multiplication norm')
                triple = sum((list(x) for x in old), [])
                new_rank = fmpz_mat(triples + [triple]).rank()
                if new_rank > rank:
                    rows.append(row)
                    triples.append(triple)
                    chosen.append(shift)
                    rank = new_rank
        f.need(rank == 3 * d - 3, 'full formal boundary dimension')
        if h.det():
            normal += 1
            basis = fmpz_mat(rows)
            kernel = f.qd.kernel(f.qd.efficient_contacts(e, basis, monos, k))
            full, _, _ = f.division.full_basis(e, d)
            contacts = f.qd.efficient_contacts(e, full, monos, k)
            kk = f.qd.kernel(contacts)
            source = f.qd.source_matrix(e, d, monos)
            zeros = (
                f.qd.kernel((kk * full * source.transpose()).transpose()) * kk * full
            )
            divided = []
            for row in zeros.tolist():
                triple = f.qd.triple(row, monos, e, d)
                divided.append(
                    f.division.reconstruct(
                        tuple(f.division.divide(poly) for poly in triple), e, d, monos
                    )
                )
            both = [
                sum((list(x) for x in f.qd.triple(row, monos, e, d)), [])
                for row in (kernel * basis).tolist() + divided
            ]
            f.need(
                kernel.nrows() == j and fmpz_mat(both).rank() == j,
                'entire rational divided contact space equals boundary contact space',
            )
    return len(cases), normal


def profile(e, p):
    c, old_poly = [1], [1]
    order, delay, previous = 0, 1, 1
    orders = []
    for n, value in enumerate(e):
        discrepancy = (
            value + sum(c[i] * e[n - i] for i in range(1, min(order, len(c) - 1) + 1))
        ) % p
        if discrepancy:
            saved = c[:]
            factor = discrepancy * pow(previous, -1, p) % p
            c += [0] * max(0, len(old_poly) + delay - len(c))
            for i, a in enumerate(old_poly):
                c[i + delay] = (c[i + delay] - factor * a) % p
            if 2 * order <= n:
                order, old_poly, previous, delay = n + 1 - order, saved, discrepancy, 1
            else:
                delay += 1
        else:
            delay += 1
        for r in range(order, n + 1):
            f.need(
                (
                    e[r]
                    + sum(
                        (c[i] if i < len(c) else 0) * e[r - i]
                        for i in range(1, order + 1)
                    )
                )
                % p
                == 0,
                'complete finite-field recurrence',
            )
        orders.append(order)
    return orders


def field_jumps():
    counts = []
    for p in (2, 3):
        count = 0
        for e in itertools.product((0, 1), repeat=10):
            old = 0
            for order in profile(e, p):
                if order > old and 2 * order - 1 <= len(e):
                    h = fmpz_mat(
                        [[e[i + j] for j in range(order)] for i in range(order)]
                    )
                    f.need(int(h.det()) % p != 0, 'normal block at a field jump')
                    count += 1
                old = order
        counts.append(count)
    return counts


def periodic_tests():
    cases = json.loads((ASSETS / 'periodic_indices.json').read_text())
    for case in cases:
        j, per = case['J'], case['period']
        d, k = j + 1, 2 * j - 1
        e = [per[i % len(per)] for i in range(3 * j + 1)]
        c, _, _, _, _, h = f.matrices(e, j)
        f.need(str(h.det()) == case['hankel_det'], 'periodic Hankel witness')
        f.need(
            f.image_invariants(c) == (int(case['index']), int(case['scalar'])),
            'periodic entire image and scalar',
        )
        f.need(all(e[d + i] == e[i] for i in range(k)), 'periodic linear contacts')
        ys = f.qd.native(e)
        value = ys[d] - ys[0]
        f.need(value > 0 and value % 128**k == 0, 'positive periodic linear repair')
        lines = f.qd.line_coeffs(e, d, 1, [(i,) for i in range(d + 1)])
        pc = [line[d] - line[0] for line in lines]
        n = (36 * ys[0] - 251) // 115
        content = math.gcd(*pc)
        primitive = [x // content for x in pc]
        pv = sum(a * n**i for i, a in enumerate(primitive))
        precision = 7 * (k + d) + 2 - f.qd.alg.valuation(content)
        f.need(content * pv == 36 * 128**d * value, 'periodic original identity')
        f.need(
            precision <= 0 or pv % (1 << precision) == 0, 'periodic primitive precision'
        )
        odd = content >> f.qd.alg.valuation(content)
        f.need(
            9 * (ys[0] + 1) * (128**d + 243**d) >= 128 ** (k + d) * odd,
            'finite periodic original does not pass the payer',
        )
    return len(cases)


def failures():
    c, _, _, _, _, h = f.matrices([0, 1, 1, 0, 1, 0], 2)
    f.need(
        c.tolist() == [[1, -1, 1], [2, 0, -2], [1, 0, 3]] and h.det() == -2,
        'scalar counterexample matrix',
    )
    f.need(
        f.image_invariants(c) == (8, 8), 'squared Hankel denominator is insufficient'
    )
    e = list(map(int, '0010001010'))
    c, _, _, _, _, h = f.matrices(e, 3, 6)
    f.need(
        bool(h.det()) and c.rank() == 5 and any(e[i + 4] != e[i] for i in range(6)),
        'extra-contact rank and continuation shortcuts fail',
    )

    case = json.loads((ASSETS / 'nonrefund.json').read_text())
    j, e, row = case['J'], case['word'], case['quadratic']
    _, _, _, monos, _, _ = f.matrices(e, j)
    f.need(
        not any(f.qd.efficient_contacts(e, fmpz_mat([row]), monos, 2 * j - 1)),
        'nonrefund row contact',
    )
    ys = f.endpoints(e, case['source'], 243, 128)
    value = sum(a * ys[i] * ys[h] for a, (i, h) in zip(row, monos))
    lines = f.qd.line_coeffs(e, j + 1, 2, monos)
    pc = [sum(a * b for a, b in zip(row, line)) for line in lines]
    content = math.gcd(*pc)
    primitive = [x // content for x in pc]
    n = int(case['original'])
    pv = sum(a * n**i for i, a in enumerate(primitive))
    f.need(
        value != 0 and content == int(case['content']) and content % 25 != 0,
        'actual odd scalar not refunded',
    )
    f.need(
        list(map(str, primitive)) == case['primitive']
        and str(pv) == case['primitive_value'],
        'retained nonrefund polynomial and value',
    )
    f.need(
        content * pv == (36 * 128 ** (j + 1)) ** 2 * value
        and 115 * n == 36 * ys[0] - 251,
        'nonrefund at unchanged original',
    )

    square = json.loads((ASSETS / 'fixed_square.json').read_text())
    e, j = square['word'], square['J']
    _, _, _, monos, _, _ = f.matrices(e, j)
    qrow, trow = square['Q'], square['T']
    f.need(
        not any(f.qd.efficient_contacts(e, fmpz_mat([qrow]), monos, 2 * j)),
        'fixed-square corrected contact',
    )
    lines = f.qd.line_coeffs(e, j + 1, 2, monos)
    polys = [
        [sum(a * b for a, b in zip(row, line)) for line in lines]
        for row in (qrow, trow)
    ]
    contents = [math.gcd(*poly) for poly in polys]
    f.need(polys[0] == [128**6 * x for x in polys[1]], 'fixed source image scalar')
    f.need(
        [x // contents[0] for x in polys[0]] == [x // contents[1] for x in polys[1]],
        'whole primitive polynomial refunds added contact',
    )

    # The old K=2J divided space has a positive common zero at this ratio.
    e, d, k, p, q = [1, 0, 1, 1], 2, 2, 3, 2
    basis, monos, _ = f.division.full_basis(e, d)
    ker = f.qd.kernel(f.qd.efficient_contacts(e, basis, monos, k))
    source = f.qd.source_matrix(e, d, monos, p, q, p - q)
    zeros = f.qd.kernel((ker * basis * source.transpose()).transpose()) * ker * basis
    gcd = fmpq_poly([])
    for row in zeros.tolist():
        triple = f.qd.triple(row, monos, e, d)
        divided = f.division.reconstruct(
            tuple(f.division.divide(poly, p, q) for poly in triple), e, d, monos
        )
        image = fmpz_mat([divided]) * source.transpose()
        gcd = gcd.gcd(fmpq_poly(list(map(int, image.tolist()[0]))))
    f.need(
        3 * gcd == fmpq_poly([-1, -2, 3]),
        'positive common root of old two-contact family',
    )
    f.endpoints(e, 1, p, q)
