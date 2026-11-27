"""Replay paired blocks, complete ordinary histories and residual controls."""

import importlib
import json
from pathlib import Path
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        module = importlib.import_module('util.blocks')
        report = module.out
        checker.check('exact blocks and complete histories', True)
        checker.check(
            'finite scope',
            (
                report['stages'],
                report['word_length'],
                report['padding'],
                report['all_steps_replayed'],
                report['original_n_bits'],
                report['forced_upper_steering_events'],
                report['complete_original_steps_to_one'],
                report['complete_half_source_steps_to_one'],
                report['positive_original_lifts'],
            )
            == (24, 878, 14, 892, 895, 42, 5957, 5956, 23),
        )
        control = json.loads(
            (Path(__file__).parent / 'assets/ordinary_control.json').read_text()
        )
        checker.check(
            'literal original and complete cut depths',
            all(report[k] == control[k] for k in control),
        )
        checker.check('known guards absent', not report['known_guard_hits'])
        checker.check('quiet envelope', report['max_full_D_X_at_cuts'] <= 12)
        extension = importlib.import_module('util.extension').out
        checker.check(
            'length-30 extension and positive source payment',
            extension['stage']['ell'] == 30
            and extension['bare_prefix_lengths'] == [878, 945]
            and extension['least_original_half_source_lift'] == 88297290704602613173
            and not extension['stabilized_at_this_extension'],
        )
        ordinary = extension['new_ordinary']
        checker.check(
            'new fixed ordinary source and complete quiet cuts',
            ordinary['n_bits'] == 963
            and ordinary['pair_prefix_length'] == 959
            and ordinary['whole_forward_floor']
            and ordinary['all_full_input_cut_depths_at_most_12']
            and len(ordinary['cuts']) == 25
            and (ordinary['n_first_one_clock'], ordinary['h_first_one_clock'])
            == (5898, 5897),
        )
    except Exception as error:
        checker.check('exact replay', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
