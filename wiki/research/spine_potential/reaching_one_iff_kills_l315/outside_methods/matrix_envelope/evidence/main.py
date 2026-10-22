"""Exact finite checks of the mixed-representation envelope.

From the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/\
outside_methods/matrix_envelope/evidence/main.py

Default and --quick have the same coverage, taking a few seconds.
Exact integers, stdlib and tools; no output files.
All mixed representations of n<=128 are enumerated. The pinned
positive natural seed is followed to 1, making its infinite score
comparison exact. The all-threshold claim uses the written proof;
no finite diagnostic here establishes H1 or a source theorem.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser


def binary(v: tuple[int, int, int], digit: int) -> tuple[int, int, int]:
    x, _, z = v
    return (x + 1, 0, 0) if digit == 0 else (x, z, z + 1)


def ternary(v: tuple[int, int, int], digit: int) -> tuple[int, int, int]:
    x, y, z = v
    return ((2 * x + 1, 2 * x, 2 * x + 1),
            (2 * x + 1, 2 * x, 2 * x),
            (2 * x, y, z))[digit]


@lru_cache(None)
def envelope(n: int) -> tuple[int, int, int]:
    if n < 1:
        raise ValueError('Positive represented integer required')
    if n == 1:
        return 1, 0, 1
    b = binary(envelope(n // 2), n % 2)
    if n == 2:
        return b
    c = ternary(envelope(n // 3), n % 3)
    return tuple(max(x, y) for x, y in zip(b, c))


def explicit_representations(limit: int) -> dict[int, list[tuple[int, int, int]]]:
    """Enumerate forward digit words, with no maximum inside the traversal."""
    values = {n: [] for n in range(1, limit + 1)}
    stack = [(1, (1, 0, 1))]
    while stack:
        n, v = stack.pop()
        values[n].append(v)
        for base, function in ((2, binary), (3, ternary)):
            for digit in range(base):
                later = base * n + digit
                if later <= limit:
                    stack.append((later, function(v, digit)))
    return values


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    return ((n + 1) & -(n + 1)).bit_length() - 1


def orbit_to_one(n: int) -> list[int]:
    orbit = [n]
    while orbit[-1] != 1:
        if len(orbit) >= 10000:
            raise ArithmeticError('Registered terminating-witness guard exhausted')
        orbit.append(step(orbit[-1]))
    return orbit


def main() -> int:
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'witness.json').read_text())
    checks = Checker()
    explicit = explicit_representations(128)
    checks.check('all mixed digit representations through n=128',
                 all(values and envelope(n) == tuple(map(max, zip(*values)))
                     for n, values in explicit.items()))
    checks.check('envelope base cases',
                 envelope(1) == (1, 0, 1) and envelope(2) == (2, 0, 0))
    n = data['n']
    orbit = orbit_to_one(n)
    scores = [3 * depth(x) - 2 * k for k, x in enumerate(orbit)]
    checks.check('actual natural witness is pd on its whole continuation',
                 scores[0] == max(scores) and depth(n) == data['depth'])
    # The known (10)^infinity continuation has no score larger than at 1.
    time = max(range(1, len(orbit)), key=lambda k: scores[k])
    y = orbit[time]
    checks.check('least global maximum after the mandatory step',
                 time == data['return_time'] and y == data['return_state']
                 and depth(y) == data['return_depth'])
    checks.check('exact envelope witness',
                 envelope(n)[1] == data['envelope_before']
                 and envelope(y)[1] == data['envelope_after'])
    checks.check('strict increase at a deeper pd return',
                 envelope(y)[1] > envelope(n)[1] and depth(y) > depth(n)
                 and y % 3 == 1)
    checks.check('positive carrier in first-run return',
                 2**(depth(n) + 1) * y == 3**depth(n) * (n + 1) - 2**depth(n))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
