"""Exact positive-path controls for the unequal-horizon CRT construction.

Run from the repository root with uv run --no-sync python <this path>.
The six parameter quadruples in assets/controls.json cover B=2,3,4,5,
with r=1,2 at B=2,3 and r=1 at B=4,5. For each, construct two successive
CRT solutions and replay both complete parity words using integer T.
Check all positive vertices, depth guards, endpoints, size inequalities
and arithmetic-progression steps. Changed congruences, insufficient gain
and a damaged starting value are negative controls. The uniform theorem
is the written proof; this is finite author evidence, not orbit supply.
Standard library and tools only; no solver, floats or output files.
Full and quick modes coincide; expected runtime a few seconds.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def exact_quotient(numerator: int, denominator: int) -> int:
    """Refuse an affine rational candidate that is not an integer."""
    value, remainder = divmod(numerator, denominator)
    if remainder:
        raise ValueError('nonintegral candidate')
    return value


def crt(congruences: list[tuple[int, int]]) -> tuple[int, int]:
    """Combine explicitly coprime residue classes, allowing modulus one."""
    value, period = 0, 1
    for residue, modulus in congruences:
        if modulus < 1 or gcd(period, modulus) != 1:
            raise ValueError('invalid CRT moduli')
        if modulus == 1:
            continue
        multiple = ((residue - value) * pow(period, -1, modulus)) % modulus
        value += period * multiple
        period *= modulus
    return value, period


def parameters(bound: int, repetitions: int, width: int, extra: int) -> dict:
    """Compute the declared parameters, refusing an insufficient gain."""
    if bound < 2 or repetitions < 1 or width < bound + 1 or extra < 1:
        raise ValueError('parameter domain')
    odd_count = bound * repetitions
    horizon = (bound + 1) * repetitions
    even_tail = 2 * 3 ** (odd_count - 1)
    if 3 ** (bound * extra) <= 2 ** (even_tail + (bound + 1) * extra):
        raise ValueError('insufficient gain')
    a = 3**bound - 2**bound
    d = 3**bound - 2 ** (bound + 1)
    h = exact_quotient(a * (2**even_tail - 1), 3**odd_count)
    return {
        'B': bound,
        'r': repetitions,
        'S': width,
        'j': extra,
        'K': odd_count,
        'H': horizon,
        'e': even_tail,
        'a': a,
        'd': d,
        'h': h,
    }


def from_u(data: dict, value: int) -> tuple[int, int, int]:
    """Return (n,m,y) only after all specified integer constraints pass."""
    bound, repetitions, extra = (data[key] for key in ('B', 'r', 'j'))
    a, d, horizon, odd_count, even_tail, h = (
        data[key] for key in ('a', 'd', 'H', 'K', 'e', 'h')
    )
    if value <= 0 or value % 2 ** data['S']:
        raise ValueError('endpoint depth congruence')
    coefficient = exact_quotient(2**even_tail * value - h, 3 ** (bound * extra))
    if coefficient < 1:
        raise ValueError('positive coefficient required')
    n = exact_quotient(2**horizon * value - a, d)
    y = exact_quotient(3**odd_count * value - a, d)
    m = exact_quotient(2 ** ((bound + 1) * (repetitions + extra)) * coefficient - a, d)
    return n, m, y


def construct(data: dict) -> tuple[int, int]:
    """Construct the least CRT representative with coefficient A>=1."""
    d, a, horizon, even_tail, h = (data[key] for key in ('d', 'a', 'H', 'e', 'h'))
    ternary_modulus = 3 ** (data['B'] * data['j'])
    residue_d = 0 if d == 1 else a * pow(2**horizon, -1, d) % d
    value, period = crt(
        [
            (0, 2 ** data['S']),
            (residue_d, d),
            (
                h * pow(2**even_tail, -1, ternary_modulus) % ternary_modulus,
                ternary_modulus,
            ),
        ]
    )
    minimum = (h + ternary_modulus + 2**even_tail - 1) // 2**even_tail
    if value < minimum:
        value += ((minimum - value + period - 1) // period) * period
    return value, period


def replay(start: int, word: tuple[int, ...], bound: int) -> int:
    """Replay actual positive shortcut steps and the final depth guard."""
    x = start
    forbidden = (1 << (bound + 1)) - 1
    for parity in word:
        if x <= 0 or x % (forbidden + 1) == forbidden or x % 2 != parity:
            raise ValueError('positive actual parity or depth guard failed')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    if x <= 0 or x % (forbidden + 1) == forbidden:
        raise ValueError('positive endpoint depth guard failed')
    return x


def rejected(function: Callable[..., object], *args: object) -> bool:
    """A damaged mathematical input must be rejected explicitly."""
    try:
        function(*args)
    except ValueError:
        return True
    return False


def main() -> int:
    """Check all retained controls, with failures surviving python -O."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    raw = json.loads((Path(__file__).parent / 'assets/controls.json').read_text())
    expected = [
        (2, 1, 8, 36),
        (2, 2, 8, 318),
        (3, 1, 6, 24),
        (3, 2, 6, 644),
        (4, 1, 7, 41),
        (5, 1, 8, 85),
    ]
    cases = [tuple(row[key] for key in ('B', 'r', 'S', 'j')) for row in raw['cases']]
    check.check('all six exact parameter controls are retained', cases == expected)
    first = None
    for case in cases:
        data = parameters(*case)
        value, period = construct(data)
        bound, repetitions, width, extra = case
        block = (1,) * bound + (0,)
        short_word = block * repetitions
        long_word = block * (repetitions + extra) + (0,) * data['e']
        points = []
        correct = period == data['d'] * 2**width * 3 ** (bound * extra)
        for incoming in (value, value + period):
            n, m, y = from_u(data, incoming)
            points.append(n)
            correct &= 1 < m < n and y > 0
            correct &= replay(n, short_word, bound) == y
            correct &= replay(m, long_word, bound) == y
            correct &= len(long_word) > len(short_word)
            # Cross-multiply the strict shifted contraction bound.
            correct &= (data['d'] * m + data['a']) * 3 ** (bound * extra) < (
                data['d'] * n + data['a']
            ) * 2 ** (data['e'] + (bound + 1) * extra)
        correct &= points[1] - points[0] == 2 ** (data['H'] + width) * 3 ** (
            bound * extra
        )
        check.check(
            f'B={bound}, r={repetitions}: two actual positive capped coalescences',
            correct,
        )
        if first is None:
            first = data, value, from_u(data, value), short_word, long_word
    if first is None:
        return check.finish()
    data, value, (n, m, _y), short_word, long_word = first
    check.check(
        'missing endpoint congruence is rejected', rejected(from_u, data, value + 1)
    )
    check.check(
        'missing ternary divisibility is rejected',
        rejected(from_u, data, value + 2 ** data['S']),
    )
    check.check(
        'an insufficient extra-block gain is rejected', rejected(parameters, 2, 1, 8, 1)
    )
    check.check(
        'a damaged smaller start fails actual path replay',
        rejected(replay, m + 1, long_word, 2),
    )
    check.check(
        'negative starts are excluded by the same positive replay',
        rejected(replay, -n, short_word, 2),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
