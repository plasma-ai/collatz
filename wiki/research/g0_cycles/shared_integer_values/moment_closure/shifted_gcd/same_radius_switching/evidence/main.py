"""Exact evidence for same-radius source coupling and its tested repairs.

Run from the repository root with uv run --no-sync python <this path>.
Replays full contexts through radius three, selected neighboring sources at
radii three through five, changed-offset and native controls, exact retained
count/word inputs, reference costs and finite constants for the two existence
proofs. Integer/Fraction arithmetic and exact bounded int64 histograms carry
the checks; the separately labeled NumPy FFT diagnostic is numerical only.
It neither expands the
astronomical constructions nor proves universal ordinary-cycle exclusion.
Expected runtime: a few minutes or less; default is the full declared check.
"""
from tools import evidence_parser
from util import (
    arithmetic, arithmetic_selection, contexts, geometry, global_references,
    reference_selection, residue_counts, scope_controls,
    source_compatibility, source_lifetimes, source_native, source_rays,
    source_census, lift_checks, induced_returns, offset_probes,
)
from util.checks import CHECKER, require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    require(contexts.K == 2**17*contexts.N_SOURCE+50005*3**82, 'source conjugacy constant')
    require(contexts.N_SOURCE % 5 == 0, 'five-divisible source equivalence')
    require(9*contexts.K < 4*2**422, 'period-radius least-source enclosure')
    require(2**422-3**266 > contexts.K, 'pure A is nonordinary')
    contexts.main()
    print('full contexts and carry controls: PASS', flush=True)
    for label, function in [
        ('adjacent integrality', arithmetic.adjacent_separation),
        ('unbounded reference defect', arithmetic.large_reference_defect),
        ('finite denominator bounds', arithmetic.small_offset_test),
        ('failed denominator suppliers', arithmetic.denominator_repairs),
        ('native zero-source controls', arithmetic.native_controls),
    ]:
        function()
        print(label + ': PASS', flush=True)
    counts = arithmetic.prime_constraints()['near_critical_counts']
    arithmetic.repetition_supplier(counts)
    print('prime certificates and compressed minimum control: PASS', flush=True)
    result = {}
    for label, function in [
        ('control_constants', geometry.geometric_control_constants),
        ('wrap_coboundary', geometry.wrap_coboundary),
        ('ordinary_branch', geometry.ordinary_branch_reachability),
        ('native_controls', geometry.native_controls),
        ('finite_grouped_word', geometry.finite_grouped_word),
        ('sharper_difference', geometry.sharper_difference_first_test),
        ('unbounded_relative_difference', geometry.unbounded_relative_difference_first_test),
        ('matching_probability', geometry.matching_probability_checks),
    ]:
        result[label] = function()
        print(label + ': PASS', flush=True)
    require(result['wrap_coboundary']['rational_phase_tests'] == 1209, 'full finite wrap coverage')
    require(result['ordinary_branch']['contexts_checked'] == 170, 'full source-filter coverage')
    scope_controls.check_all()
    print('fixed-source scope, complete responses and native coasts: PASS', flush=True)
    reference_selection.check_all()
    print('retained-source reference selection and completion costs: PASS', flush=True)
    arithmetic_selection.check_all()
    print('actual offset, joint prime control and feasible discrepancy profiles: PASS', flush=True)
    global_references.check_all()
    print('global minimum controls and full-divisor localized changes: PASS', flush=True)
    for label, module in [
        ('source residuals and escape constants', source_compatibility),
        ('complete primitive rays', source_rays),
        ('primitive lifetimes and native rays', source_lifetimes),
        ('native squares and physical finite source', source_native),
    ]:
        module.check_all()
        print(label + ': PASS', flush=True)
    for label, module in [
        ('continuing-source range and continued fractions', source_census),
        ('exact future lifts and physical-source controls', lift_checks),
        ('narrow ordering and complete induced returns', induced_returns),
        ('finite minimum-offset probes', offset_probes),
    ]:
        module.check_all()
        print(label + ': PASS', flush=True)
    for row in residue_counts.check_all():
        print('exact residue count and numerical FFT diagnostic:', row, flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
