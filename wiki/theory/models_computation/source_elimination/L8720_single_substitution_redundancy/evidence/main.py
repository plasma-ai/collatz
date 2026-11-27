"""Finite exact evidence for L8720; the unbounded argument is in _proof.md.

Run from the repository root with ``uv run --no-sync python`` followed by
this path, with optional Python ``-O`` before the path. Both invocations
run the full declared domains. Dependencies: stdlib, tools.Checker,
tools.evidence_parser, and this directory's util/arithmetic.py. The only
product is output/results.json. Expected runtime: under one minute.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from itertools import product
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


def check_pair(rank: int, prefix: str, letter: str, source: int) -> dict:
    i, unit, shift = original(rank)
    j, r = len(prefix), prefix.count('O')
    require(j >= 1 and prefix.startswith('E'), 'retained first E')
    require(source > 0 and source % 2 == 1 and source % 3 == 0,
            'canonical incoming first-even shift')
    alternate = 'O' if letter == 'E' else 'E'
    actual_word, incoming_word = prefix + letter, prefix + alternate
    meeting = replay(shift - 1, actual_word)
    require(replay(source - 1, incoming_word) == meeting,
            'literal native substitution meeting')
    price = canonical(source)
    require(replay(price - 1, 'O'*valuation(source, 3) + incoming_word)
            == meeting, 'canonical head meets literally')
    power, offset, denominator = affine(prefix)
    anchor_numerator = offset + denominator//2
    require(anchor_numerator >= 0 and anchor_numerator % power == 0,
            'nonnegative integral substitution anchor')
    anchor = anchor_numerator // power
    expected_source = ((shift - 2*anchor)//3 if letter == 'E'
                       else 3*shift + 2*anchor)
    require(source == expected_source, 'substitution source identity')
    row = {'R': rank, 'i': i, 'w': unit, 'U': shift, 'U_source': source,
           'A': prefix, 'actual_word': actual_word,
           'incoming_word': incoming_word, 'Q': price,
           'meeting': meeting, 'a': anchor, 'paying': price < rank}
    if price >= rank:
        return row
    if anchor == 0:
        require(prefix == 'E' and letter == 'E' and price == rank//2,
                'exact EE/EO exception')
        row['case'] = 'half_source_exception'
        return row
    require(prefix.endswith('E'), 'negative anchor ends with E')
    shorter = prefix[:-1]
    s, even_count = j - 1, j - 1 - r
    require(replay(-anchor - 1, shorter) == -1, 'negative integer anchor')
    require(anchor + 1 <= 2**even_count, 'negative reverse bound')
    state = replay(shift - 1, shorter)
    require(state % 2 == 0, 'earlier actual state is even')
    require((shift + anchor) % 2**s == 0, 'integral actual shifted state')
    require(state + 1 == power*(shift + anchor)//2**s,
            'actual state from negative anchor')
    k = valuation(anchor, 3)
    require(k >= (2 if letter == 'E' else 1), 'canonical anchor valuation')
    donor = check_donor(rank, state)
    if letter == 'O':
        require(k >= i + 1, 'paying O-to-E high valuation')
    if k >= i:
        v = (shift + anchor)//(2**s * 3**i)
        require(v > 0 and donor <= 2**(i+r)*v < rank,
                'high-valuation original-rank comparison')
        category = 'E_to_O_high' if letter == 'E' else 'O_to_E_high'
    else:
        require(letter == 'E' and k >= 2, 'only E-to-O low valuation')
        h = anchor//3**k
        v = (shift + anchor)//(2**s * 3**k)
        require(v % 3 != 0 and even_count >= 4, 'low-valuation units')
        require(price == 2**(k-1)*(2**s*v - 3*h), 'low exact source price')
        require(donor == 2**(k+r)*v, 'low exact donor price')
        require(3*h < 2**r*(2**even_count - 2)*v,
                'low-valuation strict anchor bound')
        require(donor < price, 'low-valuation donor pays source')
        category = 'E_to_O_low'
    row.update({'case': category, 'k': k, 'earlier_clock': s,
                'earlier_state': state, 'Q_star': donor})
    return row


def formal_prefixes() -> dict:
    counts = Counter()
    for length in range(1, 16):
        for tail in product('EO', repeat=length - 1):
            prefix = 'E' + ''.join(tail)
            power, offset, denominator = affine(prefix)
            numerator = offset + denominator//2
            require(numerator >= 0, 'formal anchor nonnegative')
            if numerator == 0:
                require(prefix == 'E', 'unique zero formal anchor')
                counts['zero'] += 1
            elif numerator % power == 0:
                anchor = numerator//power
                require(prefix.endswith('E'), 'integral anchor terminal E')
                require(replay(-anchor - 1, prefix[:-1]) == -1,
                        'formal native negative predecessor')
                require(anchor + 1 <= 2**prefix[:-1].count('E'),
                        'formal reverse magnitude bound')
                counts['positive_integral'] += 1
            else:
                counts['nonintegral'] += 1
    expected = {'zero': 1, 'positive_integral': 386, 'nonintegral': 32380}
    require(dict(counts) == expected, 'formal prefix counts')
    return {'max_length': 15, 'counts': dict(counts)}


def scan(ranks, clocks: int) -> dict:
    counts = Counter({name: 0 for name in
                      ('originals', 'tested', 'native_canonical', 'paying',
                       'exception', 'redundant')})
    cases = Counter()
    for rank in ranks:
        _, _, shift = original(rank)
        _, word = trace(shift - 1, clocks)
        power, offset = 1, -1
        counts['originals'] += 1
        for j, letter in enumerate(word):
            if j >= 1:
                counts['tested'] += 1
                numerator_h = offset + 2**(j-1)
                if letter == 'E':
                    numerator = power*shift - 2*numerator_h
                    denominator = 3*power
                else:
                    numerator = 3*power*shift + 2*numerator_h
                    denominator = power
                if numerator > 0 and numerator % denominator == 0:
                    source = numerator//denominator
                    if source % 2 == 1 and source % 3 == 0:
                        counts['native_canonical'] += 1
                        row = check_pair(rank, word[:j], letter, source)
                        if row['paying']:
                            counts['paying'] += 1
                            cases[row['case']] += 1
                            counts['exception' if row['a'] == 0
                                   else 'redundant'] += 1
            if letter == 'O':
                power *= 3
                offset = 3*offset + 2**j
    return {'clocks': clocks, 'counts': dict(counts), 'cases': dict(cases)}


def rank_scan() -> dict:
    result = scan((rank for rank in range(4, 30001, 4) if rank % 3), 64)
    require(result['counts'] == {
        'originals': 5000, 'tested': 315000, 'native_canonical': 6915,
        'paying': 2574, 'exception': 2499, 'redundant': 75},
        'rank-bounded scan counts')
    require(result['cases'] == {'half_source_exception': 2499,
                               'E_to_O_low': 26, 'E_to_O_high': 49},
            'rank-bounded valuation cases')
    return {'rank_max': 30000, **result}


def height_scan() -> dict:
    ranks = (2**i*w for i in range(2, 14)
             for w in range(1, 1000, 2) if w % 3)
    result = scan(ranks, 80)
    require(result['counts'] == {
        'originals': 3996, 'tested': 315684, 'native_canonical': 5527,
        'paying': 2011, 'exception': 1998, 'redundant': 13},
        'height-and-unit scan counts')
    return {'i_min': 2, 'i_max': 13, 'w_below': 1000, **result}


def fixtures() -> dict:
    inputs = (
        (4, 'E', 'E', 3, 2, None),
        (152, 'E'*7, 'E', 129, 86, 4),
        (1252, 'E'*7, 'E', 897, 598, 20),
        (7223524, 'E'*19, 'O', 49283073, 6489952, 28),
    )
    rows = []
    controls = []
    for rank, prefix, letter, source, price, donor in inputs:
        row = check_pair(rank, prefix, letter, source)
        require(row['paying'] and row['Q'] == price, 'fixed source fixture')
        require(row.get('Q_star') == donor, 'fixed donor fixture')
        _, suffix = trace(row['meeting'], 8)
        require(replay(row['U'] - 1, row['actual_word'] + suffix)
                == replay(source - 1, row['incoming_word'] + suffix),
                'arbitrary-common-suffix fixture')
        row['common_suffix'] = suffix
        rows.append(row)
        if rank in (152, 7223524):
            for multiplier, constant in ((3, -1), (5, 1)):
                actual = control_replay(row['U'] - 1, row['actual_word'],
                                        multiplier, constant)
                incoming = control_replay(source - 1, row['incoming_word'],
                                          multiplier, constant)
                require(actual['native'] and incoming['native']
                        and actual['endpoint'] != incoming['endpoint'],
                        'literal changed-map endpoint control')
                controls.append({'R': rank, 'map': [multiplier, constant],
                                 'actual': actual, 'incoming': incoming})
    require([row['case'] for row in rows] == [
        'half_source_exception', 'E_to_O_low', 'E_to_O_high', 'O_to_E_high'],
        'fixtures cover exception and all paying valuation cases')
    require([(row['actual']['endpoint'], row['incoming']['endpoint'])
             for row in controls] == [(2, 1), (2, 3), (46, 47), (78, 47)],
            'fixed changed-map control values')
    return {'cases': rows, 'controls': controls}


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    report = {'claim': 'L8720', 'arithmetic': 'exact integers', 'groups': {}}
    for name, action in (
        ('explicit_failure_controls', failure_controls),
        ('formal_first_E_prefixes', formal_prefixes),
        ('original_rank_scan', rank_scan),
        ('height_and_unit_scan', height_scan),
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
