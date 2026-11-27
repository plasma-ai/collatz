"""Exact replay of the four fixed-integer-anchor rational counterexamples."""

import json
from pathlib import Path
from util.shell_checks import rational_check
from util.deep_sources import require


def run_checks():
    assets = Path(__file__).resolve().parent.parent / 'assets'
    expected = {
        32428961494589: (3316597, 230, 238, 238, 354, 346, 15, 967, 20, 24),
        102328708446629: (3488477, 232, 239, 240, 354, 347, 4, 997, 20, 24),
    }
    output = {}
    for name in ('rational_buffer', 'rational_bridge'):
        inputs = json.loads((assets / (name + '.json')).read_text())
        require(len(inputs) == 2, 'exactly two specified anchor inputs')
        require(
            {int(row['z']) for row in inputs} == set(expected), 'declared anchor domain'
        )
        rows = [rational_check(row) for row in inputs]
        if name == 'rational_bridge':
            for row in rows:
                actual = tuple(
                    row[key]
                    for key in (
                        'source_floor',
                        'denominator_power',
                        's',
                        'T',
                        'A',
                        'H',
                        'gain',
                        'lambda0',
                    )
                )
                empty = row['first_empty_binary']
                actual += (empty['prefix_length'], empty['valuation'])
                require(
                    actual == expected[int(row['z'])], 'exact bounded-run witness table'
                )
                require(row['max_one_run'] <= 4, 'declared bounded one-run property')
                require(empty['annulus'] == 21, 'original source annulus')
                require(
                    all(n['first'] == 1 for n in row['neighbors']),
                    'neighbor immediate drops',
                )
        output[name] = rows
    return output
