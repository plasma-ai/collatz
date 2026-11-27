"""Exact evidence for direct original images and adaptive polynomial heads.

Checks all sixteen complete saturated first-test lattices and image ranks,
seven explicit paid independent pairs, the full-body coarse-window
counterexample, paid zero-image controls, exact head sections and image axes,
suffix repairs with one unchanged prefix, adaptive witnesses, all 2048
order-four head modules and 64 deterministic order-five modules, plus
shift-index and support-width diagnostics on the unchanged order-eight
words. Arithmetic
is integral/rational via python-flint and Fraction. No files are written.
Finite checks do not prove a uniform lift theorem or any source coverage.
Run from the repository root with uv run --no-sync python <this path>.
"""

from __future__ import annotations

import collections
import contextlib
import io
import json
import random
import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from model import (
    ASSETS,
    P,
    Pricer,
    decode,
    fmpz_mat,
    l1,
    paid,
    phi_bits,
    poly_kernel_ok,
    read_row,
    window_ok,
    word_bits,
)
from core import require
from eliminate import eliminate
from constant_blocks import family
from adaptive import check as adaptive
from axes import check as axis
from controls import check_encoded_zero, check_heads, check_window_counterexample
from modules import test as module_test
from sections import bits_for, constrained, run as section
from suffix import check as suffix
from diagnostics import shift_indices, support_widths


def first_grid():
    dims = {
        5: [5, 6, 12, 18],
        6: [7, 8, 13, 20],
        8: [11, 12, 14, 23],
        10: [15, 16, 17, 25],
    }
    points = {5: [1, 1, 6, 6], 6: [1, 1, 5, 7], 8: [1, 1, 2, 9], 10: [1, 1, 1, 8]}
    witnessed = 0
    for n in (5, 6, 8, 10):
        for t in range(4):
            bits = word_bits(n)
            with contextlib.redirect_stdout(io.StringIO()):
                info, rows = eliminate(n, bits, t)
            require(
                len(rows) == dims[n][t] and info["point_rank"] == points[n][t],
                "complete first-test lattice dimension and point rank",
            )
            for row in rows:
                require(
                    window_ok(n, t, row) and poly_kernel_ok(n, phi_bits(n, bits), row),
                    "all literal equations and both boundaries",
                )
            pr = Pricer(n, t, bits)
            matrix = fmpz_mat([list(pr.profile_pair(row)) for row in rows])
            expected = 2 if t >= (3 if n == 10 else 2) else 1
            require(matrix.rank() == expected, "whole-lattice original image rank")
            hermite, transform = matrix.hnf(transform=True)
            require(
                transform * matrix == hermite and abs(int(transform.det())) == 1,
                "unimodular complete original-image HNF",
            )
            if expected == 1:
                continue
            data = json.loads((ASSETS / f"pair_struct_n{n}_t{t}.json").read_text())
            require(
                (data["n"], data["t"], data["prefix"]) == (n, t, bits),
                "unchanged full prefix of pair",
            )
            require(len(data["rows"]) == 2, "exactly two retained lifts")
            pair_rows = [decode(s, n) for s in data["rows"]]
            originals = []
            for row in pair_rows:
                require(
                    window_ok(n, t, row) and poly_kernel_ok(n, phi_bits(n, bits), row),
                    "retained pair equations and boundaries",
                )
                require(paid(n, t, l1(row)), "fully priced integral preimage")
                require(
                    pr.native(row, 3)[2] > 0 and pr.native(row, 5)[2] < 0,
                    "fully charged native-three/five controls",
                )
                originals.append(pr.profile_pair(row))
            require(
                originals[0][0] * originals[1][1] - originals[0][1] * originals[1][0]
                != 0,
                "two independent complete original pairs",
            )
            witnessed += 1
    require(witnessed == 7, "seven exact first-test pairs")


def sections_and_axes():
    for args in (
        (10, 1, "expensive", 0),
        (10, 2, "expensive", 0),
        (8, 2, "struct", 0),
        (8, 3, "struct", 0),
        (10, 3, "struct", 0),
    ):
        with contextlib.redirect_stdout(io.StringIO()):
            data = section(*args)
        require(data["head_ideal"] != 0, "nonzero exact integral head ideal")
        if args in ((10, 2, "expensive", 0), (8, 3, "struct", 0), (10, 3, "struct", 0)):
            require(data["head_ideal"] == 1, "specified unit head ideal")
        if args == (8, 2, "struct", 0):
            require(
                data["head_ideal"] == 6927478369103522, "specified nonunit head ideal"
            )
        if args == (10, 1, "expensive", 0):
            require(
                2**418 <= data["head_ideal"] < 2**419 and data["dim"] == 1,
                "expensive first-cutoff exact head ideal",
            )
        if args == (10, 2, "expensive", 0):
            require(
                not data["lifts"][0]["head_dominates"]
                and data["lifts"][1]["ratio_test"],
                "least-head section and useful larger-head section differ",
            )
    for n, t in ((5, 2), (8, 3), (10, 3)):
        axis(n, t)


