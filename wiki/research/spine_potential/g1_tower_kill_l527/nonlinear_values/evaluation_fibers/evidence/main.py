"""Exact evidence for L3483-L3485 and the finite block experiments.

Run from the repository root with uv run --no-sync python and this path.
Reconstructs full integer kernels, simultaneous fibers, weighted modules,
finite-jet Smith certificates, Gaussian auxiliaries and signed cyclic controls.
Inputs are the displayed word rules and retained exact matrices, not cached
successes. Arithmetic is integer/rational; flint uses one thread. Decimal logs
are only displays. Default domain includes 156 block operations and 48 shallow
fillings; runtime is several minutes. --quick omits those two exhaustive finite
experiments, and is not the complete evidence for their tables. No finite check
asserts an asymptotic H1 supplier; the infinite conclusions use the proofs.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
from typing import Any

import flint
from util import common, sections, triangular, weighted

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def fixture(name: str) -> Any:
    """Read mathematical fixtures from their retained relative path."""
    return json.loads((ASSETS / name).read_text())


def fields_equal(actual: dict, expected: dict, fields: tuple[str, ...]) -> bool:
    """Compare exact mathematical data, never rounded display logarithms."""
    return all(actual[name] == expected[name] for name in fields)


def check_images(check: Checker) -> None:
    """Reconstruct full section kernels and certify their global cone optima."""
    expected = fixture('section_images.json')
    check.check(
        'six complete section image domains',
        [(r['family'], r['L'], r['M']) for r in expected]
        == [
            ('density', 20, 57),
            ('density', 40, 113),
            ('density', 60, 169),
            ('tm', 60, 175),
            ('tm', 90, 262),
            ('tm', 120, 349),
        ],
    )
    for row in expected:
        family, L, M = row['family'], row['L'], row['M']
        f = common.word(4 * M + 500, family)
        kernel = sections.full_kernel(f, L, M)
        basis, _ = sections.evaluate_kernel(kernel, f, L, M)
        actual = common.image_summary(f, L, M, basis)
        smith = kernel.snf()
        check.check(
            f'{family} ({L},{M}): saturated full kernel',
            kernel.nrows() + sections.equation_matrix(f, L, M).rank() == 2 * (L + 1)
            and all(smith[i, i] == 1 for i in range(kernel.nrows())),
        )
        check.check(
            f'{family} ({L},{M}): exact image and content',
            fields_equal(
                actual,
                row,
                (
                    'T',
                    'basis',
                    'v',
                    'delta',
                    'odd_index',
                    'common_power',
                    'cyclic_precision',
                    'odd_saturation',
                    'image_witness',
                ),
            ),
        )
        witness = actual['image_witness']
        T = actual['T']
        alpha = common.alpha_mod(f, T)
        N0 = alpha or (1 << T)
        check.check(
            f'{family} ({L},{M}): same original residue ceiling',
            (witness[0] * alpha + witness[1]) % (1 << T) == 0
            and sections.exact_q(witness, T) <= N0,
        )
        mutation = [list(v) for v in basis]
        mutation[0][1] += 1
        check.check(
            f'{family} ({L},{M}): mutated image rejected',
            (mutation[0][0] * alpha + mutation[0][1]) % (1 << T) != 0,
        )
        root_witness = next(
            r['root_free_witness']
            for r in fixture('root_sieve.json')['images']
            if (r['family'], r['L'], r['M']) == (family, L, M)
        )
        check.check(
            f'{family} ({L},{M}): retained integer-root-free witness',
            common.in_lattice(root_witness, basis)
            and common.integer_root_free(*root_witness)
            and (root_witness[0] * alpha + root_witness[1]) % (1 << T) == 0,
        )


def check_integer_prefix(check: Checker) -> None:
    """Keep the finite original bank explicit in the shallow-tail control."""
    x, bits = 670617279, []
    while x != 1:
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    tail, _ = sections.density_blocks(40)
    f, _ = common.series_from_parities(bits + tail)
    check.check(
        'shallow-tail control has the same 616-letter original residue',
        len(bits) == 616 and common.alpha_mod(f, 616) == 670617280,
    )
    for row in fixture('integer_prefix.json'):
        L, M = row['L'], row['M']
        kernel = sections.full_kernel(f, L, M)
        basis, _ = sections.evaluate_kernel(kernel, f, L, M)
        actual = common.image_summary(f, L, M, basis)
        check.check(
            f'original N=670617280, L={L}: exact image and finite ceiling',
            fields_equal(
                actual,
                row,
                (
                    'T',
                    'basis',
                    'v',
                    'delta',
                    'odd_index',
                    'common_power',
                    'cyclic_precision',
                ),
            )
            and sections.exact_q(actual['image_witness'], actual['T']) <= 670617280,
        )


def check_fibers(check: Checker) -> None:
    """Compare propagated images with freshly computed endpoint kernels."""
    check.check(
        'joint fiber defeats independent coordinate gcds',
        sections.toy()['image'] == [[1, 1], [0, 2]],
    )
    for row in fixture('single_updates.json'):
        L, M = row['L'], row['M']
        f = common.word(4 * M + 500, 'density')
        kernel = sections.full_kernel(f, L, M)
        old = sections.basis_signature(kernel, f, L, M)
        next_kernel, fiber = sections.increase_window(kernel, f, L, M)
        actual, _ = sections.evaluate_kernel(next_kernel, f, L, M + 1)
        fresh, _ = sections.evaluate_kernel(
            sections.full_kernel(f, L, M + 1), f, L, M + 1
        )
        multiplier = sections.minimal_multiplier(old['image_witness'], actual)
        check.check(
            f'L={L}: single shared-fiber update',
            actual == fresh == row['new_image']
            and fiber['old_image'] == row['old_image']
            and common.v2(multiplier) == row['selected_direction_cost'],
        )
    for row in fixture('joint_blocks.json')['actual']:
        actual = sections.joint_block(row['L'], row['M0'], row['M1'])
        check.check(
            f'L={row["L"]}: simultaneous block quotient',
            fields_equal(
                actual,
                row,
                (
                    'old_image',
                    'new_image',
                    'block_index',
                    'direction_multiplier',
                    'fiber_smith',
                    'precision_gain',
                    'transport_gain',
                ),
            ),
        )


def check_weighted(check: Checker) -> None:
    """Rebuild weighted modules, complete Smith jets, and their exact plateau."""
    check.check(
        'dyadic Smith agrees with 72 integer Smith controls',
        weighted.test_dyadic() == 72,
    )
    rows = fixture('weighted_windows.json') + fixture('weighted_precision.json')
    for row in rows:
        actual = weighted.weighted_window(row['family'], row['L'], row['M'], row['T'])
        check.check(
            f'{row["family"]} L={row["L"]}, T={row["T"]}: full congruence image',
            actual['weighted_basis'] == row['weighted_basis'],
        )
        augmented = common.odd_saturation(
            common.hnf(actual['weighted_basis'] + [[0, 1 << row['T']]])
        )
        original = common.odd_saturation(actual['weighted_basis'])
        check.check(
            f'L={row["L"]}, T={row["T"]}: canonical augmented image',
            augmented == original
            and augmented[1][1] == 1 << row['T']
            and augmented[0][1] % augmented[0][0] == 0,
        )
    for row in fixture('weighted_saturation.json'):
        actual = weighted.saturation(row['family'], row['L'], row['M_reference'])
        check.check(
            f'{row["family"]} L={row["L"]}: complete finite-jet certificate',
            fields_equal(
                actual,
                row,
                (
                    'jet_endpoint',
                    'rank',
                    'kappa',
                    'smith_v2',
                    'plateau_image_odd_saturation',
                ),
            ),
        )
        for key in ('at_kappa', 'at_kappa_plus_one'):
            check.check(
                f'L={row["L"]}: {key} exact image',
                actual[key]['weighted_basis'] == row[key]['weighted_basis'],
            )


def check_values(check: Checker) -> None:
    """Check explicit triangular auxiliaries and every signed cyclic bank."""
    t, o, _ = triangular.prefix(670617279)
    check.check(
        'original integer prefix has length 616 and 370 odd letters',
        (t, o) == (616, 370),
    )
    rows = triangular.examples()
    check.check(
        'fourteen triangular constructions with all content paid', len(rows) == 14
    )
    check.check(
        'exact multiplier-dependent leading comparison', 2**21 > 3**13 and 2**21 < 5**13
    )
    for p, e, x in ((3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, -1, 1)):
        actual = weighted.cycle(p, e, x)
        expected = next(
            r
            for r in fixture('weighted_controls.json')['cycles']
            if (r['p'], r['offset'], r['x0']) == (p, e, x)
        )
        check.check(
            f'p={p}, e={e}, x={x}: same cyclic bank and all cone ceilings',
            fields_equal(
                actual,
                expected,
                ('N', 'period', 'O', 'E', 'unit_evaluation', 'b', 'bounds'),
            ),
        )
    for T in (8, 16, 32, 64):
        alpha = 12 * pow(7, -1, 1 << T) % (1 << T)
        norm, _ = common.cone_min(alpha, 1 << T)
        check.check(
            f'T={T}: integer-root sieve is stronger than the sign test',
            common.integer_root_free(7, -12)
            and (7 * alpha - 12) % (1 << T) == 0
            and Fraction(1 << T, norm) <= 12,
        )
    check.check('inherited admissible root', Fraction(9 * (7 - 7), 4096) == 0)


def check_blocks(check: Checker) -> None:
    """Replay every selected-direction transition and every shallow filling."""
    actual = sections.walk_blocks()
    expected = fixture('block_walk.json')
    check.check(
        '156 exact degree/window operations',
        len(actual['steps']) == len(expected['steps']) == 156,
    )
    fields = (
        'kind',
        'block',
        'phase',
        'L',
        'M',
        'rank',
        'T',
        'v',
        'delta',
        'common_power',
        'odd_index',
        'basis',
        'precision_gain',
        'direction_cost',
        'transport_gain',
        'witness',
        'multiplier',
    )
    for i, (got, want) in enumerate(
        zip(actual['steps'], expected['steps'], strict=True)
    ):
        check.check(
            f'block operation {i}: exact image, selected cost and optimum',
            fields_equal(got, want, fields),
        )
    check.check(
        'complete-block transport sums retain the failed local gain',
        [
            sum(r['transport_gain'] for r in actual['summary'] if r['block'] == b)
            for b in (5, 6, 7)
        ]
        == [10, 0, -1],
    )
    for s in (5, 6):
        got = sections.burst_choices(s)
        want = fixture(f'shallow_cells_{s}.json')
        check.check(
            f'block {s}: complete shallow-cell domain',
            len(got['rows']) == len(want['rows']) == 1 << (s - 1),
        )
        for row, expected_row in zip(got['rows'], want['rows'], strict=True):
            check.check(
                f'block {s} choice {row["choice"]}: full endpoint image',
                fields_equal(
                    row,
                    expected_row,
                    (
                        'choice',
                        'cells',
                        'L',
                        'M',
                        'T',
                        'v',
                        'delta',
                        'basis',
                        'witness',
                    ),
                ),
            )


def main() -> int:
    """Run the declared exact domains and fail on every broken obligation."""
    args = evidence_parser(__doc__ or '').parse_args()
    flint.ctx.threads = 1
    check = Checker()
    check.check(
        'cone algorithm agrees with all 4950 small residues',
        common.small_test()['small_moduli_checked'] == 4950,
    )
    check_images(check)
    check_integer_prefix(check)
    check_fibers(check)
    check_weighted(check)
    check_values(check)
    if not args.quick:
        check_blocks(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
