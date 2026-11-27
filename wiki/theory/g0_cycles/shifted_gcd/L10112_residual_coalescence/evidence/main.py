"""Replay the complete dyadic covers for L10112.

From the repository root:
  uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/evidence/main.py

The adjacent assets/residual_covers.json is the only input. Exact integers
and Fractions verify every cylinder; no discovery code is imported. Expected
runtime is below one second, with no output files. All checks survive -O.
"""

import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
ASSET = Path(__file__).resolve().parent / 'assets' / 'residual_covers.json'


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)


def v2(value):
    require(value != 0, 'nonzero valuation input')
    return (abs(value) & -abs(value)).bit_length() - 1


def physical(linear, constant, word):
    """Replay n -> (3n+5)/2^e on every point of an affine cylinder."""
    for exponent in word:
        require(exponent > 0 and exponent % 3 == 1, 'permitted exponent')
        modulus = 2**exponent
        require(
            linear % modulus == 0 and (3 * constant + 5) % modulus == 0,
            'affine divisibility',
        )
        linear = 3 * linear // modulus
        constant = (3 * constant + 5) // modulus
        require(
            linear % 2 == 0 and constant % 2 == 1,
            'exact exponent on every cylinder point',
        )
    return linear, constant


def replay(record):
    level, offset = record['l'], record['a']
    leaves = record['leaves']
    for leaf in leaves:
        require(
            leaf['bits'] >= 0 and 0 <= leaf['residue'] < 2**leaf['bits'],
            'canonical input cylinder',
        )
    require(
        sum((Fraction(1, 2**leaf['bits']) for leaf in leaves), Fraction(0)) == 1,
        'complete input mass',
    )
    for first, second in combinations(leaves, 2):
        require(
            (first['residue'] - second['residue'])
            % 2**min(first['bits'], second['bits']) != 0,
            'disjoint cylinders',
        )
    transitions = {
        (row['residue'], row['bits']): row for row in record['transitions']
    }
    require(len(transitions) == len(record['transitions']), 'unique transition keys')
    used = set()
    for leaf in leaves:
        residue, bits = leaf['residue'], leaf['bits']
        starts = [
            (14 * 2**bits, 14 * residue - 5),
            (14 * 8**level * 2**bits, 14 * (8**level * residue - offset) - 5),
        ]
        if leaf['kind'] == 'reject':
            require(leaf['path'] in (0, 1), 'specified rejected path')
            linear, constant = physical(*starts[leaf['path']], leaf['word'])
            exponent = v2(3 * constant + 5)
            require(
                exponent == leaf['valuation']
                and exponent < v2(linear) and exponent % 3 != 1,
                'forced forbidden exponent on the whole cylinder',
            )
            continue
        require(leaf['kind'] == 'transition', 'every leaf has a proved outcome')
        row = transitions[(residue, bits)]
        used.add((residue, bits))
        require(len(row['word']) == 2, 'both physical paths are recorded')
        require(
            row['step'] > 0 and all(len(word) == row['step'] for word in row['word']),
            'equal positive clock',
        )
        paths = sorted(physical(*start, word) for start, word in zip(starts, row['word']))
        (linear, constant), (high_linear, high_constant) = paths
        next_level, next_offset = row['target']
        require(high_linear == 8**next_level * linear, 'target slope ratio')
        require(
            8**next_level * (constant + 5) - (high_constant + 5) == 14 * next_offset,
            'target offset',
        )
        require(
            (next_level, next_offset) in {(3, 295), (4, 1575)},
            'held coalescence consumer',
        )
        slope = Fraction(linear, 14 * 2**bits)
        intercept = Fraction(constant + 5, 14) - slope * residue
        require(
            (slope, intercept) == (Fraction(row['slope']), Fraction(row['const'])),
            'exact low-coordinate map',
        )
    require(used == set(transitions), 'every transition is used')
    print(f'S({level},{offset}): {len(leaves)} leaves, {len(used)} coalescing exits.')
    return len(leaves), len(used)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    asset = json.loads(ASSET.read_text())
    require((asset['delta'], asset['d']) == (3, 5), 'specified cell')
    covers = asset['covers']
    require(
        [(row['l'], row['a']) for row in covers] == [(3, 215), (2, 40), (2, 60)],
        'complete stated source list',
    )
    sizes = [replay(record) for record in covers]
    require(sizes == [(16, 2), (15, 2), (12, 2)], '43 leaves and six transitions')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
