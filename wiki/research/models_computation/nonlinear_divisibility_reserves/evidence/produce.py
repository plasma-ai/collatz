"""Search exact finite peak directions, without asserting a uniform separator.

Run from the repository root with the prepared environment. This optional
discovery program scans primitive nonnegative filters in {0,...,6}^4 and
primitive signed zero-sum filters in {-3,...,3}^4, modulo a common sign.
It writes exact gains against the retained 53-path certificate to ignored
output/peak_directions.json. Its candidates are not global ranks. The
evidence main.py separately replays the retained decisive nonnegative filter.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd, lcm
from pathlib import Path

import numpy as np
from util.profiles import histogram, observations, require

HERE = Path(__file__).resolve().parent


def main() -> int:
    """Scan the finite stated boxes, retaining exact rational positive gains."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    record = json.loads((HERE / 'assets/peak_cone.json').read_text())
    weights = [Fraction(row['weight']) for row in record['certificate']]
    denominator = lcm(*(weight.denominator for weight in weights))
    integral_weights = [
        weight.numerator * (denominator // weight.denominator) for weight in weights
    ]
    positive = [v for v in product(range(7), repeat=4) if reduce(gcd, v) == 1]
    centered = [
        v
        for v in product(range(-3, 4), repeat=4)
        if any(v)
        and sum(v) == 0
        and reduce(gcd, v) == 1
        and next(x for x in v if x) > 0
    ]
    filters = positive + centered
    vectors = np.asarray(filters, dtype=np.int64)
    gains: dict[tuple[int, int], list[int]] = {}
    filter_bound = max(sum(map(abs, v)) for v in filters)
    for row, weight in zip(record['certificate'], integral_weights):
        for key, sign in (('exit_source_hex', 1), ('exit_target_hex', -1)):
            n = int(row[key], 16)
            q = observations(n)[0][0]
            rows = histogram(n, 2)[2:]
            # Every multiplication and the height-weighted square fits int64;
            # accumulation with the unbounded rational numerator uses Python int.
            count_bound = max((max(values) for values in rows), default=0)
            require(
                n.bit_length() * (filter_bound * count_bound) ** 2 < 2**63,
                'certified int64 bound before batched finite filter arithmetic',
            )
            matrix = np.asarray(rows, dtype=np.int64)
            if len(matrix) == 0:
                values = np.zeros((len(filters), 2), dtype=np.int64)
            else:
                squares = (matrix @ vectors.T) ** 2
                values = np.stack(
                    (
                        np.max(squares, axis=0),
                        np.max(
                            squares * np.arange(2, len(matrix) + 2)[:, None], axis=0
                        ),
                    ),
                    axis=1,
                )
            for power in (0, 1):
                slot = gains.setdefault((q, power), [0] * len(filters))
                gains[q, power] = [
                    old + sign * weight * int(value)
                    for old, value in zip(slot, values[:, power])
                ]
    escapes = []
    for (q, power), values in gains.items():
        for index, gain in enumerate(values):
            if gain > 0:
                escapes.append(
                    {
                        'family': 'positive' if index < len(positive) else 'centered',
                        'q': q,
                        'power': power,
                        'filter': filters[index],
                        'gain': str(Fraction(gain, denominator)),
                    }
                )
    escapes.sort(
        key=lambda row: (
            row['family'],
            sum(map(abs, row['filter'])),
            row['power'],
            row['filter'],
        )
    )
    result = {
        'positive_filters': len(positive),
        'centered_filters': len(centered),
        'positive_escapes': sum(row['family'] == 'positive' for row in escapes),
        'centered_escapes': sum(row['family'] == 'centered' for row in escapes),
        'escapes': escapes,
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'peak_directions.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(json.dumps({key: value for key, value in result.items() if key != 'escapes'}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
