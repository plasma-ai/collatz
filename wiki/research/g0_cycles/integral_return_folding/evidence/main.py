"""Replay finite compatibility limits and the one-exit base reconstruction.

Run from the repository root with uv run --no-sync python -O and this path.
Default includes both complete affine pools and all twelve residue boxes.
--quick omits only the complete 1,113,840-state induced bridge graph, explicitly
reporting that omission. All arithmetic is integer or Fraction. Allow several
minutes and 2 GiB for the full calculation; no external data are required.
This author evidence proves no all-source selection or independent review.
The one-exit infinite tail inherits L2921; that analytic proof is not rerun.
"""

from __future__ import annotations

from fractions import Fraction as F

from util.core import (
    DEFECT_I,
    DEFECTS,
    U,
    V,
    Z,
    best_closed,
    bridges,
    decode,
    exits,
    numerator,
    pool,
    residue_kernel,
    targets,
)

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
SHIFTS = {
    (F(1), F(0)),
    (F(32, 27), F(-23, 27)),
    (F(4, 3), F(-1, 3)),
    (F(16, 9), F(-7, 9)),
}


def require(condition: bool, label: str) -> None:
    """Do not permit optimized Python to remove an obligation."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def decoder_controls():
    """Check all relevant small numerals and reject unrelated numerals."""
    for k, a in ((5, 8), (7, 11), (10, 16)):
        words = targets(k, a)
        require(
            len(words) == {(5, 8): 35, (7, 11): 210, (10, 16): 5005}[k, a],
            'complete positive-composition count',
        )
        for n, word in words.items():
            require(
                decode(n, k, a) == word, 'literal target decoder on every composition'
            )
    for n in range(1, 300):
        actual = decode(n, 3, 5)
        require(actual == targets(3, 5).get(n), 'decoder rejects nonword numerals')


def finite_pool(second: tuple[int, ...], induced: bool = False) -> None:
    """Replay complete fixed-map filtering and weighted phase decisions."""
    states, counts, survivors, determinant = pool(second)
    expected = 1113840 if induced else 7350
    require(len(states) == expected, 'whole prescribed affine pool')
    require(
        determinant == (-23887872 if induced else -93312), 'exact basis determinant'
    )
    require(counts == [30, 14, 4], 'all I,J,Z fixed-map filters')
    require(survivors == SHIFTS, 'four exact exit-preserving shifts')
    print(f'Complete pool {expected}: I,J,Z filters {counts}.', flush=True)
    relations, classes, edges, changed, fixed = bridges(
        states, check_fixed_loops=not induced
    )
    if induced:
        require(classes[1] == 3058156, 'all induced within-class pairs')
        require(edges == [437, 498, 2434], 'all induced phase edges')
        require(changed == [407, 463, 2345], 'all induced state changes')
        for word in ((0, 2), (0, 1, 2), (0, 0, 2), (0, 2, 2)):
            require(
                best_closed(relations, word) == 0,
                'induced nonpositive tested defect language',
            )
        require(best_closed(relations, (1, 2)) == 10, 'positive induced J,Z language')
    else:
        require(classes == (3903, 21386), 'all base slope classes and pairs')
        require(len({u for u, _, _ in states}) == 7072, 'distinct base slopes')
        require(edges == [262, 288, 282], 'all base phase edges')
        require(changed == [232, 253, 238], 'all base state changes')
        require(fixed == [30, 35, 44], 'all fixed-phase edges are self-loops')
        require(best_closed(relations, (0, 2)) == 0, 'base I,Z maximum saving')
        require(best_closed(relations, (1, 2)) == 8, 'base J,Z maximum saving')
        for n in range(5):
            source = DEFECT_I + (U + V) * n + Z
            numeral = numerator(source)
            conductor = 2 ** sum(source) - 3 ** len(source)
            descending = 0
            for u, v, _ in states:
                nt = u * numeral + v * conductor
                target = (
                    decode(nt.numerator, len(source), sum(source))
                    if nt.denominator == 1
                    else None
                )
                descending += target is not None and exits(target) < exits(source)
            require(descending == 0, 'complete grouped-padding test at the specified n')


def residue_boxes():
    """Check the twelve finite boxes, preserving the universal quantifier."""
    for scale in (2, 8):
        for q in (5, 7, 13, 17, 19, 31):
            count, edges, kernel, rounds = residue_kernel(q, scale)
            require(count == scale * q, 'all odd intercepts in the finite box')
            require(
                (kernel, rounds) == (0, 1), 'empty universal kernel at first deletion'
            )
            print(
                f'Residue box q={q}, scale={scale}: edges={edges}; kernel={kernel}.',
                flush=True,
            )


def one_exit_base():
    """Reconstruct every finite minimum and period used in the base proof."""
    checked, longest = 0, 0
    for start in range(3, 65536, 2):
        value = start
        for steps in range(1, 10001):
            value = 3 * value + 1
            value >>= (value & -value).bit_length() - 1
            if value < start:
                longest = max(longest, steps)
                break
        else:
            require(
                False, 'ordinary descent completed inside the declared finite guard'
            )
        require(value < start, 'each listed odd minimum has a smaller iterate')
        checked += 1
    require((checked, longest) == (32767, 85), 'whole ordinary minimum census')
    three, two, hits = 1, 1, []
    for k in range(1, 32768):
        three *= 3
        two *= 2
        a = three.bit_length()
        require(2 ** (a - 1) < three < 2**a, 'exact ceiling of K log_2(3)')
        delta, n = 2**a - three, three - two
        if n % delta == 0:
            hits.append((k, a, n // delta))
    require(hits == [(1, 2, 1)], 'all finite one-exit closure candidates')
    require(3 * (2**15 - 1) > 3 * 18433 + 17 * 16, 'infinite-tail dyadic base')
    require(3 * 2**15 > 17, 'dyadic comparison improves at every later d')
    require(F(32767, 3 * 65537) < F(1, 6) < F(2, 3), 'defect is below log two')
    print(
        'One-exit reconstruction: 32767 minima and 32767 exact period cases.',
        flush=True,
    )


def main() -> int:
    """Run all finite obligations; quick mode discloses its omitted pool."""
    args = evidence_parser(__doc__).parse_args()
    decoder_controls()
    one_exit_base()
    finite_pool(V)
    sparse, _, _, _ = pool(U + V, cap=2)
    require(len(sparse) == 10200, 'complete induced pool with at most two target exits')
    _, _, edges, changed, _ = bridges(sparse)
    require(
        edges == [0, 0, 4] and changed == [0, 0, 4], 'sparse induced bridge boundary'
    )
    del sparse
    if args.quick:
        print(
            'QUICK: omitted the complete 1,113,840-state induced pool and its phase graph.'
        )
    else:
        finite_pool(U + V, induced=True)
    residue_boxes()
    require(len(DEFECTS) == 3, 'all three named defects retained')
    print('Finite pool and box results do not assert ordinary-source coverage.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
