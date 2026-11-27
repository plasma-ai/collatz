"""Rebuild fixed-seed padding, height/count bounds and coupled controls.

The full default check includes first descent for every odd start through
2083333, rational logarithm bounds, all declared padding and shuffle domains,
exact conductor tests and literal scaled-offset controls. These computations
prove no source-conditioned selector and confer no independent tier.
"""

from pathlib import Path
import json
from util import mean_padding, padding_barrier
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    for module in (mean_padding, padding_barrier):
        alive = False
        try:
            module.check(False, 'deliberate guard test')
        except AssertionError:
            alive = True
        check.check(f'{module.__name__} guards survive optimization', alive)
    padding = mean_padding.run()
    barriers = padding_barrier.run()
    (output / 'exact.json').write_text(
        json.dumps(dict(padding=padding, barriers=barriers), indent=2, default=str)
        + '\n'
    )
    check.check(
        'all declared distributed padding domains',
        [
            (padding[z]['tests'], padding[z]['hit_count'])
            for z in ('T1', 'R47', 'offset47', 'M5', 'M17', 'F13', 'F17')
        ]
        == [(8, 8), (494, 0), (494, 0), (44, 0), (6434, 0), (164, 0), (164, 0)],
    )
    check.check(
        'primitive-prime overlap is literal but not a junction',
        padding['overlap']['p'] == 131
        and padding['overlap']['firstW'] == 65
        and padding['overlap']['firstZ'] == 11
        and padding['overlap']['Z'] != 7 * padding['overlap']['W'],
    )
    check.check(
        'first descent through the declared limit',
        barriers['first_descent']['checked_odd_starts'] == 1041666
        and barriers['first_descent']['max_steps_to_first_descent'] == 141,
    )
    check.check(
        'exact height thresholds',
        [r['required_source_height_power_of_two'] for r in barriers['arc_thresholds']]
        == [23, 2849786],
    )
    check.check(
        'all finite word-count cases',
        barriers['candidate_counts']['finite_parameter_pairs'] == 363,
    )
    check.check(
        'all nontrivial shuffle controls remain nonintegral',
        all(
            not record['hits']
            for name, record in barriers['shuffles'].items()
            if 'permutations' in record and name != 'T1'
        ),
    )
    check.check(
        'complete coupled control domains',
        [
            r['ordered_pairs']
            for r in barriers['coupled'].values()
            if 'ordered_pairs' in r
        ]
        == [400, 400, 3600, 9, 3136, 400, 900]
        and all(
            not r['hits'] for r in barriers['coupled'].values() if 'ordered_pairs' in r
        ),
    )
    check.check(
        'one-prime repair still fails the whole conductor',
        not barriers['mod_seven']['paired_integral'],
    )
    check.check(
        'scaled support correction keeps normalized denominator 47',
        barriers['scaling']['normalized_47_valuation'] == -1
        and set(barriers['scaling']['seed_support'])
        <= set(barriers['scaling']['source_state_support']),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
