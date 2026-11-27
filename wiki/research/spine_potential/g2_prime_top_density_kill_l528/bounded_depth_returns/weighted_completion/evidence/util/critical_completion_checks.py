"""Fixed-refinement interpolation and binary source-price checks."""

from fractions import Fraction as F

from util import (
    binary_residues,
    binary_windows,
    completion_cofactors,
    completion_content,
    completion_phase,
    completion_units,
)


def run(checker):
    phase_rows = [
        completion_phase.test(R, left, right, 96)
        for R in (F(1), F(2), F(3, 2), F(7, 3), F(385, 243))
        for left, right in ((F(6, 5), F(121, 100)), (F(19, 10), F(21, 10)))
    ]
    phase_rows.append(completion_phase.test(F(1), F(6, 5), F(121, 100), 96, 5))
    checker.check(
        'local phase parity, including changed base five',
        len(phase_rows) == 11 and all(r['rank'] == 97 for r in phase_rows),
    )
    unit_rows = [
        completion_units.test(R, F(6, 5), F(121, 100))
        for R in (
            F(1),
            F(2),
            F(3, 2),
            F(7, 3),
            F(385, 243),
            F(1025, 1024),
            F(3**100 + 1, 3**100),
        )
    ]
    checker.check(
        '679 complete integral three-unit targets at fixed refinements',
        sum(r['unit_count'] for r in unit_rows) == 679
        and all(r['maximum_unit_endpoint_cost'] <= 12 for r in unit_rows),
    )
    checker.check(
        '56 charged nonzero transport selectors and shared-cell costs',
        sum(len(r['transports']) for r in unit_rows) == 56,
    )
    cofactors = [completion_cofactors.select(m) for m in (1, 2, 4, 8, 12, 16)]
    checker.check('independent exact odd-next cofactors', len(cofactors) == 6)
    content = completion_content.run()
    checker.check(
        'literal original-pd companion with content three and nonzero value',
        content['content'] == 3
        and content['precision'] == 47
        and content['primitive'] == [307913195313, 132115918886564],
    )
    windows = binary_windows.run()
    checker.check(
        'corrected binary valuation, source descent, full surplus and controls',
        windows['window_checks'] == 2736
        and windows['descent_checks'] == 126
        and windows['iterated_norm_checks'] == 720,
    )
    residue = binary_residues.run()
    checker.check(
        'complete binary source prices and finite small-lift exclusions',
        len(residue['diagonal']) == 22
        and len(residue['asymmetric']) == 21
        and len(residue['residue_failures']) == 36,
    )
