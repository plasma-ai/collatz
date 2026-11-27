"""Run the finite fixtures for the complete-word source-payment repairs.

Both driver modes run this entire suite. All obligations raise on failure
even under python -O. No result is read from a cached output or scratch file.
The infinite claims rely on their written proofs, not these finite panels.
"""

from fractions import Fraction

from util import periodic_defects, quotient_payment, relays, source_payment


def require(condition, label):
    """Reject an exact check independently of optimization settings."""
    if not condition:
        raise RuntimeError(label)


def run_checks(check):
    """Reconstruct every declared panel from its mathematical inputs."""
    require(len(source_payment.check_E()) == 10, 'ten cutoff comparison sources')
    check.check('clock cutoff (8191 states) and 1800 endpoint comparisons', True)
    moments = source_payment.fresh_tests()
    first = moments['first_counterexample']
    require(first['M'] == 27, 'fresh-moment first reserve counterexample')
    require(first['first_triangle_failure'] == (3, 31, 25, 19, 15), 'moment cell')
    require(not moments['unclosed'], 'all 256 Mersenne traces must close')
    require(len(moments['symbolic_family_checks']) == 29, 'fresh-moment family')
    source_payment.free_windows()
    source_payment.controls()
    check.check(
        'fresh moments, source-height counterfamily, free windows and controls', True
    )

    cells = periodic_defects.transition_cells()
    require(cells[0]['source'] == 19559, 'canonical depth-three source')
    require(cells[0]['twice_weighted_boundary_jump'] == 27, 'depth-three switch')
    for shallow, expected in ((False, 5), (True, 4)):
        rows = periodic_defects.repeated_bound(64, shallow=shallow)
        first_level = next(r['d'] for r in rows if r['excludes_B'])
        require(first_level == expected, 'first exact repeated-word height exclusion')
    squares = periodic_defects.ramp_repeat_check()
    require(squares['max_optimistic_excess'] == 6, 'ramp repeated-span excess')
    floors = periodic_defects.ramp_all_block_floors()
    require(floors['floor_tests'] == 4096, 'all-memory real floors')
    require(floors['exact_word_valuation_tests'] == 64, 'integer word valuations')
    require(
        Fraction(floors['minimum_floor_ratio']) == Fraction(393, 64), 'floor minimum'
    )
    check.check(
        'repeated words, eight switch cells and 4096 full-block real floors', True
    )

    panel = quotient_payment.orbit_normalization()
    require(panel['tests'] == 22593, 'expanding odd-quotient panel size')
    require(panel['first_below_one']['M'] == 27, 'first normalized-floor witness')
    require(
        Fraction(panel['first_below_one']['normalized']) == Fraction(2048, 2187),
        'normalized quotient',
    )
    pd = quotient_payment.pd_source_27()
    require(pd['states'] == [91, 103], 'actual pd endpoint states')
    require(pd['full_envelopes'] == [6, 9], 'actual whole-future pd envelopes')
    require(pd['tail_reaches_one'] == 70, 'whole future closes at clock seventy')
    quotient_payment.switching_determinants()
    completions = quotient_payment.convergent_pd_cells()
    require(
        [row['tail_power'] for row in completions] == [926, 9530, 179414],
        'three reconstructed power-of-two completions',
    )
    ancestor = quotient_payment.late_ancestor_cell()
    require(
        (ancestor['original_source'], ancestor['original_B'], ancestor['entry_clock'])
        == (95, 7, 8),
        'late integer predecessor',
    )
    ramp = quotient_payment.actual_ramp()
    require(
        (
            ramp['source_bits'],
            ramp['exact_cells'],
            ramp['denominator_checks'],
            ramp['primitive_gcd_checks'],
        )
        == (2276, 992, 992, 31),
        'one source for the complete finite ramp panel',
    )
    primitive = quotient_payment.formal_primitive_floors()
    require(primitive['floor_tests'] == 4096, 'primitive real-floor panel')
    check.check(
        'late pd completions, exact denominators and primitive-content floors', True
    )

    relay = relays.run()
    require(
        (
            relay['unique_pd_head_relays'],
            relay['positive_q_relays'],
            relay['saturated_d_ge3'],
            relay['largest_saturated_depth'],
            relay['saturated_rho_ge3'],
        )
        == (65024, 7732, 311, 17, 0),
        'exact all-source pd relay panel',
    )
    directed = relays.direct_panel()
    require(
        directed['sources_tested'] == directed['pd_initial_heads'] == 76980,
        'directed saturation panel',
    )
    require(
        directed['counts_by_rho'] == {0: 66693, 1: 8009, 2: 1794, 3: 376, 4: 89, 5: 19},
        'directed panel counts',
    )
    expected = (
        (
            '3',
            912785407,
            '011110101100',
            Fraction(590295810358705651712, 15995353981724701),
        ),
        (
            '4',
            7833387007,
            '0111010110001110',
            Fraction(40564819207303340847894502572032, 744557647555337150701),
        ),
        (
            '5',
            13238271,
            '011100101010110',
            Fraction(37778931862957161709568, 10510100501),
        ),
    )
    for rho, original, gap, ratio in expected:
        row = directed['largest_excess_by_rho'][rho]
        require(
            row['source'] == original and row['gap'] == gap, 'complete relay witness'
        )
        require(Fraction(row['excess_ratio']) == ratio, 'exact relay excess comparison')
    check.check(
        'complete-future pd relay panels, including 76980 saturated sources', True
    )
