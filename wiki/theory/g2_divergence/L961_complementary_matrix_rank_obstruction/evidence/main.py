"""Replay exact complementary-matrix controls; see the local evidence index.

Standard library, tools and the retained ordinary-word helper only.
Full and quick scopes coincide; no files, solver or all-cap certificate.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

WIKI = Path(__file__).resolve().parents[4]
HELPER = WIKI / (
    'research/g2_divergence/carry_four_gap_reduction_l566/routes/'
    'global_carry_interface/residue_rank_sat/ordered_word_bounds/'
    'evidence/util/ordinary.py'
)
SPEC = importlib.util.spec_from_file_location('ordinary_l961', HELPER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('missing retained ordinary-word helper')
ordinary = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ordinary)


def transpose(value: tuple) -> tuple:
    """Transpose an exact two-by-two matrix."""
    return tuple(zip(*value, strict=True))


def checks(checker: Checker) -> None:
    """Check the core, boundary and mixed-mode consequences."""
    o = ordinary
    good = True
    for which in (3, 4):
        carry, incoming, outgoing = o.LOOPS[which]
        good &= o.transduce(carry, incoming) == (carry, outgoing)
        good &= o.transduce(8 - carry, tuple(1 - b for b in incoming)) == (
            8 - carry,
            tuple(1 - b for b in outgoing),
        )
        good &= len(set(incoming)) == 2
        good &= len({b ^ (i % 2) for i, b in enumerate(incoming)}) == 2
    checker.check('two exact extremal-output loops and nonextremal inputs', good)

    norm_good = twist_good = trace_good = True
    swap = o.matrix(0, 1, 1, 0)
    for a, b, c, d in product(range(1, 4), repeat=4):
        kappa = (a - b) ** 2 - (c - d) ** 2
        if not kappa:
            continue
        zero, one = o.matrix(a, c, d, b), o.matrix(b, d, c, a)
        if kappa > 0:
            z = Fraction(c - d, a - b)
            norm_pair = (zero, one)
        else:
            z = Fraction(a - b, c - d)
            norm_pair = (o.product(zero, swap), o.product(swap, zero))
        metric = ((Fraction(1), z), (z, Fraction(1)))
        norm_good &= abs(z) < 1
        for core in norm_pair:
            norm_good &= o.product(metric, core) == o.product(transpose(core), metric)
        twist_pair = (o.product(zero, swap), o.product(swap, zero))
        for which in (3, 4):
            word = o.LOOPS[which][1]
            twisted = tuple(bit ^ (i % 2) for i, bit in enumerate(word))
            twist_good &= o.word_product(word, zero, one) == o.word_product(
                twisted, *twist_pair
            )
        input_core = o.word_product(o.LOOPS[3][1], zero, one)
        output_core = o.word_product(o.LOOPS[3][2], zero, one)
        delta = a * b - c * d
        trace_good &= (
            o.trace(output_core) - o.trace(input_core)
            == kappa * ((a + b) ** 2 - delta) ** 2
        )
    checker.check('common positive metric on the exact nonzero-kappa grid', norm_good)
    checker.check('alternating-bit conjugacy on both input cores', twist_good)
    checker.check('period-six trace gap on the exact grid', trace_good)

    boundaries = True
    for which, repeats in product((3, 4), (0, 1, 4, 32)):
        n, y, wi, wo = o.paired_word(which, repeats)
        boundaries &= n % 32 == y % 32 == 27
        boundaries &= len(wo) == len(wi) + 1 and wi[-1] == wo[-1] == 1
    checker.check(
        'eight complete positive guarded segments with fixed residues', boundaries
    )

    persistent = (o.matrix(2, 1, 1, 1), o.matrix(1, 1, 1, 2))
    negative = (
        ((Fraction(100, 21), Fraction(11, 21)), (Fraction(11, 21), Fraction(1, 21))),
        ((Fraction(1, 21), Fraction(11, 21)), (Fraction(11, 21), Fraction(100, 21))),
    )
    shear = (o.matrix(2, 2, 0, 2), o.matrix(2, 0, 2, 2))
    for label, which, other in (
        ('both determinant signs', 3, negative),
        ('persistent and alternating modes', 4, shear),
    ):
        _n, _y, wi, wo = o.paired_word(which, 32)
        rank_in = max(
            len(wi),
            *(o.norm(o.word_product(wi, *pair)) for pair in (persistent, other)),
        )
        rank_out = max(
            len(wo),
            *(o.norm(o.word_product(wo, *pair)) for pair in (persistent, other)),
        )
        checker.check(f'{label}: exact mixed-rank increase', rank_out > rank_in)

    carry, incoming, outgoing = o.LOOPS[4]
    changed = (1 - outgoing[0], *outgoing[1:])
    checker.check(
        'damaged period-eighteen output is rejected',
        o.transduce(carry, incoming) != (carry, changed),
    )
    n, y, _wi, wo = o.paired_word(4, 1)
    missing = sum(bit << i for i, bit in enumerate(wo[:-1]))
    checker.check(
        'omitted positive carry bit is rejected', missing != y and y == (9 * n + 5) // 8
    )


def main() -> int:
    """Run the exact author controls and return a checked exit status."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
