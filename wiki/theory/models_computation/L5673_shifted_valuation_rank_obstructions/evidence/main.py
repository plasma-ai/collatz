"""Verify three shifted-product certificates using exact integer arithmetic."""

from collections import Counter
import json
from math import prod
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((Path(__file__).parent / 'assets/balances.json').read_text())
    require(len(data) == 3, 'exactly three certificates')
    expected = {
        (0,): (5, 5, 8, 162),
        (0, 1): (19, 20, 32, 486),
        (0, 2): (71, 5493, 8743, 1458),
    }
    require({tuple(r['shifts']) for r in data} == set(expected), 'specified shift sets')
    for record in data:
        shifts = tuple(record['shifts'])
        support = record['transitions']
        size, count, exponent, height = expected[shifts]
        require(len(support) == size, 'specified support size')
        inputs = Counter()
        outputs = Counter()
        for row in support:
            n, successor, e, weight = (row[k] for k in ('n', 'next', 'e', 'weight'))
            require(
                all(type(x) is int for x in (n, successor, e, weight)),
                'integer certificate data',
            )
            require(weight > 0 and e >= 1, 'positive multiplicity and exponent')
            require(1 < n < height and n % 2 and n % 3, 'input domain')
            require(1 < successor < height and successor % 2, 'output domain')
            require(3 * n + 1 == 2**e * successor, 'literal exact-valuation edge')
            inputs[n] += weight
            outputs[successor] += weight
        require(sum(r['weight'] for r in support) == count, 'total multiplicity')
        require(
            sum(r['weight'] * r['e'] for r in support) == exponent, 'total exponent'
        )
        require(2**exponent > 3**count, 'positive aggregate conductor')
        require(inputs != outputs, 'coordinate multisets differ')
        for shift in shifts:
            require(
                prod((r['n'] + shift) ** r['weight'] for r in support)
                == prod((r['next'] + shift) ** r['weight'] for r in support),
                'exact shifted product equality',
            )
        print('shifts', shifts, 'support', size, 'exact product balances verified')
    controls = [
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
    ]
    for base, offset, values in controls:
        successors = []
        for n in values:
            a = base * n + offset
            successors.append(a // (a & -a))
        require(successors == values[1:] + values[:1], 'native cyclic coordinate list')
        for shift in (0, 1, 2):
            require(
                prod(n + shift for n in values) == prod(n + shift for n in successors),
                'native shifted-product balance',
            )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
