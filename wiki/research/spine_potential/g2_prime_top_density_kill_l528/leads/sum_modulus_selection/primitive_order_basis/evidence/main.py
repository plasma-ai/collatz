#!/usr/bin/env python3
"""Check the primitive order-basis recurrence and one eligible PG failure.

Exact coverage
--------------
The literal coefficients a_0,...,a_1710 are in assets/qualifying_pg.json.gz.
At r=569,570 this checks complete signed-run scans, actual F_5 complexity
jumps (with separate recurrence-system rank certificates), full/untrapped
window ranks, primitive integer generator pairs, both degree conditions,
order, monomial determinant, the three intervening content updates and
138 H_569 < H_570 < 139 H_569. Both generators are active at each endpoint.
It also checks that the displayed second generator is an actual integral
modular witness, and that both denominator heights are below 2^(5r).

The default run regenerates the primitive and raw source recurrences from
I_2 through order 1711, including their exact divisions and primitive
agreement. It checks all 510 binary prefixes of lengths 1..8 and the
exposed degree-correction control. --quick still checks the whole literal
counterexample, but omits its full raw comparison and uses lengths 1..6
for the small controls. Neither mode proves an eventual height theorem,
a lower bound on all spanning sets, or an infinite selector.

Arithmetic: exact integers and prime fields; python-flint, one thread.
Inputs resolve beside this file. Nothing is written. From repository root:
uv run --no-sync python <this file> [--quick]
Expected full runtime: under a minute on the author machine.
"""

from __future__ import annotations

import gzip
import itertools
import json
from pathlib import Path

from flint import fmpz_poly
from tools import Checker, evidence_parser
from util.primitive import (
    complexity_profile,
    construct,
    recurrence_ranks,
    require,
    signed_runs,
    validate_basis,
    window_ranks,
)

HERE = Path(__file__).resolve().parent


def controls(quick):
    limit = 6 if quick else 8
    count = 0
    for length in range(1, limit + 1):
        for coefficients in itertools.product((-1, 1), repeat=length):
            construct(list(coefficients), list(range(1, length + 1)), compare_raw=True)
            count += 1
    require(count == 2 ** (limit + 1) - 2, 'small control coverage')
    hand, transitions = construct([1, 1, -1, 1], [3, 4], compare_raw=True, record_steps=[3])
    require(
        hand['3']['columns'] == [[[1, -1, 2], [1]], [[1, 1], [1, 2]]],
        'order-three control',
    )
    require(
        hand['4']['columns'] == [[[-1, 1, -2, 4], [-1]], [[1, 1], [1, 2]]],
        'order-four control',
    )
    require(transitions[0]['contents'] == [4, 4], 'control contents')
    # Omitting the other diagonal lead gives the wrong degree correction.
    old = [[fmpz_poly(row) for row in column] for column in hand['3']['columns']]
    nonpivot = [4 * polynomial for polynomial in old[1]]
    wrong_pivot = [
        4 * old[0][row].left_shift(1) - nonpivot[row]
        for row in range(2)
    ]
    require(wrong_pivot[1].degree() >= 1, 'missing-lead negative control')
    return count


