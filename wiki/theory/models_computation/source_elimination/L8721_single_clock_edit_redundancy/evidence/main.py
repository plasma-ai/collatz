"""Finite exact evidence for L8721; the unbounded argument is in _proof.md.

Run from the repository root with ``uv run --no-sync python`` followed by
this path, with optional Python ``-O`` before the path. Both invocations
run the full declared domains. Dependencies: stdlib, tools.Checker,
tools.evidence_parser, and this directory's util/arithmetic.py. The only
product is output/results.json. Expected runtime: under one minute.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
for ancestor in HERE.parents:
    if (ancestor / 'tools/core/harness.py').is_file():
        sys.path.insert(0, str(ancestor))
        break
else:
    raise RuntimeError('repository tools/core/harness.py not found')

from tools import Checker, evidence_parser
from util.arithmetic import (
    EvidenceFailure, affine, canonical, check_donor, control_replay,
    failure_controls, original, replay, require, trace, valuation,
)


def check_pair(rank: int, prefix: str, letter: str, inserted: bool,
               source: int) -> dict:
    i, unit, shift = original(rank)
    require(source > 0 and source % 2 == 1 and source % 3 == 0,
            'canonical incoming first-even shift')
    actual_word = prefix if inserted else prefix + letter
    incoming_word = prefix + letter if inserted else prefix
    meeting = replay(shift - 1, actual_word)
    require(replay(source - 1, incoming_word) == meeting,
            'literal native clock-edit meeting')
    price = canonical(source)
    require(replay(price - 1, 'O'*valuation(source, 3) + incoming_word)
            == meeting, 'canonical head meets literally')
    require(prefix.startswith('E') and letter == 'O',
            'canonical clock edit has nonempty first-E prefix and odd letter')
    j, r = len(prefix), prefix.count('O')
    power, offset, denominator = affine(prefix)
    numerator = offset + denominator
    require(numerator > 0 and numerator % power == 0,
            'positive integral odd-edit anchor')
    anchor = numerator//power
    require(replay(-anchor - 1, prefix) == -1, 'native negative clock anchor')
    e = j - r
    require(anchor + 1 <= 2**e, 'negative reverse clock bound')
    require(source == ((2*shift - anchor)//3 if inserted
                       else (3*shift + anchor)//2), 'clock-edit source identity')
    state = replay(shift - 1, prefix)
    require((shift + anchor) % denominator == 0,
            'integral original prefix shift')
    require(state + 1 == power*(shift + anchor)//denominator,
            'original state from negative anchor')
    donor = canonical(state + 1)
    k = valuation(anchor, 3)
    require(k >= (2 if inserted else 1), 'canonical clock-anchor valuation')
    row = {'R': rank, 'i': i, 'w': unit, 'U': shift, 'U_source': source,
           'A': prefix, 'actual_word': actual_word,
           'incoming_word': incoming_word, 'Q': price,
           'meeting': meeting, 'a': anchor, 'k': k,
           'paying': price < rank, 'odd_only_clock': j,
           'odd_only_state': state, 'Q_star': donor,
           'operation': 'insertion' if inserted else 'deletion'}
    if not inserted and k <= i:
        h = anchor//3**k
        require(price == 2**(k-1)*(3**(i+1-k)*unit + h),
                'exact low-valuation deletion price')
        require(price > rank, 'low-valuation deletion cannot pay')
        row['case'] = 'nonpaying_deletion_low'
        return row
    if k >= i:
        v = (shift + anchor)//(denominator * 3**i)
        require(v > 0 and donor <= 2**(i+r)*v < rank,
                'high-valuation original-rank bound')
        row['case'] = 'insertion_high' if inserted else 'deletion_high'
    else:
        require(inserted and k >= 2, 'remaining low case is insertion')
        h = anchor//3**k
        v = (shift + anchor)//(denominator * 3**k)
        require(v % 3 != 0, 'low-valuation insertion unit')
        require(price == 2**(k-1)*(2**(j+1)*v - 3*h),
                'exact low insertion source price')
        require(donor == 2**(k+r)*v, 'exact low insertion donor price')
        require(3*h < 2**(r+1)*(2**e - 1)*v and donor < price,
                'low insertion donor below source')
        row['case'] = 'insertion_low'
    if price < rank:
        require(check_donor(rank, state) == donor,
                'paying clock edit has stated odd-only donor')
    else:
        require(donor % 2 == 0 and donor % 3 != 0,
                'nonpaying algebra fixture still has canonical odd-only donor')
        require(replay(donor - 1, 'O'*valuation(state + 1, 3)) == state,
                'nonpaying algebra fixture literal donor')
    return row


def scan() -> dict:
    limit, clocks = 200000, 80
    counts = {'originals': 0, 'examined_edits': 0, 'canonical_E_edits': 0,
              'canonical_O_edits': 0, 'paying_insertions': 0,
              'paying_deletions': 0, 'low_valuation_insertions': 0,
              'high_valuation_insertions': 0}
    for rank in range(4, limit + 1, 4):
        if rank % 3 == 0:
            continue
        i, _, shift = original(rank)
        _, word = trace(shift - 1, clocks + 1)
        counts['originals'] += 1
        power, offset, denominator = 1, -1, 1
        for j in range(clocks + 1):
            prefix = word[:j]
            for inserted, letter in ((True, 'E'), (True, 'O'),
                                     (False, word[j])):
                counts['examined_edits'] += 1
                if letter == 'E':
                    numerator = (2*power*shift + offset if inserted
                                 else power*shift - offset)
                    divisor = power if inserted else 2*power
                else:
                    anchor_numerator = offset + denominator
                    numerator = (2*power*shift - anchor_numerator if inserted
                                 else 3*power*shift + anchor_numerator)
                    divisor = 3*power if inserted else 2*power
                if numerator <= 0 or numerator % divisor != 0:
                    continue
                source = numerator//divisor
                if source % 2 == 0 or source % 3 != 0:
                    continue
                counts['canonical_' + letter + '_edits'] += 1
                row = check_pair(rank, prefix, letter, inserted, source)
                if row['paying']:
                    counts['paying_insertions' if inserted
                           else 'paying_deletions'] += 1
                    if inserted:
                        counts['low_valuation_insertions' if row['k'] < i
                               else 'high_valuation_insertions'] += 1
            if word[j] == 'O':
                power *= 3
                offset = 3*offset + denominator
            denominator *= 2
    require(counts == {
        'originals': 33334, 'examined_edits': 8100162,
        'canonical_E_edits': 0, 'canonical_O_edits': 26831,
        'paying_insertions': 1388, 'paying_deletions': 19,
        'low_valuation_insertions': 0, 'high_valuation_insertions': 1388},
        'complete declared clock-edit scan counts')
    return {'rank_max': limit, 'common_prefix_clock_min': 0,
            'common_prefix_clock_max': clocks, 'counts': counts}


def fixtures() -> dict:
    inputs = (
        (484, 'E'*6, True, 705, 470, 8, True),
        (8036, 'EEEEEOEEEE', False, 27297, 5392, 16, True),
        (152, 'E'*6, True, 321, 214, 4, False),
        (20, 'E'*2, False, 69, 46, 8, False),
    )
    rows, controls = [], []
    for rank, prefix, inserted, source, price, donor, paying in inputs:
        row = check_pair(rank, prefix, 'O', inserted, source)
        require((row['Q'], row['Q_star'], row['paying'])
                == (price, donor, paying), 'fixed clock-edit fixture')
        _, suffix = trace(row['meeting'], 8)
        require(replay(row['U'] - 1, row['actual_word'] + suffix)
                == replay(source - 1, row['incoming_word'] + suffix),
                'clock-edit common suffix fixture')
        row['common_suffix'] = suffix
        rows.append(row)
        if paying:
            for multiplier, constant in ((3, -1), (5, 1)):
                actual = control_replay(row['U'] - 1, row['actual_word'],
                                        multiplier, constant)
                incoming = control_replay(source - 1, row['incoming_word'],
                                          multiplier, constant)
                require(not (actual['native'] and incoming['native']
                             and actual['endpoint'] == incoming['endpoint']),
                        'literal changed-map clock-edit control')
                controls.append({'R': rank, 'map': [multiplier, constant],
                                 'actual': actual, 'incoming': incoming})
    require(rows[0]['meeting'] == rows[0]['odd_only_state'] == 17,
            'insertion donor can meet at same actual clock')
    require(rows[1]['meeting'] == 80 and rows[1]['odd_only_state'] == 53,
            'deletion donor precedes actual edited step')
    require(rows[2]['case'] == 'insertion_low' and not rows[2]['paying'],
            'low insertion algebra fixture is explicitly nonpaying')
    require(rows[3]['case'] == 'nonpaying_deletion_low',
            'excluded low deletion valuation fixture')
    require([(row['actual']['endpoint'], row['incoming']['endpoint'])
             for row in controls[:2]] == [(17, 16), (17, 28)],
            'fixed insertion changed-map endpoints')
    require(all(not row['actual']['native'] and not row['incoming']['native']
                and row['actual']['position'] == row['incoming']['position'] == 6
                for row in controls[2:]), 'fixed deletion control parity failure')
    return {'cases': rows, 'controls': controls}


def empty_prefixes() -> dict:
    checked = 0
    for i in range(2, 14):
        for unit in range(1, 1000, 2):
            if unit % 3 == 0:
                continue
            shift = 3**i * unit
            require(((shift + 1)//2) % 3 != 0 and (2*shift - 1) % 3 != 0,
                    'empty-prefix even shifts are not 3-divisible')
            require((3*shift) % 2 != 0 and (2*shift//3) % 2 == 0,
                    'empty-prefix odd shifts fail integrality or oddness')
            checked += 1
    require(checked == 3996, 'empty-prefix finite domain')
    return {'i_min': 2, 'i_max': 13, 'w_below': 1000,
            'originals': checked, 'canonical_edits': 0}


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    report = {'claim': 'L8721', 'arithmetic': 'exact integers', 'groups': {}}
    for name, action in (
        ('explicit_failure_controls', failure_controls),
        ('empty_prefix_controls', empty_prefixes),
        ('original_clock_edit_scan', scan),
        ('valuation_fixtures_and_controls', fixtures),
    ):
        try:
            report['groups'][name] = action()
        except EvidenceFailure as error:
            checker.check(name, False, str(error))
            report['groups'][name] = {'failure': str(error)}
        else:
            checker.check(name, True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
