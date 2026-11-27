"""Fixed-source recurrence witnesses and finite repair tests; no infinite supplier."""

from .arithmetic import require
from . import binary_blocks, recurrence_checks, recurrence_fixture
from . import recurrence_lifts, recurrence_returns, recurrence_scope
from . import recurrence_zero_tail


def run():
    scope = recurrence_scope.run()
    fixture = recurrence_fixture.run()
    lifts = recurrence_lifts.run()
    returns = recurrence_returns.run()
    zero_tail = recurrence_zero_tail.run()
    certificates = recurrence_checks.run(returns)
    binary = binary_blocks.run()
    require(
        fixture['D_x'] == 6 and fixture['D_y'] == 7, 'literal pre-merger full envelopes'
    )
    require(
        lifts['sources_with_postbit_minimum_window'] == 467
        and lifts['eligible_cut_count'] == 9647
        and len(lifts['hits']) == 1,
        'complete early-history test domain',
    )
    require(
        returns['slope_count'] == 1225
        and [len(r['events']) for r in returns['reports']]
        == [0, 160, 0, 0, 0, 0, 0, 0, 0, 11],
        'complete enlarged palette counts',
    )
    require(
        certificates['event_count'] == 171
        and certificates['checked_exact_edges'] == 156,
        'all observed rows have constant labels and paused output clocks',
    )
    require(
        zero_tail['sample_count'] == 256
        and zero_tail['eligible_pairs'] == 256
        and zero_tail['total_cuts'] == 11238
        and len(zero_tail['hits']) == 1,
        'complete released-word lift test domain',
    )
    require(
        all(r['k'] == 0 for r in zero_tail['canonical_coefficient_returns']),
        'no nonzero lift returns even to the canonical coefficient',
    )
    return dict(
        scope=scope,
        fixture=fixture,
        early_lifts=lifts,
        palette=returns,
        zero_tail=zero_tail,
        certificates=certificates,
        binary=binary,
    )
