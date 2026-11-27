"""Exact evidence for charged joint banks and formal-scope counterexamples.

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/main.py

Coverage: the two-source joint odd-completion cosets; coefficient precision
at j=1,8,32,128; three genuine source-polynomial banks, complete zero-row
repairs and compact global-pd lift-family data; 992 ternary and 69 quinary
run exits; 6065 integral square-content cases; exact charged secant identities;
33 real-tail targets through 80 blocks; and two formal no-H2 tape families.
Arithmetic is integer/Fraction and exact SymPy polynomial arithmetic. The
retained predecessor helpers certify every factor used by full-order Lucas
checks. All obligations remain active with python -O. Runtime is a few
seconds, one thread, under 4 GiB. No network or Lean is required. Infinite
statements are proved in the claim pages, never inferred from this sample.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import coefficient_precision  # noqa: E402
import formal_controls  # noqa: E402
import joint_completion  # noqa: E402
import secants  # noqa: E402
import source_polynomials  # noqa: E402
import tangent_exits  # noqa: E402

CHECK = Checker()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    modules = [
        formal_controls,
        coefficient_precision,
        joint_completion,
        source_polynomials,
        tangent_exits,
    ]
    results = {}
    for module in modules:
        try:
            results[module.__name__] = module.run()
        except Exception as exc:
            CHECK.check(module.__name__ + ' exact obligations', False, repr(exc))
            return CHECK.finish()
        CHECK.check(module.__name__ + ' exact obligations', True)
    try:
        results['secants'] = secants.run(results['source_polynomials'])
    except Exception as exc:
        CHECK.check('charged secant identities', False, repr(exc))
        return CHECK.finish()
    CHECK.check('charged secant identities', True)
    expected = json.loads((HERE / 'assets/witnesses.json').read_text())
    square = results['source_polynomials']
    for key in (
        'cuts',
        'kappas',
        'prefix',
        'weights',
        'target_multiplier',
        'global_coefficient_content',
        'normalized_evaluation_multiplier',
        'coefficient_matrix',
    ):
        CHECK.check(
            'retained square witness ' + key,
            json.loads(json.dumps(square[key])) == expected[key],
        )
    pure = square['actual_source_pure_completion']
    for key, target in [
        ('primitive', 'square_primitive'),
        ('primitive_value', 'square_value'),
        ('raw_cost', 'square_cost'),
        ('delta', 'square_delta'),
    ]:
        CHECK.check('completed square ' + key, pure[key] == expected[target])
    joint = results['formal_controls']['joint']
    CHECK.check(
        'retained cost-22 joint primitive',
        joint['primitive'] == expected['joint_primitive']
        and joint['primitive_value'] == expected['joint_value'],
    )
    CHECK.check(
        'exact least zero-row completion cost',
        joint['zero_completions_through_cost_3'] == [[-1, 2]],
    )
    completions = results['joint_completion']
    CHECK.check(
        'two-source completion residues and lifted small-cost failure',
        [row['primitive_leading_residue'] for row in completions] == [0, 0]
        and [row['primitive_leading_modulus'] for row in completions] == [243, 6561]
        and completions[1]['zero_completions_cost_le_5'] == [],
    )
    CHECK.check(
        'arithmetic neighbours have no deeper future',
        [row['max_depth'] for row in results['formal_controls']['adjacency']]
        == [1, 2, 1],
    )
    CHECK.check(
        'exact exit and sheared algebra coverage',
        results['tangent_exits']['counts']
        == {'ternary_exits': 992, 'quinary_exits': 69, 'algebra_cases': 6065},
    )
    CHECK.check(
        'exact formal-tail coverage',
        results['formal_controls']['ifs']['targets'] == 33
        and len(results['formal_controls']['shadow_fast']) == 7,
    )
    for name, data in results.items():
        (output / (name + '.json')).write_text(json.dumps(data, indent=2) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    sys.exit(main())
