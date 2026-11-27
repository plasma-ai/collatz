"""Finite shift-index and support tests; no height theorem is inferred."""

from __future__ import annotations

import contextlib
import io
import math

from model import (
    P,
    Pricer,
    fmpz_mat,
    l1,
    paid,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    word_bits,
)
from core import require, words
from coefficients import system
from flint import nmod_mat
import eliminate as el


def shift_indices():
    n = 8
    for name in ("tm", "struct"):
        bits = word_bits(n) if name == "struct" else words(n, name, seed=1)
        ph = phi_bits(n, bits)
        previous = []
        heights = {}
        for t in range(13):
            with contextlib.redirect_stdout(io.StringIO()):
                _, rows = el.eliminate(n, bits, t)
            coordinates, _ = system(n, ph, t)

            def matrix(rs):
                return fmpz_mat(
                    [[int(row[k][e]) for k, e in coordinates] for row in rs]
                )

            if previous:
                generators = previous + [
                    [p * P([0, 1]) for p in row] for row in previous
                ]
                smith = matrix(generators).snf()
                diagonal = [
                    abs(int(smith[i, i]))
                    for i in range(min(smith.nrows(), smith.ncols()))
                    if smith[i, i]
                ]
                if name == "tm" and t >= 2 or name == "struct" and t >= 4:
                    require(
                        len(diagonal) == len(rows), "shift span has full rational rank"
                    )
                    expected = 5 if name == "struct" and t == 4 else 1
                    require(
                        math.prod(diagonal) == expected, "exact shift sublattice index"
                    )
            heights[t] = max(l1(row) for row in rows)
            previous = rows
        require(
            heights[8] < heights[2] if name == "tm" else heights[12] < heights[5],
            "height improvement on an index-one interval",
        )


def support_widths():
    n, t = 8, 8
    bits = words(n, "tm")
    ph = phi_bits(n, bits)
    coords, equations = system(n, ph, t)
    matrix = nmod_mat(len(equations), len(coords), 2**61 - 1)
    for i, row in enumerate(equations.values()):
        while row:
            bit = row & -row
            matrix[i, bit.bit_length() - 1] = 1
            row -= bit
    require(len(coords) - matrix.rank() == 79, "full modular kernel dimension")
    with contextlib.redirect_stdout(io.StringIO()):
        _, full = el.eliminate(n, bits, t)
    require(len(full) == 79, "matching saturated full-kernel dimension")
    for width in (9, 10, 11):
        for start in range(2 * n + 2 - width):
            ids = [j for j, (k, _) in enumerate(coords) if start <= k < start + width]
            restricted = nmod_mat(
                [[matrix[i, j] for j in ids] for i in range(matrix.nrows())], 2**61 - 1
            )
            require(
                restricted.rank() == len(ids),
                "no rational kernel on the narrow interval",
            )

    original_system = el.system
    dimensions = []
    pricer = Pricer(n, t, bits)
    for start in range(6):

        def restricted_system(nn, pp, tt):
            cc, ee = original_system(nn, pp, tt)
            ids = [j for j, (k, _) in enumerate(cc) if start <= k < start + 12]
            rr = {}
            for key, row in ee.items():
                mask = sum(((row >> old) & 1) << new for new, old in enumerate(ids))
                if mask:
                    rr[key] = mask
            return [cc[j] for j in ids], rr

        try:
            el.system = restricted_system
            with contextlib.redirect_stdout(io.StringIO()):
                _, rows = el.eliminate(n, bits, t)
        finally:
            el.system = original_system
        dimensions.append(len(rows))
        pairs = []
        for row in rows:
            require(
                window_ok(n, t, row) and poly_kernel_ok(n, ph, row),
                "wider-support literal row",
            )
            if paid(n, t, l1(row)):
                pairs.append(pricer.profile_pair(row))
        if rows:
            require(
                fmpz_mat([list(pair) for pair in pairs]).rank() == 2,
                "two fully paid original images on the wider interval",
            )
    require(dimensions == [0, 4, 11, 12, 3, 0], "six exact wider-interval dimensions")
