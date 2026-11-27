"""Verify five finite carry-potential obstructions using rational weights.

Reconstruct each least overlap-closed language and every inequality used
by its certificate. No LP solver, numerical tolerance, or cached verdict
is used. Default and optimized Python run the same exact obligations.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: object, label: str) -> None:
    """Fail immediately while preserving the named-check protocol."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def digit(state):
    """The balanced-representative carry digit, in {0,1,2}."""
    e, k = state
    return (-k * pow(pow(2, e, 3), -1, 3)) % 3


def update(left, right):
    """Update one carry from two neighboring states."""
    e, k = right
    numerator = k + (1 << e) * digit(right)
    require(numerator % 3 == 0, 'carry update division exact')
    result = e, numerator // 3 - digit(left)
    require(-2 <= result[1] < 1 << e, 'carry update stays in finite range')
    return result


def extensions(language):
    """Generate all compatible length L+1 rows, without extra constraints."""
    lookup = defaultdict(list)
    for row in language:
        lookup[row[:-1]].append(row[-1])
    for row in language:
        for last in lookup[row[1:]]:
            yield row + (last,)


def initial(es):
    """The prescribed carry row at modulus one."""
    return tuple((e, (1 << (e - 1)) - 2) for e in es)


def permitted(es, forbidden):
    """Check the exact forbidden contiguous exponent words."""
    return not any(
        es[j : j + len(word)] == word
        for word in forbidden
        for j in range(len(es) - len(word) + 1)
    )


def close(length, forbidden):
    """Build the least invariant local overapproximation from scratch."""
    language = {
        initial(es) for es in product((1, 2), repeat=length) if permitted(es, forbidden)
    }
    sizes = [len(language)]
    while True:
        images = {
            tuple(update(row[j], row[j + 1]) for j in range(length))
            for row in extensions(language)
        }
        enlarged = language | images
        if enlarged == language:
            return language, sizes
        require(len(enlarged) <= 10**length, 'finite closure size bound')
        language = enlarged
        sizes.append(len(language))


def verify(data, expected):
    """Check one Farkas combination as an exact sum of valid rows."""
    length = data['length']
    forbidden = tuple(tuple(word) for word in data['forbidden'])
    require((length, forbidden) == expected[:2], 'specified potential class')
    language, sizes = close(length, forbidden)
    require(sizes == data['language_sizes'], 'regenerated closure stages')
    require(len(language) == expected[2], 'stated final language size')
    require(len(data['certificate']) == expected[3], 'stated nonzero row count')
    total = defaultdict(Fraction)
    right_side = Fraction(0)

    for record in data['certificate']:
        weight = Fraction(record['weight'])
        require(weight > 0, 'positive rational certificate weight')
        if record['type'] == 'initial':
            es = tuple(record['exponents'])
            require(len(es) == length and set(es) <= {1, 2}, 'initial domain')
            require(permitted(es, forbidden), 'initial row permitted')
            state_row = initial(es)
            require(state_row in language, 'initial row in language')
            terms = [
                (('h', state_row), 1),
                (('v', es[:-1]), -1),
                (('v', es[1:]), 1),
            ]
            rhs = int(es[0] == 1)
        else:
            require(record['type'] == 'transition', 'known row type')
            row = tuple(tuple(state) for state in record['row'])
            require(len(row) == length + 1, 'transition row length')
            require(
                row[:-1] in language and row[1:] in language,
                'transition is an allowed overlap',
            )
            image = tuple(update(row[j], row[j + 1]) for j in range(length))
            require(image in language, 'transition image in closed language')
            terms = [
                (('h', image), 1),
                (('h', row[1:]), -1),
                (('f', row[:-1]), -1),
                (('f', row[1:]), 1),
            ]
            rhs = 0
        for key, coefficient in terms:
            if key[0] == 'h' and all(k == 0 for e, k in key[1]):
                continue
            total[key] += weight * coefficient
        right_side += weight * rhs

    require(
        all(value == 0 for value in total.values()), 'all variable coefficients cancel'
    )
    require(right_side == 1, 'positive contradiction is exactly 0 >= 1')
    print(f'L={length}, forbidden={forbidden}: {len(language)} blocks; exact 0 >= 1')


def main() -> int:
    """Run all five complete certificate checks."""
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads(
        (Path(__file__).parent / 'assets/dual_certificates.json').read_text()
    )
    expected = [
        (2, (), 84, 12),
        (3, (), 648, 27),
        (2, ((1, 1),), 70, 34),
        (3, ((1, 1, 1),), 602, 201),
        (3, ((1, 1, 1), (2, 2, 2)), 464, 217),
    ]
    require(len(data) == len(expected), 'exactly five claimed systems')
    for row, parameters in zip(data, expected, strict=True):
        verify(row, parameters)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
