"""Exact finite checks for the quadratic source construction.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py
Default and --quick run the same full domain, normally in a few minutes.
--part selects explicitly reduced coverage. Python integers and Fractions
replay 33 odd-coset, 16 additional positive and 24 image forms, two universal
zero/shift counterexamples, dyadic functional identities, three positive
zero fixtures, all 8190 GE words, full reset endpoints and native reentry.
The refinements add common-root witnesses, profile controls, exact HNF
and minor checks, a fixed-input operator image certificate, and dyadic
full-price tests. Python-flint supplies exact normal forms; no LLL search,
private path, network, or cached success is used. The ternary leg certifies
complete container bases and exact finite minimum separation. Quadratic
lifts add full recurrence products, Hensel seeds, partial image vectors,
exact determinant-price comparisons and finite primitive box searches.
Paired images reconstruct 32 complete primitive forms and all rational
preimages from sixteen saturated even-kernel bases. Source geometry checks
two exact projected functionals and complete image contents. Structural and
nonlinear legs check periodic contact, determinantal content, selected branch
and grouped forms, boundary denominators and bounded formal-relation boxes.
Earlier image bases
are checked as supplied lattices, not reconstructed as complete kernel images.
Odd saturation reconstructs 36 further integral lifts from twelve compact
image inputs, with separate index and source contact. Interval and carry
legs check full endpoint contents and actual-numerator radicals. Boundary,
half-shift and native-control legs retain their explicitly finite scope.
Polynomial images certify six saturated coefficient modules, their exact
useful binary thresholds and twelve complete forms, including all zero-
evaluation factor quotients. Universal proofs and open uniform height
estimates are not finite checks.
Newton and polynomial refinements add 700 exact Cramer pivots, integral
constant-term thresholds, six actual half-character metric brackets, five
complete coefficient images, and eleven explicitly constructed polynomial
image bases with 22 individual refunds. Their retained inputs include full
coefficient bases and exact subsystem seeds, with no cached Gram inverse.
Recurrent and Schur legs add complete product residuals, seven coefficient
modules, three binary flags, six separated-component generators, 65 primitive
Schur factors, exact polynomial lifts and three complete free modules. Their
checks remain active under optimized Python.
Even-block legs reconstruct twenty content/tall-minor tests, three complete
free modules with 132 basis rows, the full bivariate repair and binary index,
the entire source-pair fiber metric, and eight confluent constructions. Their
finite prices and controls do not prove any uniform useful supplier.
The exponent-Pade leg checks six complete polynomial rows, their original
pairs, and 21 exact endpoints of a fixed-positive-integer profile control.
The contact-continuation leg checks 512 complete support valuations,
three whole integer-lattice updates, ten elimination rows, four specialized
formal pencils and their complete original prices. Its universal degree
and short-pair bounds are written proofs, not finite extrapolations.
"""

from __future__ import annotations

import contextlib
import json
import sys
import time
from pathlib import Path

from util import (
    carry_invariant,
    cone_lifting,
    contact_continuation,
    continuation_tests,
    even_confluent,
    even_fibers,
    even_lifting,
    even_parameter,
    even_positive,
    exponent_pade,
    formal_parameter,
    functional,
    half_shift,
    image_controls,
    interval_banks,
    local_image,
    native,
    native_reentry,
    newton_polynomials,
    nonlinear_relations,
    odd_saturation,
    paired,
    polynomial_images,
    polynomial_local,
    polynomial_metrics,
    quadratic,
    quadratic_lifts,
    recurrent_modules,
    recurrent_sources,
    refinements,
    repairs,
    rudin_values,
    schur_replay,
    separated_replay,
    separation,
    source_geometry,
    structural,
    ternary,
)
from util.checks import CHECKER

from tools import evidence_parser

BASE = Path(__file__).resolve().parent
PARTS = {
    'contact_continuation': contact_continuation.replay,
    'exponent_pade': exponent_pade.replay,
    'cone_lifting': cone_lifting.replay,
    'even_blocks': even_lifting.replay_blocks,
    'even_modules': even_lifting.replay_modules,
    'even_parameter': even_parameter.replay,
    'even_fibers': even_fibers.replay,
    'even_confluent': even_confluent.replay,
    'even_positive': even_positive.replay,
    'recurrent_sources': recurrent_sources.replay,
    'separated_components': separated_replay.replay,
    'schur_block': schur_replay.replay,
    'recurrent_modules': recurrent_modules.replay,
    'schur_lifts': recurrent_modules.schur_lifts,
    'forms': quadratic.replay_forms,
    'images': quadratic.replay_images,
    'zero_shifts': quadratic.replay_zero_shifts,
    'functional': functional.run,
    'fixtures': native.fixtures,
    'words': native.words,
    'reentry': native_reentry.main,
    'common_roots': refinements.replay_common_roots,
    'profiles': refinements.replay_profiles,
    'operators': repairs.replay_operator_image,
    'narrow_operators': repairs.replay_narrow_operators,
    'dyadic': repairs.replay_dyadic,
    'minor_groups': repairs.replay_minor_groups,
    'rudin': refinements.replay_rudin,
    'rudin_values': rudin_values.run,
    'formal_parameter': formal_parameter.run,
    'real_separation': separation.replay_real,
    'twist_controls': separation.replay_twists,
    'separation_repairs': separation.replay_repairs,
    'ternary': ternary.replay,
    'quadratic_lifts': quadratic_lifts.replay,
    'paired_images': paired.replay,
    'source_geometry': source_geometry.replay,
    'structural': structural.replay,
    'nonlinear_relations': nonlinear_relations.replay,
    'odd_saturation': odd_saturation.replay,
    'local_image': local_image.replay,
    'interval_banks': interval_banks.replay,
    'carry_invariant': carry_invariant.replay,
    'half_shift': half_shift.replay,
    'image_controls': image_controls.replay,
    'continuation_tests': continuation_tests.replay,
    'polynomial_images': polynomial_images.replay,
    'newton_pivots': newton_polynomials.pivot_replay,
    'polynomial_local': polynomial_local.replay,
    'polynomial_metrics': polynomial_metrics.dual_replay,
    'polynomial_modules': polynomial_metrics.modules_replay,
    'polynomial_refunds': newton_polynomials.cubic_replay,
}


def main() -> int:
    """Run the selected finite evidence legs and propagate every failure."""
    parser = evidence_parser(__doc__)
    parser.add_argument('--part', choices=PARTS)
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    output = BASE / 'output'
    output.mkdir(exist_ok=True)
    for name in [args.part] if args.part else PARTS:
        start = time.monotonic()
        with (output / (name + '.txt')).open('w') as log:
            with contextlib.redirect_stdout(log):
                result = PARTS[name]()
        if result is not None:
            (output / (name + '.json')).write_text(
                json.dumps(result, indent=2, default=str) + '\n'
            )
        print(f'{name}: checked ({time.monotonic() - start:.1f}s)', flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