def adaptive_rows():
    for n in (5, 6, 8, 10):
        row = family(n, 2, 1, count=1)[0]
        data = adaptive(n, 0, word_bits(n), row)
        require(
            data["strict3"] > 0 and data["strict5"] < 0 and paid(n, 0, l1(row)),
            "paid structured one-row consumer",
        )
    for name in (
        "head_tm_8_8_h0.json",
        "head_tm_10_10_h0.json",
        "head_expensive_10_2_h0_ratio.json",
        "head_mask426_4_1_h3_ratio_d2.json",
        "head_fixedsuffix30_32_0_h30_gauss.json",
        "head_fixedsuffix30_32_0_h31_gauss.json",
    ):
        data, row = read_row(name)
        result = adaptive(data["n"], data["t"], data["prefix"], row)
        require(
            result["strict3"] > 0 and result["strict5"] < 0,
            "retained adaptive native controls",
        )
        require(paid(data["n"], data["t"], l1(row)), "retained full integral price")
    _, rows = constrained(4, 0, bits_for(4, "mask426"), 3, 2)
    require(not rows, "mask426 shifted head absent at cutoff zero")


def suffix_rows():
    for n, r, fixed in ((4, 2, False), (8, 6, True), (16, 14, True), (32, 30, True)):
        suffix(n, r, fixed)


def module_census(n, count):
    rng = random.Random(192171)
    first, excess = collections.Counter(), collections.Counter()
    cyclic = 0
    for trial in range(count):
        mask = trial if count == 2 ** (3 * n - 1) else rng.randrange(2 ** (3 * n - 1))
        data = module_test(n, bits_for(n, "mask" + str(mask)), profile=True)
        require(bool(data["heads"]), "a monomial head on each finite test word")
        first[data["first"]] += 1
        excess[min(data["orders"].values())] += 1
        for h in range(data["first"]):
            sparse = data["quotients"][h]
            if sparse is None:
                continue
            polynomial = P([])
            for e, c in sparse:
                polynomial[e] = c
            content, factors = polynomial.factor()
            reconstructed = P([int(content)])
            for factor, multiplicity in factors:
                reconstructed *= factor**multiplicity
                require(
                    factor == P([0, 1]) or factor.is_cyclotomic(),
                    "finite early-head factors cyclotomic",
                )
            require(reconstructed == polynomial, "factorization reconstructed exactly")
            cyclic += 1
    if n == 4:
        require(
            first == {0: 2004, 1: 24, 2: 12, 3: 8}, "exhaustive order-four first heads"
        )
        require(
            excess == {0: 2042, 1: 2, 2: 4} and cyclic == 72,
            "order-four excesses and early factors",
        )
    else:
        require(
            first == {0: 63, 3: 1} and excess == {0: 63, 2: 1} and cyclic == 3,
            "order-five deterministic sample",
        )
    data = module_test(4, bits_for(4, "mask426"), profile=True)
    require(
        data["heads"] == [3] and data["orders"] == {3: 2},
        "mask426 all-degree exact minimum",
    )
    expected = [
        P([1, 1]),
        P([1, 1]),
        P([-1, -1, 1, 1]),
        P([0, 0, 1]),
        P([0, 1, 0, 1, 0, 1]),
    ]
    for sparse, target in zip(data["quotients"], expected):
        actual = P([])
        for e, c in sparse:
            actual[e] = c
        require(actual == target, "literal mask426 head annihilator")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    groups = (
        (
            "complete first-test lattices, original images and paid integral pairs",
            first_grid,
        ),
        (
            "full-body coarse-window counterexample and its priced repair",
            check_window_counterexample,
        ),
        (
            "minimal-head witnesses and complete zero-image controls",
            lambda: (check_heads(), check_encoded_zero()),
        ),
        (
            "exact integral head sections and primitive original image axes",
            sections_and_axes,
        ),
        ("adaptive actual-order source separation with full prices", adaptive_rows),
        ("sharp suffix barriers and unchanged-prefix Gaussian repairs", suffix_rows),
        ("exact exhaustive order-four column modules", lambda: module_census(4, 2048)),
        ("exact deterministic order-five column modules", lambda: module_census(5, 64)),
        ("shift indices and height improvement on unchanged words", shift_indices),
        ("narrow-support obstruction and wider paid original repair", support_widths),
    )
    for name, check in groups:
        try:
            check()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, repr(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
