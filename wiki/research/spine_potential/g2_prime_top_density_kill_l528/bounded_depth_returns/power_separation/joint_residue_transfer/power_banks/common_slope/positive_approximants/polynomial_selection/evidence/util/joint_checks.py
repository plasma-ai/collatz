"""Deterministic full replay of joint interpolation and its failed suppliers."""

from __future__ import annotations

import json

from util import boundary, joint_images, joint_probes
from util.boundary import require


def main():
    out = joint_probes.HERE
    out.mkdir(parents=True, exist_ok=True)
    results = {}

    def run(name, function):
        value = function()
        (out / f'{name}.json').write_text(json.dumps(value, indent=2) + '\n')
        results[name] = value
        return value

    run('signed_dictionary', joint_probes.dictionary)
    run('saturated_rows', joint_probes.cofactor_tests)
    run('nonlinear_zero_values', joint_probes.nonlinear)
    run('joint_banks', joint_probes.joint_tail_test)
    digit = run('digit_array', joint_probes.digit_array)
    require(
        (digit['words'], digit['triangular_constraints']) == (1024, 56320),
        'digit-array coverage',
    )
    run(
        'finite_residue_trees',
        lambda: [
            joint_probes.residue_tree(a, b, c, mod, 18)
            for a, b, c, mod in (
                (5, 4, 0, 1),
                (7, 4, 0, 1),
                (15, 8, 0, 1),
                (243, 128, 106, 115),
            )
        ],
    )
    spacing = run('spacing', joint_images.actual_spacing)
    require(
        len(spacing) == 6 and sum(r['exact_pairs'] for r in spacing) == 27357,
        'guarded spacing coverage',
    )
    asymmetric = run('unequal_orders', joint_images.asymmetric)
    counts = {
        key: sum(s['counts'][key] for s in asymmetric['summaries'])
        for key in ('banks', 'unavailable', 'proved_empty', 'rank_checks', 'nonzero')
    }
    require(
        counts
        == dict(
            banks=12935,
            unavailable=5289,
            proved_empty=12310,
            rank_checks=625,
            nonzero=0,
        ),
        'unequal-order finite coverage',
    )
    two = run('two_cut_images', joint_images.two_cut_image)
    general = run('weighted_newton_images', joint_images.general_image)
    require(
        len(two) == 66
        and len(general['full_degree']) == 16
        and len(general['low_degree']) == 4,
        'image coverage',
    )
    run('native_controls', boundary.controls)
    run(
        'mandatory_powers',
        lambda: [
            boundary.power_test(n) for n in (122420, 5334230, 1215047510, 121428230)
        ],
    )
    return {
        'finite_counts': counts,
        'two_cut_images': len(two),
        'higher_arity_images': len(general['full_degree']),
        'low_degree_images': len(general['low_degree']),
        'guarded_pairs': sum(r['exact_pairs'] for r in spacing),
    }
