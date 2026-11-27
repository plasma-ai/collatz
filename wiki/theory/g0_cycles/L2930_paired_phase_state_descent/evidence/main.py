"""Rebuild the full phase graph and exact descent witnesses; no coverage assumption.

Run from the repository root with uv run --no-sync python -O <this path>.
The graph, every literal edge, fixed-map classification and cyclic acceptance
are recomputed. The named rational witnesses are controls, not ordinary unit
sources. No discovery search, cached result, or external theorem is read.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import gcd
from pathlib import Path

from graph import State, Word, accept, build, rho, words

from tools import Checker, evidence_parser


def branch(word: Word, x: Fraction, multiplier: int = 3, forcing: int = 1) -> Fraction:
    """Evaluate the literal native affine word, without selecting exponents."""
    for e in word:
        x = (multiplier * x + forcing) / 2**e
    return x


def point(word: Word, multiplier: int = 3, forcing: int = 1) -> Fraction:
    """Construct the exact native rational fixed point independently."""
    r = a = 0
    for e in word:
        r = multiplier * r + forcing * 2**a
        a += e
    return Fraction(r, 2**a - multiplier ** len(word))


def trace(
    check: Checker, word: Word, multiplier: int = 3, forcing: int = 1
) -> list[Fraction]:
    """Reconstruct all phases and check closure and exact valuations."""
    x = initial = point(word, multiplier, forcing)
    result = []
    for e in word:
        result.append(x)
        y = multiplier * x + forcing
        check.check(
            'native literal valuation', abs(y.numerator) & -abs(y.numerator) == 2**e
        )
        x = y / 2**e
    check.check('native exact closure', x == initial)
    return result


def state_value(state: State, x: Fraction) -> Fraction:
    """Evaluate a graph state in the original odd-source coordinate."""
    h, j, b = state
    return 29 * Fraction(2) ** h * Fraction(3) ** j * (x - 1) / 18 + b


def primitive(word: Word) -> bool:
    """Decide whether an exact exponent word repeats a proper prefix."""
    return not any(
        len(word) % d == 0 and word == word[:d] * (len(word) // d)
        for d in range(1, len(word))
    )


def main() -> int:
    """Check the finite theorem data, independent identities and controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    states, edges = build()
    check.check('complete finite graph size', (len(states), len(edges)) == (182, 681))
    for u in states:
        check.check('ordinary height positivity', state_value(u, Fraction(37)) > 0)
    for u, v, s, target in edges:
        source = (1,) * s + (2, 2)
        for x in (Fraction(0), Fraction(1)):
            check.check(
                'independent original-coordinate affine identity',
                branch(target, state_value(u, x)) == state_value(v, branch(source, x)),
            )
        check.check(
            'odd-count phase relation', len(target) == len(source) + v[1] - u[1]
        )
        check.check('dyadic phase relation', sum(target) == sum(source) + u[0] - v[0])
    A = (0, 0, -2)
    B = (-1, 0, -1)
    C = (1, 0, -1)
    D = (1, 0, -3)
    E = (3, 0, -15)
    F = (3, 0, -19)
    small = [
        (A, A, 1, (1, 1, 3)),
        (A, A, 2, (3, 1, 1, 1)),
        (A, B, 1, (1, 1, 4)),
        (A, B, 2, (3, 1, 1, 2)),
        (B, C, 0, (1, 1)),
        (C, D, 2, (3, 1, 1, 1)),
        (D, E, 1, (1, 1, 1)),
        (E, F, 1, (2, 1, 2)),
        (F, A, 1, (5, 2, 1)),
    ]
    edge_set = set(edges)
    for edge in small:
        check.check('explicit generator edge', edge in edge_set)
    for source_s, indices, loss in [
        ([1], [0], 1),
        ([2], [1], 1),
        ([1, 0, 2, 1, 1, 1], [2, 4, 5, 6, 7, 8], 6),
        ([2, 0, 2, 1, 1, 1], [3, 4, 5, 6, 7, 8], 5),
    ]:
        selected = [small[i] for i in indices]
        output = tuple(e for edge in selected for e in edge[3])
        source = tuple(e for s in source_s for e in (1,) * s + (2, 2))
        check.check(
            'generator closure',
            selected[0][0] == selected[-1][1]
            and all(x[1] == y[0] for x, y in pairwise(selected)),
        )
        check.check(
            'generator counts and loss',
            len(source) == len(output)
            and sum(source) == sum(output)
            and 2 * len(source_s) - sum(e > 1 for e in output) == loss,
        )
    # Independent complete reduction of all fixed macro phases.
    possible = []
    for target1 in words(3, 5):
        lam = Fraction(rho(target1) - 5, 18)
        mu = 1 - lam
        if all(
            any(
                lam * rho((1,) * s + (2, 2)) + mu * (2 ** (s + 4) - 3 ** (s + 2))
                == rho(v)
                for v in words(s + 2, s + 4)
            )
            for s in range(3)
        ):
            possible.append((lam, mu))
    check.check(
        'complete fixed-phase classification',
        sorted(set(possible))
        == [
            (Fraction(1), Fraction(0)),
            (Fraction(4, 3), Fraction(-1, 3)),
            (Fraction(16, 9), Fraction(-7, 9)),
        ],
    )
    data = json.loads((Path(__file__).parent / 'assets' / 'guards.json').read_text())
    ss = data['mixed_source_s']
    source = tuple(e for s in ss for e in (1,) * s + (2, 2))
    source_values = trace(check, source)
    conductor = 2 ** sum(source) - 3 ** len(source)
    numerator = rho(source)
    source_q = source_values[0].denominator
    check.check(
        'mixed primitive guarded source',
        primitive(source)
        and (len(source), sum(source)) == (58, 92)
        and 185 < min(source_values) < 186
        and gcd(numerator, conductor) == 7,
    )
    check.check(
        'old seven fold fails full denominator',
        ((6 * source_values[0] - 1) / 7).denominator == 7 * source_q,
    )
    path = accept(states, edges, ss)
    check.check('mixed source accepted', path is not None)
    if path is None:
        return check.finish()
    output = tuple(e for edge in path for e in edge[3])
    target_values = trace(check, output)
    check.check(
        'full mixed target',
        primitive(output)
        and len(output) == len(source)
        and sum(output) == sum(source)
        and min(target_values) > 0
        and all(z.denominator == source_q for z in target_values)
        and sum(e > 1 for e in output) == 17,
    )
    i = k = 0
    for u, _v, s, target in path:
        check.check(
            'actual mixed boundary transport',
            state_value(u, source_values[i]) == target_values[k],
        )
        i += s + 2
        k += len(target)
    old = data['rejected_source_s']
    check.check(
        'complete hard-word graph rejection', accept(states, edges, old) is None
    )
    ow = tuple(e for s in old for e in (1,) * s + (2, 2))
    old_values = trace(check, ow)
    check.check(
        'rejected source remains rational guarded',
        primitive(ow)
        and min(old_values) > 153
        and all(z.denominator > 1 for z in old_values),
    )
    check.check(
        'nineteen exits to the fixed point',
        [branch((1, 3, 1, 2, 3, 4)[:i], Fraction(19)) for i in range(7)]
        == list(map(Fraction, [19, 29, 11, 17, 13, 5, 1])),
    )
    controls = [
        ((1,), 3, 1, -1),
        ((1, 2), 3, 1, -5),
        ((1, 1, 1, 2, 1, 1, 4), 3, 1, -17),
        ((1, 2), 3, -1, 5),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 17),
        ((1, 1, 5), 5, 1, 13),
        ((1, 3, 3), 5, 1, 17),
    ]
    for word, m, c, initial in controls:
        values = trace(check, word, m, c)
        check.check(
            'native control is preserved',
            values[0] == initial and all(z.denominator == 1 for z in values),
        )
    h = lambda x: Fraction(29 * x - 65, 18)
    check.check(
        'multiplier-five identity fails',
        h(branch((1, 2, 2), Fraction(3), 5)) != branch((1, 1, 3), h(3), 5),
    )
    print(
        json.dumps(
            {
                'states': len(states),
                'edges': len(edges),
                'mixed_source_denominator': source_q,
                'mixed_target_minimum': str(min(target_values)),
                'mixed_target_blocks': 17,
                'hard_guard_accepted': False,
            }
        )
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
