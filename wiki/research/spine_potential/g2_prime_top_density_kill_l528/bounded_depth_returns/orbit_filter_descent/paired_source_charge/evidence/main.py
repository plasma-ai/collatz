"""Exact finite replay for L4542-L4546 and the paid-source charge.

Run with uv run --no-sync python followed by this file's repository path.
Default coverage: 1500 native-source readouts of 50 steps; two frozen ordinary
fixtures and ten truncated lifts; five finite coefficient boxes; 120000
native prefix transplants; 18514 non-surplus inverse paths; explicit guard
and return witnesses; and 76260 formal tape positions. Arithmetic is exact
integer/Fraction arithmetic. Expected runtime is under two minutes, memory
under 1 GiB. The infinite theorems require the accompanying proofs. No cached
success or private path is read, and every obligation survives python -O.
"""

import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import readout, actual_lags, finite_covers, charge, formal_lag

BASE = Path(__file__).resolve().parent


def readout_cases():
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for n in range(1, 501):
            readout.ordinary_test(n, 50, q, c)


def actual_pairs():
    expected = [(2499, 50, 16568, 4402, [137]), (4092, 69, 26902, 6288, [-140, -139])]
    early_visits = [(4062, 4065), (1601, 1509)]
    return_bounds = [[(1198, 8384)], [(5166, 32494), (5616, 39168)]]
    frozen = [
        [(96, 118), (193, 337), (385, 725), (769, 1259), (1537, 2945)],
        [(99, 121), (193, 272), (388, 605), (771, 1343), (1537, 2820)],
    ]
    for index, (label, want) in enumerate(zip(['a', 'b'], expected)):
        data = json.loads((BASE / 'assets' / f'forced_pair_{label}.json').read_text())
        tape = list(map(int, data['tape']))
        if not all(e in (0, 1) for e in tape):
            raise ValueError('nonbinary fixture')
        n, _, _ = readout.readout(tape)
        row = actual_lags.examine(n, tape, data['bursts'])
        got = (
            row['bits'],
            row['checked_forced_bursts'],
            row['cycle_start'],
            row['first_forward_floor'],
            [r['lag'] for r in row['recurrent_lags']],
        )
        if got != want:
            raise ValueError(f'fixed-source record mismatch {label}: {got}')
        if tuple(r['last_visit'] for r in row['early_lags']) != early_visits[index]:
            raise ValueError('early lag last visits changed')
        bounds = [
            (r['max_selected_gap'], r['first_complete_E'])
            for r in row['recurrent_lags']
        ]
        if bounds != return_bounds[index]:
            raise ValueError('complete return envelopes changed')
        for cut, want_cut in zip([96, 192, 384, 768, 1536], frozen[index]):
            cut_row = readout.frozen_test(tape, cut)
            got_cut = (
                cut_row['first_readout_failure'],
                cut_row['first_forward_floor_failure'],
            )
            if got_cut != want_cut:
                raise ValueError(f'frozen-source record mismatch: {got_cut}')
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        actual_lags.native_return_checks(q, c)


def covers():
    for q, c, languages in [
        (3, 1, ['no00', 'no000', 'D23']),
        (3, -1, ['no00']),
        (5, 1, ['no00']),
    ]:
        for language in languages:
            row = finite_covers.closed_core(q, c, language)
            if (
                q == 3
                and c == 1
                and row['candidates']
                != {'no00': 30952, 'no000': 46428, 'D23': 61904}[language]
            ):
                raise ValueError('coefficient box size changed')
            if language == 'D23' and (row['core'], row['maximum_output_odd_run']) != (
                90,
                4,
            ):
                raise ValueError('D23 positive control changed')


def predecessors():
    charge.prefix_tests()
    row = charge.predecessor_tests()
    if row['checked_non_surplus'] != 18514:
        raise ValueError('inverse scope changed')
    charge.surplus_guard()
    charge.return_obstruction()


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    checks = [
        ('ordinary source readout and native controls', readout_cases),
        (
            'frozen ordinary sources, full envelopes and actual lag controls',
            actual_pairs,
        ),
        ('finite forbidden-word cores and D23 positive control', covers),
        ('original-prefix freezing, odd surplus and paid guard', predecessors),
        ('formal bounded-lag envelope separation', formal_lag.run),
    ]
    for label, check in checks:
        try:
            check()
        except (ArithmeticError, ValueError, KeyError, IndexError) as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