def verify(witness, quick, checker):
    level, prime, coefficients = witness['r'], witness['p'], witness['a']
    require(level == 569 and prime == 5 and len(coefficients) == 1711,
            'literal witness domain')
    require(all(value in (-1, 1) for value in coefficients), 'sign alphabet')
    checker.check('literal prefix and domain', True)

    require(243 ** 250 > 2 ** 1981, 'rational logarithm lower bound')
    low = [signed_runs(coefficients, r) for r in (level, level + 1)]
    require(low == witness['low'], 'complete signed-run certificates')
    require(all(item['eligible'] for item in low), 'low-collision membership')
    require(all(item['maximum']['bound'] == 14035 for item in low),
            'displayed score numerator')
    checker.check('both complete signed low-collision scans', True)

    differences = [
        coefficients[position] - coefficients[position - 1]
        for position in range(2, len(coefficients))
    ]
    profile = complexity_profile(differences, prime)
    certificate_rows = []
    require(witness['jumps'] == [[1136], [1139]], 'jump indices')
    for r, jumps in zip((level, level + 1), witness['jumps'], strict=True):
        jump = jumps[0]
        require((jump + 2) // 2 == r and profile[jump + 1] > profile[jump],
                'actual Lemma-J jump')
        entries = []
        for length in (jump, jump + 1):
            degree = profile[length]
            at_degree = recurrence_ranks(differences[:length], degree, prime)
            below_degree = recurrence_ranks(differences[:length], degree - 1, prime)
            require(at_degree[0] == at_degree[1], 'recurrence existence')
            require(below_degree[0] < below_degree[1], 'recurrence minimality')
            entries.append({
                'N': length, 'L': degree, 'at_L': at_degree,
                'at_L_minus_one': below_degree,
            })
        certificate_rows.append(entries)
    require(certificate_rows == witness['complexity_certificates'],
            'independent recurrence rank certificates')
    checker.check('actual jumps and independently checked minimal complexities', True)

    ranks = [window_ranks(coefficients, r, prime) for r in (level, level + 1)]
    require(ranks == [[569, 570], [570, 571]] == witness['ranks'],
            'full and untrapped ranks')
    checker.check('full and untrapped over F_5 at both levels', True)

    orders = [3 * level + 1, 3 * level + 4]
    snapshots, transitions = construct(
        coefficients, orders, compare_raw=not quick,
        record_steps=range(orders[0], orders[1]),
    )
    for r, order in zip((level, level + 1), orders, strict=True):
        regenerated = snapshots[str(order)]
        retained = witness['snapshots'][str(order)]
        for key, value in regenerated.items():
            require(value == retained[key], f'regenerated snapshot {order}: {key}')
        columns = [
            [fmpz_poly(row) for row in column] for column in retained['columns']
        ]
        validate_basis(coefficients, columns, retained['nu'], order)
        require(all(degree <= 2 * r for degree in retained['nu']),
                'both columns active')
        require(sum(2 * r + 1 - degree for degree in retained['nu']) == r + 1,
                'bounded-degree spanning dimension')
        require(sum(retained['columns'][1][0]) % prime != 0,
                'actual integral modular witness')
        require(max(retained['q_heights']) < 2 ** (5 * r),
                'finite denominator-height comparison')
    require(transitions == witness['transitions'], 'three exact content updates')
    checker.check('primitive generators, orders, degrees, determinants and contents', True)
    checker.check('whole rational span dimensions and actual integral modular escape', True)
    checker.check('denominator heights remain below 2^(5r) at these finite levels', True)
    if not quick:
        checker.check('full raw recurrence, exact divisions and primitive agreement', True)

    initial = snapshots[str(orders[0])]
    final = snapshots[str(orders[1])]
    require(138 * initial['h'] < final['h'] < 139 * initial['h'],
            'strict norm ratio')
    require(final['h'] > 16 * initial['h'], 'PG failure')
    require(18737 * initial['D'] < final['D'] < 18738 * initial['D'],
            'determinant boundary growth')
    checker.check('138 H_569 < H_570 < 139 H_569, refuting PG', True)
    checker.check('exact determinant boundary growth', True)

    corrupted = [
        [fmpz_poly(row) for row in column] for column in initial['columns']
    ]
    corrupted[0][0] += 1
    try:
        validate_basis(coefficients, corrupted, initial['nu'], orders[0])
    except ArithmeticError:
        rejected = True
    else:
        rejected = False
    require(rejected, 'corrupted coefficient was not rejected')
    checker.check('a corrupted generator fails the mathematical checks', True)


def main():
    arguments = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        count = controls(arguments.quick)
        checker.check(f'raw/primitive controls on {count} sign prefixes and hand example', True)
        with gzip.open(HERE / 'assets/qualifying_pg.json.gz', 'rt') as source:
            witness = json.load(source)
        verify(witness, arguments.quick, checker)
    except (ArithmeticError, ValueError, KeyError, TypeError, OSError) as error:
        checker.check('all declared obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
