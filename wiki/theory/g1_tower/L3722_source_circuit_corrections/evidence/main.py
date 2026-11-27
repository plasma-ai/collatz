"""Replay source circuits, complete overlap graphs and both exact norms.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3722_source_circuit_corrections/evidence/main.py

Allow one minute, one thread and 2 GiB. Default and --quick have identical
coverage. Uses L3721's exact affine and Gram helpers and L3717's Bareiss
solver. Inputs are original sources and primitive integer kernel vectors.
The 10978-cycle is checked by full sparse incidence and exact continuants,
not a dense solve. No cofinal estimate or arbitrary-support minimum is claimed.
"""

from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from source_circuits import circuits, correction, lifted, orbit, require
from checks import checker
from long_cycle import work as long_cycle


def compare(actual, expected, name):
    if isinstance(expected, dict):
        for key, value in expected.items():
            require(key in actual, f'{name}: required field {key}')
            compare(actual[key], value, f'{name}/{key}')
    elif isinstance(expected, list):
        require(len(actual) == len(expected), f'{name}: complete list')
        for i, (a, b) in enumerate(zip(actual, expected)):
            compare(a, b, f'{name}/{i}')
    elif isinstance(expected, str) and isinstance(actual, (int, Q)):
        require(actual == Q(expected), f'{name}: exact rational')
    else:
        require(actual == expected, f'{name}: exact witness')


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(100000)
    cases = json.loads((HERE / 'assets/circuits.json').read_text())
    require(len(cases) == 6, 'six source and control cases')
    for row in cases:
        xs = orbit(row['n'], row['N'], row['a'], row['c'])
        labels = lifted(xs, row['a'], row['c'])
        best = circuits(xs, labels)
        compare(best, row['best'], 'primitive four-column enumeration')
        for kind in ['source_even', 'source_odd']:
            if kind + '_correction' in row:
                result = correction(xs, labels, best[kind])
                compare(result, row[kind + '_correction'], 'full circuit correction')
        print(f'Source {row["n"]}, cut {row["N"]}: full circuits passed.', flush=True)
    row = long_cycle()
    require(
        row['source_equation'] == [-32256, 2113896960], 'long fixed-source equation'
    )
    require(
        row['order'] == 10978 and row['directions'] == 10977, 'all long-cycle vertices'
    )
    require(row['arm_lengths'] == [5488, 5489], 'both comparison arms')
    require(
        row['bidisk']
        and row['last_h_time'] == 15074
        and row['last_product_time'] == 15096,
        'bidisk support and complete terminal times',
    )
    require(row['gain_decade'] == -15142, 'exact positive source-closure gain decade')
    require(
        row['multiplier_norm'] + row['product_norm'] == row['actual_energy'],
        'both full norms retained',
    )
    require(
        Q(239165, 10000) < row['actual_energy'] < Q(119583, 5000),
        'exact long-cycle total-energy enclosure',
    )
    require(
        Q(5017, 5000) < row['multiplier_norm'] < Q(2509, 2500),
        'exact long-cycle multiplier-norm enclosure',
    )
    print('Long even circuit and both exact norms passed.', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
