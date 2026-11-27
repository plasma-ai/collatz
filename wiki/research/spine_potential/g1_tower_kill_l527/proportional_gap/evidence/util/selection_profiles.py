"""Exact finite-field source image and convolution profiles, not rational normality."""

from __future__ import annotations

from flint import nmod_mat, nmod_poly

from . import scalar_deformation as S
from .odd_descent import a_source
from .polynomial_parameter import WEIGHTS, project, tshift

PRIME = 1000000007


def require(ok, why):
    if not ok:
        raise ValueError(why)


def source_columns(h, a):
    cols = []
    for de in range(-(h // 6), h // 6 + 2):
        source = a_source(h, a, de)
        for e in range(20):
            shifted = tshift(source, e)
            f = project(shifted)
            cols.append(
                [
                    project(tshift(shifted, k)) - w * f
                    for k, w in list(WEIGHTS.items())[1:]
                ]
                + [f]
            )
    return cols


def image(checker):
    cols = [
        [nmod_poly([S.modq(c, PRIME) for c in p], PRIME) for p in col]
        for col in source_columns(12, 3)
    ]
    zero = lambda: nmod_poly([], PRIME)
    lead = lambda row: max((p.degree(), j) for j, p in enumerate(row))
    basis = [None] * 6
    for i, original in enumerate(cols):
        row = original[:]
        lift = [zero() for _ in cols]
        lift[i] = nmod_poly([1], PRIME)
        while any(row):
            degree, pos = lead(row)
            if basis[pos] is None:
                basis[pos] = (row, lift, degree)
                break
            old, oldlift, olddegree = basis[pos]
            if degree < olddegree:
                basis[pos] = (row, lift, degree)
                row, lift = old, oldlift
                old, oldlift, _ = basis[pos]
            before = lead(row)
            quotient, _ = divmod(row[pos], old[pos])
            row = [p - quotient * q if q else p for p, q in zip(row, old)]
            lift = [p - quotient * q if q else p for p, q in zip(lift, oldlift)]
            require(lead(row) < before, 'strict source-image leading decrease')
    require(all(b is not None for b in basis), 'six independent image rows')
    require(
        all(max(p.degree() for p in b[0]) == 0 for b in basis), 'constant image basis'
    )
    for output, lift, _ in basis:
        for k in range(6):
            require(
                sum((c * row[k] for c, row in zip(lift, cols) if c and row[k]), zero())
                == output[k],
                'exact large-degree polynomial lift',
            )
    require(
        [max(p.degree() for p in b[1]) for b in basis]
        == [5243, 6127, 5242, 5241, 5240, 5239],
        'finite lifted image degrees',
    )
    checker.check(
        'h12: full polynomial image over the stated prime, every lift substituted', True
    )


def run(checker, quick=False, only=None):
    cases = {6: {20: 1333, 40: 1493, 59: 1645, 60: 1652, 61: 1659, 69: 1715, 70: 1722}}
    if not quick:
        cases[12] = {119: 5742, 120: 5750, 180: 6230}
    for h, degrees in cases.items():
        if only is not None and h != only[0]:
            continue
        cols = source_columns(h, 3)
        L = 2 * h * (18 * h // 5) - h * h
        leading = nmod_mat(
            [[S.modq(col[e][L], PRIME) for col in cols] for e in range(6)], PRIME
        )
        require(leading.rank() == 6, 'full leading coefficient rank')
        for d, target in degrees.items():
            if only is not None and d != only[1]:
                continue
            mat, ds = S.blocks(cols, d, PRIME)
            require(ds == [L] * 6, 'exact six source degrees')
            require(mat.rank() == target, 'exact convolution rank')
            checker.check(f'h={h},d={d}: six-output rank {target}', True)
            if (h, d) not in ((6, 60), (12, 120)):
                del mat
                continue
            offset = 5 * (L + d + 1)
            for cutoff in (h * h, 3 * h * h // 2, 17 * h * h // 10):
                ids = list(range(offset)) + list(
                    range(offset + cutoff + 1, mat.nrows())
                )
                cut = nmod_mat(len(ids), mat.ncols(), PRIME)
                for ii, i in enumerate(ids):
                    for j in range(mat.ncols()):
                        cut[ii, j] = mat[i, j]
                wanted = len(ids) if h == 6 else 5750
                require(cut.rank() == wanted, 'exact finite degree-cut rank')
                checker.check(f'h={h},d={d},cutoff={cutoff}: cut rank {wanted}', True)
                del cut
            del mat
    if not quick and only is None:
        image(checker)
