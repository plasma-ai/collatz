"""Recompute source-circuit, coset and sparse-period evidence without cached output."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

from util import (
    literal_banks,
    matched_clocks,
    odd_selectors,
    projective_charge,
    repetition_products,
    selection_controls,
    source_circuits,
    source_cosets,
    sparse_periods,
    weighted_precision,
)
from util.common import need


def run(checker):
    ob = literal_banks.Orbit(1980976057694848447)
    word = weighted_precision.additive_search(ob.z0 - 1)
    content = weighted_precision.additive_search(8**150 - 5)
    checker.check(
        'weighted precision without common words and full odd cofactor',
        list(word['starts']) == [93, 100, 104]
        and content['pair']['dropped_odd_factor_fails'],
    )
    weighted_precision.source_zero()
    weighted_precision.additive_lattice_example()
    for f in (
        selection_controls.finite_tail_is_not_global,
        selection_controls.unit_rounding,
        selection_controls.quotient_floor,
        selection_controls.multi_jump_symbol,
        selection_controls.formal_block_tests,
        selection_controls.matveev_parameters,
    ):
        f()
    for seed in (ob.z0 - 1, 2**300 - 1, 3**250, 8**150 - 5):
        selection_controls.zero_defects(seed)
    checker.check('residue, source-zero, phase and changed-completion controls', True)
    prices = projective_charge.banks()
    projective_charge.calibration_pairs()
    projective_charge.projective_controls()
    checker.check(
        'seventeen exact projective products retain every coefficient charge',
        len(prices) == 17
        and all(
            abs(Q(r['critical_forms']['total'])) * int(r['critical_forms']['exterior'])
            >= 1
            for r in prices
        ),
    )
    rep = repetition_products.inspect(7, 3, 1, [1, 1], [1, 0], 6)
    need(rep['x_prime'] == '-1/9' and rep['nu'] == 6, 'contracting inverse sign')
    for size in (1, 2, 4, 8):
        rep = repetition_products.inspect(
            8 ** (2 * size) - 5, 3, 1, [], [1, 1, 0] * size, 6 * size
        )
        need(
            rep['x_prime'] == '-5'
            and int(rep['extra_rational_content']) == 9**size - 8**size,
            'full projective triple differs from a reduced rational fraction',
        )
    repetition_products.inspect(29, 3, 1, [1, 0, 0], [1], 5)
    scans = [
        repetition_products.scan(*args)
        for args in (
            (1980976057694848447, 3, 1, 399, 40),
            (27, 3, 1, 70, 20),
            (7, 5, 1, 120, 30),
            (5, 3, -1, 60, 6),
        )
    ]
    checker.check('exact repetition and signed/quinary scans', len(scans) == 4)
    expected = (Q(4), Q(2), Q(16, 11))
    for config, tau in zip(((2, 1, 20), (2, 3, 20), (3, 2, 60)), expected):
        meta = matched_clocks.matched_bank(ob, *config)
        matched_clocks.check_bank(ob, meta)
        result = source_cosets.check(ob, meta)
        source_cosets.source_aware(ob, meta)
        # The checker inside check verifies an exact primal and dual at every bank.
        need(
            Q(result['coefficient_norm']['optimum']) == tau,
            'pinned exact useful-coset real optimum',
        )
    checker.check('matched-clock fibers and full-source coset rounding', True)
    clocks = source_circuits.exhaustive()
    mask = source_circuits.pd_gap_test()
    rows = source_circuits.actual_aligned_rows()
    checker.check(
        '2044 ternary clocks and quinary index-three control',
        clocks['ternary_clock_words'] == 2044 and clocks['quinary_index'] == 3,
    )
    checker.check(
        'literal pd deletion index and exact saturated mask repair',
        mask['pd_circuit_index'] == '390625'
        and mask['repaired_mask_index'] == '1'
        and len(mask['starts']) == 67
        and mask['repaired_basis_maximum_l1'] <= 28
        and Q(mask['repaired_basis_covering_bound']) <= 432,
    )
    checker.check(
        'full original period in source-null carry coordinates',
        rows['complete_zero_kernel_rank'] == 7
        and rows['complete_zero_kernel_maximum_l1'] <= 82
        and Q(rows['complete_zero_kernel_cover_bound']) <= 178
        and [r['maximum_abs'] for r in rows['projected_rows']]
        == [3, 3, 6, 4, 9, 9, 1, 3, 4],
    )
    selectors = [
        odd_selectors.test(ob, 384 - (2 * m + 2), 2 * m + 2, m, h)
        for m, h in ((2, 6), (4, 6), (4, 30), (5, 6))
    ]
    selectors.append(odd_selectors.test(literal_banks.Orbit(2**300 - 1), 290, 10, 4, 6))
    checker.check(
        'five literal odd-next banks with full source-zero controls',
        len(selectors) == 5,
    )
    assets = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/refined_banks.json').read_text()
    )
    sparse = [
        sparse_periods.run_bank(ix, assets[ix], support=q)
        for ix, q in ((4, 6), (5, 6), (5, 7), (5, 8))
    ]
    checker.check(
        'exhaustive complete-period support membership',
        [(r['total'], r['rational_supports'], r['integral_supports']) for r in sparse]
        == [(38760, 4984, 10), (38760, 0, 0), (77520, 13, 0), (125970, 335, 0)],
    )
    checker.check(
        'all six-support source fibers have primitive ratio below 2^-98',
        Q(sparse[0]['best_primitive_ratio']) < Q(1, 2**98),
    )
    checker.check(
        'least free target on the seven- and eight-column supports',
        all(
            min(map(int, row['minimal_target_orders'])) == 271556544200041097322090638
            for row in sparse[2:]
        ),
    )
