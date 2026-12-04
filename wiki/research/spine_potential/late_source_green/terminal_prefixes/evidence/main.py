"""Reconstruct exact terminal-price obstructions and a compulsory-prefix packet.

Run with uv run --no-sync python <this path> from the repository root.
The full and --quick domains coincide: N615,h12..20; N615,h88,L16 with
all clocks m<104; and odd all-odd family exponents M1..41. All decisive
inequalities use integer fourth-root enclosures and rational arithmetic.
Expected runtime under one minute, single threaded and below 1 GiB.
Only ignored output/ is written; no diagnostic output is an evidence input.
The analytic arguments and all uniform open suppliers remain separate.
"""
from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    data = {}
    flags = ['-O'] if sys.flags.optimize else []
    helpers = {
        'exact_box_obstruction': 'box_obstruction',
        'exact_prefix_floor': 'exact_prefix_floor',
        'transfer_obstruction': 'transfer_obstruction',
    }
    for helper, product in helpers.items():
        result = output / (product + '.json')
        result.unlink(missing_ok=True)
        log_path = output / (helper + '.log')
        try:
            with log_path.open('w') as log:
                subprocess.run(
                    [sys.executable, *flags, str(HERE / 'util' / (helper + '.py'))],
                    check=True,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                )
            data[helper] = json.loads(result.read_text())
            checker.check(helper + ': exact obligations', True)
        except Exception as exc:
            checker.check(
                helper + ': exact obligations',
                False,
                f'{exc}; fresh details in {log_path}',
            )
    if len(data) != len(helpers):
        return checker.finish()
    boxes = data['exact_box_obstruction']['witnesses']
    checker.check(
        'all nine guarded upper-box obstructions',
        [(w['N'], w['h']) for w in boxes] == [(615, h) for h in range(12, 21)]
        and all(
            Fraction(w['total_required_lower']) > Fraction(27, 20)
            and [row['M'] for row in w['rows']] == list(range(1, 9))
            for w in boxes
        ),
    )
    packet = data['exact_prefix_floor']
    checker.check(
        'complete rational compulsory-prefix packet',
        (packet['N'], packet['h'], packet['L'], packet['eta_sum'])
        == (615, 88, 16, '134387/100000')
        and all(Fraction(row['support_upper']) < 0 for row in packet['rows'])
        and packet['earlier_clocks']['through'] == 103
        and Fraction(packet['earlier_clocks']['max_upper']) < Fraction(27, 20),
    )
    checker.check(
        'positive nonbase terminal retains its exact coefficient',
        [
            (row['M'], z['terminal'])
            for row in packet['rows']
            for z in row['positive_nonbase']
        ]
        == [(1, 4616)]
        and all(
            Fraction(z['coefficient_lower']) > 0
            for row in packet['rows']
            for z in row['positive_nonbase']
        )
        and 4616 // 2 // 2 // 2 == 577,
    )
    transfer = data['transfer_obstruction']
    checker.check(
        'moving all-odd source family and native controls',
        [row['M'] for row in transfer['capped_transfer']] == list(range(1, 42, 2))
        and Fraction(transfer['capped_transfer'][-1]['ratio_lower']) > 10000
        and transfer['minus_cycle_multiplier'] == '9/8'
        and sorted(transfer['CRT_example']['length_2_parity_word_counts'].values())
        == [38, 39]
        and set(transfer['retained_green_controls_scaled'])
        == {'13', '20', '27', '31', '63728127', '81809', '319804831'},
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
