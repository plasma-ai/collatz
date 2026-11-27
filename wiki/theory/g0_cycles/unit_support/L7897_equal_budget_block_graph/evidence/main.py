"""Check block graphs, rigidity laws and exact normalization controls.

The default run uses exact integer and rational arithmetic. It reconstructs
the declared q=47 and q=115 cycle classifications, block graphs, offset
counterexamples, support sets, modular repetition tests, 2769 numerator
cases and 10240 manufactured ordinary block cycles. Expected runtime is
under a minute in the repository environment. No finite domain supplies
an unknown unit source or proves the Collatz cycle assertion.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    adversarial_checks,
    block_graph,
    global_seed,
    order_padding,
    repeated_blocks,
    smooth_spread,
    transfer_checks,
)

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    guard_alive = False
    try:
        transfer_checks.require(False, 'deliberate optimization guard test')
    except AssertionError:
        guard_alive = True
    check.check('explicit arithmetic guards survive optimization', guard_alive)
    transfer = transfer_checks.run()
    orders = order_padding.run()
    graphs = block_graph.run()
    repeated = repeated_blocks.run()
    smooth = smooth_spread.run(repeated)
    global_cases = global_seed.run()
    adversarial = adversarial_checks.run()
    check.check(
        'ordinary nonrotation exchange with reduced conductor 295',
        transfer['exchange_counterexample']['q'] == 1753
        and transfer['exchange_counterexample']['reduced'] == 295,
    )
    check.check(
        'complete declared offset47 minimum domain',
        len(orders['q47_complete']['paths']) == 65
        and len(orders['q47_complete']['cycles']) == 8
        and {row['mean'] for row in orders['q47_complete']['cycles']}
        == {'7/4', '2', '18/7'}
        and orders['q47_complete']['maximal_mean_below_two'] == '7/4',
    )
    check.check('all retained finite block graphs', len(graphs) == 10)
    check.check(
        'numerator and manufactured ordinary cycle domains',
        repeated['numerator_bound_checks'] == 2769 and adversarial['cycles'] == 10240,
    )
    check.check(
        'global same-multiset coupling is offset-specific',
        global_cases['ternary']['q'] == 2617
        and global_cases['ternary_unit']['law']['rigid']
        and not global_cases['ternary_unit']['cycles'],
    )
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'exact.json').write_text(
        json.dumps(
            dict(
                transfer=transfer,
                orders=orders,
                graphs=graphs,
                repeated=repeated,
                smooth=smooth,
                global_cases=global_cases,
                adversarial=adversarial,
            ),
            indent=2,
        )
        + '\n'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
