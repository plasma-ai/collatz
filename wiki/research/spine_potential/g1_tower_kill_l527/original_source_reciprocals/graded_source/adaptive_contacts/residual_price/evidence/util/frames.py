"""Fraction-free minimal-degree frames, their determinant and complete capped-image comparison.

Exact integer/rational checks; guards remain active under Python -O.
"""

from fractions import Fraction as Q
from math import gcd, prod
from flint import fmpz_mat
from .exact import source, cols_of, matrix, Acoef, powers, v2, contact_image, odd_sat
from .boundary import analyze


def degree(row):
    return max((h for pol in row for h, a in enumerate(pol) if a))


def trim(pol):
    while len(pol) > 1 and (not pol[-1]):
        pol.pop()
    return pol


def mix(a, b, c, d):
    return [
        trim(
            [
                c * (x[h] if h < len(x) else 0) - d * (y[h] if h < len(y) else 0)
                for h in range(max(len(x), len(y)))
            ]
        )
        for x, y in zip(a, b)
    ]


def image(row, p):
    D = degree(row)
    return [
        (-1) ** j * sum((a * 2**h * p ** (D - h) for h, a in enumerate(pol)))
        for j, pol in enumerate(row)
    ]


def frame(c, N, p=3, C=None):
    m = 5
    P = powers(c, N)
    rows = [[[int(i == j)] for j in range(m)] for i in range(m)]
    delta = 1
    steps = []
    for n in range(N):
        discrepancy = [
            sum(
                (
                    a * P[j][n - h]
                    for j, pol in enumerate(row)
                    for h, a in enumerate(pol)
                    if h <= n
                )
            )
            for row in rows
        ]
        degrees = list(map(degree, rows))
        available = [i for i, v in enumerate(discrepancy) if v]
        if not available:
            raise ArithmeticError('Failed exact obligation: available')
        pivot = min(available, key=lambda i: (degrees[i], i))
        old = rows
        oldimage = [image(row, p) for row in old]
        new = []
        gs = []
        for i in range(m):
            if i == pivot:
                row = [[0] + pol for pol in old[i]]
                new.append(row)
                continue
            row = mix(old[i], old[pivot], discrepancy[pivot], discrepancy[i])
            g = gcd(*(a for pol in row for a in pol))
            if not g > 0:
                raise ArithmeticError('Failed exact obligation: g > 0')
            row = [[a // g for a in pol] for pol in row]
            gs.append(g)
            new.append(row)
            if not degree(row) == degrees[i]:
                raise ArithmeticError(
                    'Failed exact obligation: degree(row) == degrees[i]'
                )
            expected = [
                Q(
                    discrepancy[pivot] * oldimage[i][j]
                    - discrepancy[i]
                    * Q(p) ** (degrees[i] - degrees[pivot])
                    * oldimage[pivot][j],
                    g,
                )
                for j in range(m)
            ]
            if not expected == image(row, p):
                raise ArithmeticError(
                    'Failed exact obligation: expected == image(row, p)'
                )
        rows = new
        if not degree(rows[pivot]) == degrees[pivot] + 1:
            raise ArithmeticError(
                'Failed exact obligation: degree(rows[pivot]) == degrees[pivot] + 1'
            )
        if not image(rows[pivot], p) == [2 * a for a in oldimage[pivot]]:
            raise ArithmeticError(
                'Failed exact obligation: image(rows[pivot], p) == [2 * a for a in oldimage[pivot]]'
            )
        delta = Q(delta * discrepancy[pivot] ** (m - 1), prod(gs))
        if not delta.denominator == 1:
            raise ArithmeticError('Failed exact obligation: delta.denominator == 1')
        delta = int(delta)
        if not sum(map(degree, rows)) == n + 1:
            raise ArithmeticError(
                'Failed exact obligation: sum(map(degree, rows)) == n + 1'
            )
        images = [image(row, p) for row in rows]
        if not int(fmpz_mat(images).det()) == 2 ** (n + 1) * delta:
            raise ArithmeticError(
                'Failed exact obligation: int(fmpz_mat(images).det()) == 2 ** (n + 1) * delta'
            )
        for row in rows:
            for k in range(n + 1):
                if (
                    not sum(
                        (
                            a * P[j][k - h]
                            for j, pol in enumerate(row)
                            for h, a in enumerate(pol)
                            if h <= k
                        )
                    )
                    == 0
                ):
                    raise ArithmeticError(
                        'Failed exact obligation: sum((a * P[j][k - h] for j, pol in enumerate(row) for h, a in enumerate(pol) if h <= k)) == 0'
                    )
        steps.append(
            dict(
                n=n + 1,
                pivot=pivot,
                discrepancy=discrepancy,
                divisors=gs,
                frame_determinant_coefficient=delta,
                row_degrees=list(map(degree, rows)),
            )
        )
    images = [image(row, p) for row in rows]
    out = dict(
        N=N,
        p=p,
        C=C,
        row_degrees=list(map(degree, rows)),
        determinant_coefficient=delta,
        determinant_valuation=N + v2(delta),
        original_images=images,
        coefficient_rows=rows,
        pivots=steps,
    )
    if C is not None:
        values = [sum((a * C**j for j, a in enumerate(row))) for row in images]
        if not (any(values) and all((v % 2**N == 0 for v in values))):
            raise ArithmeticError(
                'Failed exact obligation: any(values) and all((v % 2 ** N == 0 for v in values))'
            )
        W = v2(gcd(*values))
        metrics = []
        for i, (row, val) in enumerate(zip(images, values)):
            g = gcd(*row)
            norm = sum((abs(a) * abs(C) ** j for j, a in enumerate(row)))
            oddg = g // (g & -g)
            if val:
                if not norm >= 2**W * oddg:
                    raise ArithmeticError(
                        'Failed exact obligation: norm >= 2 ** W * oddg'
                    )
            metrics.append(
                dict(
                    row=i,
                    degree=degree(rows[i]),
                    value=val,
                    norm=norm,
                    full_content=g,
                    primitive_uniform_V=W - v2(g),
                    primitive_norm=norm // g,
                )
            )
        out.update(uniform_value_conductor=W, priced_images=metrics)
        if C > 0:
            D = max(map(degree, rows))
            cols = cols_of([D] * 5)
            lifts = [
                [row[j][h] if h < len(row[j]) else 0 for j, h in cols] for row in rows
            ]
            clear = lambda v: [
                (-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))
            ]
            B = [clear(v) for v in lifts]
            M = matrix(P, cols, N)
            section = analyze('complete-frame-image', C, B, lifts, cols, M, clear)
            full, _, _, _ = contact_image(c, [D] * 5, N, p)
            frame_sat = odd_sat(B)
            full_sat = odd_sat(full)
            frame_index = v2(int(fmpz_mat(frame_sat).det()))
            full_index = v2(int(fmpz_mat(full_sat).det()))
            full_W = v2(
                gcd(*(sum((a * C**j for j, a in enumerate(row))) for row in full_sat))
            )
            if not frame_index >= full_index:
                raise ArithmeticError(
                    'Failed exact obligation: frame_index >= full_index'
                )
            out.update(
                complete_frame_section=section,
                full_cap_binary_index=full_index,
                full_cap_W=full_W,
                missing_binary_saturation_bits=frame_index - full_index,
                equal_full_cap_image=frame_sat == full_sat,
            )
    return out
