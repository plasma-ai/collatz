"""Retained carry, ternary phase, inverse, and targeted-budget obligations.

Finite witnesses and complete symbolic certificates are separate obligations.
No search over an unbounded positive original is represented by these checks.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from . import native, paid_carry, recoding_inverse, recoding_pullback, targeted_budget
from .obligations import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def asset(name):
    return json.loads((ASSETS / name).read_text())


def carry():
    result = paid_carry.scan(14)
    require(result['tested'] == 32764, 'complete carry cylinders through length 14')
    require(result['price_checks'] == 32725, 'all applicable post-switch prices')
    large = result['events']['large_carry']
    require(
        (
            large['bits'],
            large['original'],
            large['R0'],
            large['output'],
            large['K'],
            large['B'],
        )
        == ('100', 572072, 58100, 209406, 0, '7'),
        'compact-carry counterexample',
    )
    unpaid = result['events']['zero_lift_rising_debt']
    require(
        (
            unpaid['bits'],
            unpaid['original'],
            unpaid['lift'],
            unpaid['previous_K'],
            unpaid['K'],
            unpaid['B'],
        )
        == ('00111011', 318445683233372, 0, 12, 16, '43773700'),
        'zero-lift count-debt counterexample',
    )
    paid_carry.controls()


def phase_table():
    rows = recoding_pullback.catalog()
    require(len(rows) == 36, 'complete distinct recoding phase rows')
    require(
        json.loads(json.dumps(rows)) == asset('ternary_clock_rows.json'),
        'retained phase certificate',
    )
    require(recoding_pullback.replay(rows) == 3584, 'literal guarded phase comparisons')
    for delta, words in recoding_pullback.WORDS.items():
        for bit, v in enumerate((88, 19)):
            start = delta * v - 4
            end, word, ones, deposit = native.word_data(start, 7)
            require(word == words[bit] and ones == 5, 'guarded recoding parity')
            require(deposit == 460 - delta * (8 + bit), 'recoding deposit identity')
            require(
                end == delta * ((243 * v - 8 - bit) // 128) - 4,
                'same canonical coordinate',
            )


def inverse_paths():
    result = recoding_inverse.certificate()
    require(
        json.loads(json.dumps(result)) == asset('greedy_inverse_paths.json'),
        'all symbolic inverse coefficient paths',
    )
    result = recoding_inverse.identities()
    require(result['checks'] == 30723, 'changed-word identity coverage')
    example = result['examples']['10_leaf']
    require(
        (example['original'], example['v'], example['A'], example['D'])
        == (572072, 30168, 192320, 256426),
        'terminal ternary leaf fixture',
    )


def inverse_prices():
    for generate, filename, count in (
        (recoding_inverse.repair, 'inverse_fixed_budget_cases.json', 24),
        (recoding_inverse.original_price, 'inverse_price_cases.json', 21),
    ):
        rows = generate()
        require(len(rows) == count, 'complete declared inverse price bank')
        require(
            all(row['result']['status'] != 'cap' for row in rows),
            'no exhausted state cap',
        )
        require(
            rows == asset(filename),
            'reconstructed inverse witnesses and exhaustive counts',
        )
    source, endpoint = 164394845129888, 77922172258686612
    word = '111110111101111101100111011111001111101100111'
    end, actual, ones, _ = native.word_data(source, len(word))
    require((end, actual, ones) == (endpoint, word, 34), 'literal changed-word merger')
    require(16 * source < 3524818885284956, 'merger paid relative to original')


def targeted_hb():
    rows = asset('targeted_hb_cases.json')
    require(len(rows) == 544, 'all selected targeted HB cases retained')
    for row in rows:
        bits = list(map(int, row['bits']))
        require(set(bits) <= {0, 1} and len(bits) == row['N'], 'binary witness domain')
        actual = targeted_budget.verify(row['r'], bits)
        for key in ('N', 'bits', 'r', 'R', 'k', 'U', 'V', 'debt_numerator', 'failure'):
            require(actual[key] == row[key], f'targeted witness field {key}')
        require(not actual['failure'], 'HB on the retained ordinary witness')
    require(max(row['N'] for row in rows[:512]) == 45, 'first targeted range')
    require(max(row['N'] for row in rows[512:]) == 65, 'long targeted range')
    # Validate the modular subset-sum minimizer against direct enumeration.
    for length in range(1, 8):
        for prefix in range(1, length + 1):
            for code in range(2**prefix):
                minimum, bits = targeted_budget.extend(prefix, code, length)
                candidates = []
                initial = [(code >> j) & 1 for j in range(prefix)]
                for suffix in product((0, 1), repeat=length - prefix):
                    word = ''.join(native.MAC[b] for b in initial + list(suffix))
                    candidates.append(native.residue(word))
                require(minimum == min(candidates), 'exact minimum-source completion')
                require(bits[:prefix] == initial, 'fixed prefix preserved by minimizer')
    require(Fraction(243, 128) ** 3 > 3, 'strict count-cone product margin')
