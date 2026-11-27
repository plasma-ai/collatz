"""Rebuild and check the symbolic cycle duals for the coupled permutation family.

Exact Fractions; prefixes 1..4095 and periods 3,5,7; both signs of every
00/11 backtrack and the 010101 hexagon. No solver is used. Runtime is a
few seconds. This checks the unit-scale finite premise, not the proof's
asymptotic steps. Required duals resolve relative to this file.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path

from tools import Checker, evidence_parser

State = tuple[int, ...]
IDENTITY = (0, 1, 2)
SWAPS = ((1, 0, 2), (0, 2, 1))
STATES = tuple(permutations(range(3)))


def act(bit: str, state: State) -> State:
    """Apply a digit swap to a coordinate permutation."""
    return tuple(state[i] for i in SWAPS[int(bit)])


def after(word: str, state: State = IDENTITY) -> State:
    """Read a finite digit word."""
    for bit in word:
        state = act(bit, state)
    return state


def block(word: str, state: State) -> tuple[tuple[Q, ...], State]:
    """Accumulate the 18 formal monomial coefficients."""
    result = [Q(0)] * 18
    for bit in word:
        for i in range(3):
            result[9 * int(bit) + 3 * i + state[i]] += 1
        state = act(bit, state)
    return tuple(result), state


def average(word: str, state: State) -> tuple[Q, ...]:
    """Average a block over its finite permutation orbit."""
    start, copies = state, 0
    total = [Q(0)] * 18
    while True:
        row, state = block(word, state)
        total = [x + y for x, y in zip(total, row, strict=True)]
        copies += 1
        if state == start:
            return tuple(x / copies for x in total)


def rank(rows: list[list[Q]]) -> int:
    """Compute rational row rank by Gaussian elimination."""
    work = [row[:] for row in rows]
    pivot = 0
    for col in range(len(work[0])):
        selected = next((i for i in range(pivot, len(work)) if work[i][col]), None)
        if selected is None:
            continue
        work[pivot], work[selected] = work[selected], work[pivot]
        scale = work[pivot][col]
        work[pivot] = [x / scale for x in work[pivot]]
        for i in range(pivot + 1, len(work)):
            scale = work[i][col]
            work[i] = [x - scale * y for x, y in zip(work[i], work[pivot], strict=True)]
        pivot += 1
    return pivot


def main() -> int:
    """Reconstruct every required comparison and check its exact dual."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    pairs = {q: set() for q in range(3)}
    for prefix in range(1, 4096):
        for q in range(3):
            pairs[q].add((after(bin(prefix)[3:]), after(bin(3 * prefix + q)[3:])))
    check.check(
        '12 witnessed prefix pairs per q', all(len(x) == 12 for x in pairs.values())
    )
    constraints = set()
    for length in (3, 5, 7):
        modulus = 2**length - 1
        for value in range(1, modulus):
            q, image = divmod(3 * value, modulus)
            word, target = f'{value:0{length}b}', f'{image:0{length}b}'
            for state, target_state in pairs[q]:
                row = tuple(
                    x - y
                    for x, y in zip(
                        average(word, state), average(target, target_state), strict=True
                    )
                )
                if any(row):
                    constraints.add(row)
    rows = sorted(constraints)
    data = json.loads((Path(__file__).parent / 'assets' / 'duals.json').read_text())
    check.check('72 reconstructed constraints', len(rows) == 72)
    check.check(
        'stored rows match reconstructed comparisons',
        rows == [tuple(map(Q, r)) for r in data['constraints']],
    )
    cycles = [(word, state) for word in ('00', '11') for state in STATES]
    cycles.append(('010101', IDENTITY))
    kappa = tuple(x / 2 for x in block('00', IDENTITY)[0])
    expected = {}
    cycle_rows = []
    for word, state in cycles:
        row, final = block(word, state)
        check.check(f'closed cycle {word} {state}', state == final)
        target = tuple(x - len(word) * y for x, y in zip(row, kappa, strict=True))
        if any(target):
            for sign in (1, -1):
                expected[word, state, sign] = target
        edge_row = [Q(0)] * 12
        for bit in word:
            edge_row[2 * STATES.index(state) + int(bit)] += 1
            state = act(bit, state)
        cycle_rows.append(edge_row)
    check.check('cycle span has dimension seven', rank(cycle_rows) == 7)
    seen = set()
    for index, witness in enumerate(data['witnesses']):
        key = witness['word'], tuple(witness['state']), witness['sign']
        target = tuple(map(Q, witness['target']))
        check.check(
            f'expected target {index}', key in expected and expected[key] == target
        )
        check.check(f'distinct target {index}', key not in seen)
        seen.add(key)
        multipliers = [(int(j), Q(value)) for j, value in witness['multipliers']]
        valid = all(0 <= j < len(rows) and value >= 0 for j, value in multipliers)
        check.check(f'nonnegative rational dual {index}', valid)
        if valid:
            residual = [key[2] * x for x in target]
            for j, value in multipliers:
                residual = [
                    x + value * y for x, y in zip(residual, rows[j], strict=True)
                ]
            check.check(
                f'exact identity {index}', len(residual) == 18 and not any(residual)
            )
    check.check('both signs of every nonzero target', seen == set(expected))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
