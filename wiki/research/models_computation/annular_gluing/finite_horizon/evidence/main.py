"""Exact finite-horizon evidence, not a proof of either universal supplier.

From the repository root: uv run --no-sync python <this file>.
Default: the orbit forest of all odd starts below 2**20, the named families,
four integer controls, two rational controls, and exact counterexamples.
--quick reduces the forest to starts below 2048; all fixed witnesses remain.
Expect a few minutes and below 2 GiB for the full run. Integer and Fraction
arithmetic decide every obligation. Outputs are disposable, never inputs.
"""

from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from util import checks, horizon, reset, window


def laws():
    """Check the defect bound and the zero-defect implication on exact inputs."""
    cases = list(range(1, 2048, 2)) + [
        204447, 29298405119, 1136939359903,
        35140604398799008052524135, 52832768957887423,
    ]
    counts = {}
    for c in (8, 12, 16):
        events = 0
        for n in cases:
            s, a = horizon.step(n)
            lam = horizon.local(n, c)[0]
            x = horizon.local_x(n, c)
            checks.require(0 <= lam <= 9*horizon.horizon(n, c), 'local rank bound')
            checks.require(0 <= x <= 9*(c+1), 'positive defect size')
            checks.require(x == 0 or a == 1, 'positive defect needs valuation one')
            if n > 1 and x == 0:
                checks.require(horizon.rank(s, c) < horizon.rank(n, c),
                               'zero defect gives immediate rank descent')
            events += x > 0
        counts[c] = dict(cases=len(cases), positive_defects=events)
    checks.require(horizon.local_x(1, 8) == 0, 'terminal defect is zero')
    charts = []
    for start in (7, 11):
        n, j, length, seen = start, start.bit_length()-1, 0, set()
        while n.bit_length()-1 == j:
            checks.require(n not in seen, 'naive chart has no internal cycle')
            seen.add(n)
            n, _ = horizon.step(n)
            length += 1
        charts.append((length, n, (1 << length)*n))
    checks.require(charts == [(1, 11, 22), (1, 17, 34)], 'naive gluing witness')
    data = dict(local_cases=counts, naive_charts=charts,
                affine=horizon.algebra(), families=horizon.families(),
                controls=horizon.controls(), banks=horizon.banks(),
                event_witnesses=horizon.witnesses(),
                last_bursts=horizon.structured())
    runs = data['event_witnesses']['(29298405119, 12, 19)']['runs']
    checks.require([(r['start'], r['n']) for r in runs[:3]] ==
                   [(0, 29298405119), (4, 148323175919), (8, 375443039047)],
                   'event-run integer addresses increase')
    checks.require([r['start'] for r in runs if r['record'] == 3077] ==
                   [8, 53, 74, 86, 107, 110, 139], 'one future address is charged repeatedly')
    checks.require([row['max_last_burst'] for row in data['last_bursts'].values()] ==
                   [5, 4, 5], 'short final bursts on the three long-word witnesses')
    return data


def fixed_windows():
    data = dict(battery=window.endpoint_battery(),
                controls=window.control_factors(),
                small_rational=window.rational_control(),
                failed_window=window.barrier_cases(),
                polynomial_policy=window.policy_bounds(),
                core=window.finite_core(),
                large_rational=window.large_rational_control(),
                logarithmic_policy=window.core_policy_bounds(),
                reset_family=reset.run())
    for label, row in data['battery'].items():
        if not label.startswith('('):
            checks.require(not row['failures'], 'named integer endpoint test '+label)
            checks.require(not row['growth_failures'], 'named integer growth test '+label)
    r = data['large_rational']
    checks.require((r['T'], r['A'], r['lambda0'], r['endpoint_lambda'], r['gain'],
                    r['scaled_X'], r['future_arg'], r['future_budget']) ==
                   (66, 90, 300, 441, 495, 54, 129, 201), 'large rational witness')
    checks.require(not r['P_descends'] and not r['endpoint_descends'],
                   'large rational fails both rank suppliers')
    checks.require(r['cylinder_bits'] == 292 and r['lift_horizon'] == 2326 and
                   r['lift_scaled_X'] == 0 and r['lift_immediate_rank_drop'],
                   'least integer cylinder lift changes the horizon')
    for row in data['reset_family']['cases']:
        checks.require(not row['positive_events'], 'reset prefix has no positive defects')
        checks.require(all(point['X'] == 0 for point in row['boundaries']),
                       'reset boundaries have no positive defects')
    return data


def forest(quick):
    bound = 1 << (11 if quick else 20)
    result = window.endpoint_scan(bound)
    checks.require(result['endpoint_failures'] == 0, 'finite forest endpoint supplier')
    checks.require(result['growth_failure_count'] == 0, 'finite forest growth supplier')
    if not quick:
        checks.require((result['distinct'], result['events'], result['core_avoiding_events'])
                       == (832482, 5412, 4242), 'full forest coverage')
        checks.require(result['largest_gain_rate'] ==
                       dict(n=3711, endpoint=395, T=61, gain=101, minimum=47),
                       'full forest exact extremal witness')
    return result


def run(group=None):
    parser = evidence_parser(__doc__)
    if group is None:
        parser.add_argument('--select', choices=['all', 'L5007', 'L5008', 'L5009', 'L5010'],
                            default='all')
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    chosen = group if group is not None else args.select
    outer = Checker()
    try:
        data = {}
        if chosen in ('all', 'L5007'):
            data['laws'] = laws()
            outer.check('finite-horizon laws and exact controls', checks.checker.passed)
        if chosen in ('all', 'L5008', 'L5009'):
            data['fixed_windows'] = fixed_windows()
            outer.check('fixed integer and rational window tests', checks.checker.passed)
            data['forest'] = forest(args.quick)
            outer.check('declared finite orbit forest', checks.checker.passed)
        if chosen in ('all', 'L5010'):
            data['coarse_counterexample'] = window.coarse_failure()
            outer.check('coarse inequality is false at the retained integer', checks.checker.passed)
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir/(chosen+'.json')).write_text(json.dumps(data, indent=2)+'\n')
    except Exception as exc:
        outer.check('all selected obligations complete', False,
                    type(exc).__name__+': '+str(exc))
    return outer.finish()


if __name__ == '__main__':
    raise SystemExit(run())
