"""Check the finite trajectories used by the center-reset obstruction.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5821_center_reset_obstruction/evidence/main.py

Exact integer replay, no external inputs; runtime is seconds. The written
proof, rather than a finite depth search, supplies the all-depth exclusion.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def require(ok: bool, message: str) -> None:
    """Reject a missing guard or an uncertified trajectory."""
    if not ok:
        raise ValueError(message)


def step(n: int) -> int:
    """Apply the literal section map."""
    return (3 * n + 1) // 2 if n % 2 else (3 * n // 4 if n % 4 == 0 else (n - 2) // 4)


def branch(n: int) -> str:
    """Name the literal branch selected by an integer."""
    return 'o' if n % 2 else ('u' if n % 4 == 0 else 'p')


def terminal(n: int) -> tuple[int, int, int, int]:
    """Certify first arrival at zero and return I, time, A, and B."""
    seen: set[int] = set()
    a = b = t = 0
    while n != 0:
        require(n not in seen and t < 100000, 'Unresolved or nonterminal orbit')
        seen.add(n)
        letter = branch(n)
        a += letter != 'p'
        b += 1 if letter == 'o' else 2
        n = step(n)
        t += 1
    return b - 2 * a, t, a, b


def advance(n: int, count: int) -> int:
    """Replay the specified number of literal forward edges."""
    for _ in range(count):
        n = step(n)
    return n


def native_minimum(n: int, multiplier: int, constant: int) -> int:
    """Find a native cycle minimum only after completing its orbit."""
    values: list[int] = []
    seen: dict[int, int] = {}
    while n not in seen:
        require(len(values) < 1000, 'Unknown native orbit; no label assigned')
        seen[n] = len(values)
        values.append(n)
        n = n // 2 if n % 2 == 0 else (multiplier * n + constant) // 2
    return min(values[seen[n] :])


def main() -> int:
    """Run the finite witnesses for the algebraic obstruction."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    expected = (0, 1, 2, 1, 1, 2, 3, 2, 3, 2, 4, 3, 2, -12)
    for n, count in enumerate(expected):
        checker.check(f'terminal count {n}', terminal(n)[0] == count)
    checker.check('full counts for 13', terminal(13) == (-12, 48, 40, 68))
    word = 'ouoooouuouoouoooupooououooooopoooopuuupup' + 'oooppop'
    x = 13
    for index, letter in enumerate(word):
        checker.check(f'word guard {index}', branch(x) == letter)
        x = step(x)
    checker.check('word ends at zero', x == 0)
    checker.check('ordinary payment for 13', advance(13, 41) == 7)
    checker.check('full counts for 135135', terminal(135135) == (-44, 181, 149, 254))
    owners = ((22522, -8), (45045, -14), (90091, -13))
    checker.check('complete endpoint list', 8 * 22523 - 1 >= 135135)
    for k, (m, count) in enumerate(owners):
        checker.check(f'endpoint {k}', m == 2**k * 22523 - 1 and m < 135135)
        checker.check(f'owner count {k}', terminal(m)[0] == count)
        checker.check(f'count obstruction {k}', -44 - count != 3 - k)
    checker.check(
        'unrestricted common future',
        advance(135135, 117) == advance(84717, 3) == 142961,
    )
    x = 142961
    for letter in 'VUV':
        require(x % 3 == (0 if letter == 'U' else 2), 'Inverse guard')
        y = 4 * x // 3 if letter == 'U' else (2 * x - 1) // 3
        checker.check(f'owner inverse {letter} at {x}', step(y) == x)
        x = y
    checker.check('owner endpoint', x == 84717 < 135135)
    checker.check(
        'minus control basins',
        (native_minimum(20, 3, -1), native_minimum(17, 3, -1)) == (5, 17),
    )
    checker.check(
        'five control basins',
        (native_minimum(20, 5, 1), native_minimum(17, 5, 1)) == (13, 17),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
