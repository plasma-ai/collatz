"""Check the finite scopes reported on the owning research pages."""

import json
from fractions import Fraction

from locations import OUTPUT


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def load(name):
    return json.loads((OUTPUT / (name + '_result.json')).read_text())


partition = load('partition')
need(partition['family_counts'] == [448, 3078], 'complete cost-family scope')
need(
    partition['signed_cross_family']['both_fail_count'] == 14911,
    'cost-family counterexamples',
)
prefix = load('completion')
need(prefix['total_prefix_tests'] == 852, 'six-label complete prefix coverage')
need(
    prefix['full_prefix_positive'] == [80, 23, 0],
    'one-, two-, three-digit prefix failures',
)
controls = load('controls')
need(controls['prefix_pin_checks'] == 55800, 'every unresolved band-60 phase pin')
need(controls['H2_pd_horizons'] == [135, 136], 'complete shallow-pd control horizons')
cones = load('weight_cone')
need(cones[0]['tests'] == cones[1]['tests'] == 694, 'cone domain')
need(
    cones[0]['failures'] == 3 and cones[0]['worst']['ratio'] == '405/383',
    'wide cone failure',
)
need(
    cones[1]['failures'] == 0
    and cones[1]['actual_outside_cone'] == 0
    and cones[1]['worst']['ratio'] == '1080/1099',
    'narrow cone finite pass',
)
comparison = load('current_comparison')['tests'][-1]
need(
    comparison['tested'] == 336 and comparison['failures'] == 0,
    'overshoot current cone',
)
marginal = load('marginal_correction')
need(
    marginal['prefix_correction_signs'] == dict(negative=18, zero=133, positive=20),
    'signed corrections',
)
need(
    marginal['prefix_pair_tests'] == 694
    and marginal['rankone_failures'] == 0
    and marginal['absolute_envelope_failures'] == 0,
    'finite marginal and absolute envelopes',
)
past = load('past_variance')
need(
    past['root_counts'] == [529, 491]
    and past['canonical_leaves'] == 1020
    and past['internal_nodes'] == 6521,
    'complete past-tree scope',
)
need(
    past['root_variance'] == past['sum_tree_variance'] == '259739/1020',
    'exact total variance',
)
need(
    Fraction(past['live_child_variance']) < 1
    and Fraction(past['mixed_future_overlap_variance']) < 1,
    'finite overlap observations',
)
failure = past['first_unconditional_cone_failure']
need(
    failure['rows'] == [23, 13] and failure['selected_parent_edges'] == 0,
    'unconditional balance failure scope',
)
certificates = load('variance_certificate')
need(
    all(c['tests'] == 12 and c['failures'] == 0 for c in certificates[:3]),
    'actual-past variance upper certificates',
)
need(
    Fraction(certificates[3]['profiles'][8]['scaled_upper_defect']) > 0,
    'all-word upper certificate fails at ell8',
)
path = load('path_variance')
need(path['blocks'] == 18 and path['last_ell'] == 54, 'complete pair path')
need(
    path['actual_weighted_error'] == path['marginal_positive_error'] == '0',
    'finite weighted errors',
)
need(
    0 < Fraction(path['total_upper']) < Fraction(2264, 10**13),
    'exact rational path upper bound',
)
tails = load('tail_weight')
need(
    [v['literal_integers'] for v in tails] == [166, 99, 16478],
    'independent transformed interval coverage',
)
print('All reported finite scopes and counterexamples checked.')
