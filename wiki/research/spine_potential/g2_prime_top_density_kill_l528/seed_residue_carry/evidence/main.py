"""Exact finite evidence for L4700--L4716, L4719--L4720 and carry constructions.

Run with uv run --no-sync python followed by this repository-relative path.
The domains and limitations are declared in the adjacent _index.md. All
obligations use integers, Fraction, SymPy or exact python-flint matrices;
floating logarithms only label output. No cached outputs are inputs.
"""

import json
from pathlib import Path
from time import monotonic

from tools import evidence_parser
from util import (boundary, calibration, cone, controls, image_wedges, priced_bank,
                  return_words, source_transport, variable, orbit_phase, paid_support,
                  support_family, boundary_circuits, return_structure,
                  selected_norm, selected_pairs, anchored_precision, nested_support,
                  congruence_envelopes, integer_directions, two_circuits,
                  return_content, inverse_costs, inverse_phase_cover, word_carry, tail_acceptance,
                  run_budget_checks)
from util.checks import checker


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results, started = {}, monotonic()
    try:
        for name, function in (
            ('carry_controls', controls.carry_cases),
            ('boundary_cases', boundary.boundary_cases),
            ('macro_cases', boundary.macro_cases),
            ('counterexamples', controls.continuation_cases),
            ('diagonal_cases', controls.diagonal_cases),
            ('variable_cases', variable.run),
            ('abel_cone_cases', cone.run),
            ('projected_image_minima', image_wedges.run),
            ('source_transport', source_transport.run),
            ('expanding_returns', return_words.run),
            ('priced_rank_two_bank', priced_bank.run),
            ('orbit_phase_and_charging', orbit_phase.run),
            ('paid_support_images', paid_support.run),
            ('support_price_family', support_family.run),
            ('delayed_boundary_circuits', boundary_circuits.run),
            ('return_potential_and_haar', return_structure.run),
            ('selected_value_duals', selected_norm.run),
            ('native_content_pair_lifts', selected_pairs.run),
            ('anchored_precision_and_price', anchored_precision.run),
            ('nested_support_and_congruence', nested_support.run),
            ('congruence_envelopes_and_phases', congruence_envelopes.run),
            ('integer_direction_witnesses', integer_directions.run),
            ('two_circuit_lifts', two_circuits.run),
            ('selected_content_returns', return_content.run),
            ('fixed_odd_inverse_costs', inverse_costs.run),
            ('source_phase_cover', inverse_phase_cover.run),
            ('word_dependent_carry', word_carry.run),
            ('source_height_acceptance', tail_acceptance.run),
            ('inverse_branches_and_run_budget', run_budget_checks.run),
            ('band_and_seed_calibration', calibration.run),
        ):
            results[name] = function()
            print(f'{name}: exact checks complete', flush=True)
    except (ArithmeticError, ValueError) as error:
        checker.check('all declared obligations complete', False, str(error))
        print(f'Failed obligation: {error}', flush=True)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    print(f'Elapsed seconds: {monotonic() - started:.2f}', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
