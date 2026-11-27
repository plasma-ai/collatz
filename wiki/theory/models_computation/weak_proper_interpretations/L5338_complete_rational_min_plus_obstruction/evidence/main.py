"""Exact finite identities and negative controls; no asymptotic proof audit."""

from __future__ import annotations

import random
from collections import deque

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def minplus_clock_checks():
    length = 8
    size = length + 1
    mat = [
        [1 if j == min(i + 1, length) else length + 1 for j in range(size)]
        for i in range(size)
    ]
    beta = [-i for i in range(size)]
    state = [0] + [None] * length
    reachable = set()
    values = []
    for n in range(25):
        value = min((x + b for x, b in zip(state, beta) if x is not None))
        require(value == max(0, n - length), 'value == max(0, n - length)')
        values.append(value)
        raw = [
            min((x + mat[i][j] for i, x in enumerate(state) if x is not None))
            for j in range(size)
        ]
        offset = min(raw)
        normalized = tuple(x - offset for x in raw)
        require(max(normalized) <= length, 'max(normalized) <= length')
        reachable.add(normalized)
        state = raw
    for n, m in [
        (x, x // 2 if x % 2 == 0 else (3 * x + 1) // 2) for x in range(2, 18)
    ] + [(27, 445), (41, 167)]:
        require(
            max(0, n.bit_length() - 1 - length) >= max(0, m.bit_length() - 1 - length),
            'max(0, n.bit_length() - 1 - length) >= max(0, m.bit_length() - 1 - length)',
        )
    source = 2 ** (length + 1) - 1
    image = step(source)
    require(
        max(0, source.bit_length() - 1 - length) == 0,
        'max(0, source.bit_length() - 1 - length) == 0',
    )
    require(
        max(0, image.bit_length() - 1 - length) == 1,
        'max(0, image.bit_length() - 1 - length) == 1',
    )
    return {
        'dimension': size,
        'plateau_length': length,
        'normalized_states_seen': len(reachable),
        'length_values': values,
        'failure': [source, image, 0, 1],
    }


def minplus_determinization_checks():
    rng = random.Random(5336004)
    results = []
    for size in (2, 3):
        for sample in range(3):
            mats = [
                [[rng.randrange(-2, 4) for _ in range(size)] for _ in range(size)]
                for _ in range(2)
            ]
            beta = [0] + [rng.randrange(-3, 4) for _ in range(size - 1)]
            width = max(max(row) - min(row) for mat in mats for row in mat)
            initial = (0,) + (None,) * (size - 1)

            def raw_step(state, mat):
                return tuple(
                    min((x + mat[i][j] for i, x in enumerate(state) if x is not None))
                    for j in range(size)
                )

            seen = {initial}
            queue = deque([initial])
            transitions = {}
            while queue:
                state = queue.popleft()
                for digit, mat in enumerate(mats):
                    raw = raw_step(state, mat)
                    cost = min(raw)
                    nxt = tuple(x - cost for x in raw)
                    require(
                        min(nxt) == 0 and max(nxt) <= width,
                        'min(nxt) == 0 and max(nxt) <= width',
                    )
                    transitions[state, digit] = (nxt, cost)
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)
            direct = {1: initial}
            control = {1: (initial, 0)}
            for n in range(2, 2048):
                direct[n] = raw_step(direct[n // 2], mats[n % 2])
                old, height = control[n // 2]
                nxt, cost = transitions[old, n % 2]
                control[n] = (nxt, height + cost)
                original = min((x + b for x, b in zip(direct[n], beta)))
                represented = height + cost + min((x + b for x, b in zip(nxt, beta)))
                require(original == represented, 'original == represented')
            results.append(
                {
                    'dimension': size,
                    'sample': sample,
                    'column_spread_bound': width,
                    'normalized_states': len(seen),
                    'compared_words': 2046,
                }
            )
    return results


def run():
    minplus_clock_checks()
    minplus_determinization_checks()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        run()
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
    ) as error:
        CHECKER.check('well-formed exact inputs', False, str(error))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
