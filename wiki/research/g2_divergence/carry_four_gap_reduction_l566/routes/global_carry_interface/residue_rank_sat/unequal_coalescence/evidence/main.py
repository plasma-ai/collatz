"""Exact endpoint counterexamples and symbolic positive-cone controls.

Run from the repository root with uv run --no-sync python <this path>.
For endpoint pairs (2043,2299), (59,67), (7163,7651), check every smaller
positive start until one or the first forbidden residue modulo eight.
Completion, rather than a time cutoff, proves absence at every horizon
for these finite start sets. Retain exact actual prefixes and whole-future
standing. Check one power-of-two exponent by modular arithmetic only,
32 actual long 110 segments, and carry-one continuations of lengths 1..64.
Replay all 36 integral maximal-block/terminal-spacer predecessors in the
declared finite endpoint domain and check their exact size/height boundaries.
The symbolic very large integer is never constructed or traversed.
Integer arithmetic; standard library and tools only; no solver or files
written. Full and quick scopes coincide; expected runtime a few seconds.
These checks exclude no divergent positive orbit.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from itertools import pairwise
from pathlib import Path

from tools import Checker, evidence_parser


def shortcut(x: int) -> int:
    """Evaluate the shortcut map with its actual parity."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return v_2(x+1), refusing the singular argument -1."""
    value = abs(x + 1)
    if not value:
        raise ValueError('infinite depth')
    return (value & -value).bit_length() - 1


def future(start: int, limit: int = 10000) -> tuple[str, tuple[int, ...]]:
    """Complete a positive path to one or cap exit; limits never certify."""
    if start <= 0:
        raise ValueError('positive start required')
    path = []
    seen = set()
    x = start
    while x != 1 and x % 8 != 7:
        if x in seen or len(path) >= limit:
            raise ValueError('uncompleted finite-start check')
        seen.add(x)
        path.append(x)
        x = shortcut(x)
    return ('one' if x == 1 else 'exit'), (*path, x)


def forest(n: int, endpoint: int) -> tuple[bool, dict]:
    """Check every smaller start, with an exact domain and complete paths."""
    if n <= 1 or endpoint <= 2 or endpoint % 8 == 7:
        raise ValueError('endpoint-control domain')
    totals = {'one': 0, 'exit': 0, 'max_vertices': 0, 'max_value': 0}
    absent = True
    for start in range(1, n):
        status, path = future(start)
        absent &= endpoint not in path
        totals[status] += 1
        totals['max_vertices'] = max(totals['max_vertices'], len(path))
        totals['max_value'] = max(totals['max_value'], max(path))
    if totals['one'] + totals['exit'] != n - 1:
        raise ValueError('smaller-start coverage')
    return absent, totals


def replay(start: int, word: str, bound: int = 2) -> int:
    """Check literal positive parity words and their full endpoint guard."""
    x = start
    for symbol in word:
        if symbol not in '01' or x <= 0 or depth(x) > bound or x % 2 != int(symbol):
            raise ValueError('invalid actual capped path')
        x = shortcut(x)
    if x <= 0 or depth(x) > bound:
        raise ValueError('invalid actual capped endpoint')
    return x


def discrete_log_two(unit: int, exponent: int) -> tuple[int, int]:
    """Lift an exponent modulo powers of three, checking every lift."""
    if unit % 3 == 0 or exponent < 1:
        raise ValueError('unit and positive exponent required')
    power = 0 if unit % 3 == 1 else 1
    modulus, order = 3, 2
    for _ in range(1, exponent):
        choices = [
            power + digit * order
            for digit in range(3)
            if pow(2, power + digit * order, 3 * modulus) == unit % (3 * modulus)
        ]
        if len(choices) != 1:
            raise ValueError('nonunique discrete-log lift')
        power = choices[0]
        modulus *= 3
        order *= 3
    return power, order


def rejected(function: Callable[..., object], *args: object, **kwargs: object) -> bool:
    """Check rejection of a damaged input without assert."""
    try:
        function(*args, **kwargs)
    except ValueError:
        return True
    return False


def main() -> int:
    """Run exact finite evidence, with failure propagated under -O."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    data = json.loads((Path(__file__).parent / 'assets/controls.json').read_text())
    endpoint_rows = data['endpoints']
    check.check(
        'three exact endpoint witnesses are retained',
        [(row['n'], row['y'], row['word']) for row in endpoint_rows]
        == [(2043, 2299, '110'), (59, 67, '110'), (7163, 7651, '11011011010')],
    )
    for row in endpoint_rows:
        absent, totals = forest(row['n'], row['y'])
        status, _path = future(row['n'])
        correct = replay(row['n'], row['word']) == row['y']
        correct &= status == row['future_status']
        correct &= totals == {key: row[key] for key in totals}
        check.check(
            f'n={row["n"]}: complete smaller-start forest and actual prefix',
            absent and correct,
        )
    vertices = data['first_break']
    check.check(
        'the first nonmaximal block is tested after three maximal blocks',
        vertices == [7163, 8059, 9067, 10201, 7651]
        and [depth(x) for x in vertices[:-1]] == [2, 2, 2, 1]
        and all(replay(x, '1' * depth(x) + '0') == y for x, y in pairwise(vertices))
        and vertices[-1] >= vertices[0],
    )
    present, _ = forest(59, 5)
    check.check('an endpoint with a smaller ancestor is detected', not present)
    check.check(
        'an unfinished path is rejected rather than certified',
        rejected(future, 59, limit=2),
    )

    control = data['power_control']
    r, e, j, width = (control[key] for key in ('r', 'e', 'j', 'S'))
    unit, remainder = divmod(5 * (2**e - 1), 9**r)
    power, period = discrete_log_two(unit, 2 * j)
    selected_width = (power - e) % period
    if selected_width < max(8, 3 * j + 1):
        selected_width += period
    check.check(
        'the large symbolic power control satisfies the exact integral congruence',
        (r, e, j) == (1, 6, 36)
        and remainder == 0
        and width == selected_width
        and period == control['period']
        and pow(2, width + e, 9**j) == unit % 9**j
        and 9**j > 2 ** (e + 3 * j)
        and width > 3 * j,
    )
    check.check(
        'shifting the chosen exponent breaks the tested congruence',
        pow(2, width + e + 1, 9**j) != unit % 9**j,
    )

    fixed = data['fixed_endpoint_domain']
    exact_domain = fixed == {
        'bounds': [2, 3, 4],
        'endpoint_max': 128,
        'block_min': 2,
        'block_max': 4,
        'tail_max': 20,
        'integral_counts': [29, 3, 4],
    }
    counts = []
    for bound in fixed['bounds']:
        a, d = 3**bound - 2**bound, 3**bound - 2 ** (bound + 1)
        count = 0
        for y in range(1, fixed['endpoint_max'] + 1):
            if depth(y) > bound:
                continue
            for k in range(fixed['block_min'], fixed['block_max'] + 1):
                for e in range(fixed['tail_max'] + 1):
                    coefficient, remainder = divmod(d * 2**e * y + a, 3 ** (bound * k))
                    if remainder:
                        continue
                    m, remainder = divmod(2 ** ((bound + 1) * k) * coefficient - a, d)
                    exact_domain &= remainder == 0 and m > 1 and y % 3 != 0
                    word = ('1' * bound + '0') * k + '0' * e
                    exact_domain &= replay(m, word, bound) == y
                    shifted = (d * 2**e * y + a) * 2 ** ((bound + 1) * k)
                    exact_domain &= shifted == (d * m + a) * 3 ** (bound * k)
                    exact_domain &= shifted < (d * (m + 1) + a) * 3 ** (bound * k)
                    k_max = ((d * m + a).bit_length() - 1) // (bound + 1)
                    exact_domain &= k <= k_max
                    exact_domain &= (d * y + a) * 2 ** ((bound + 1) * k_max) < (
                        d * (m + 1) + a
                    ) * 3 ** (bound * k_max)
                    count += 1
        counts.append(count)
    check.check(
        'all 36 fixed-endpoint lifts have actual words and exact size/height bounds',
        exact_domain and counts == fixed['integral_counts'],
    )

    long_words = True
    for repetitions in range(1, 33):
        n = 2 ** (8 + 3 * repetitions) - 5
        y = replay(n, '110' * repetitions)
        long_words &= y == 9**repetitions * 2**8 - 5 and y > n
    check.check(
        '32 complete actual maximal-run controls keep every depth guard', long_words
    )

    continuations = True
    for length in range(1, 65):
        for bit in (0, 1):
            word = (bit,) * length + (1,)
            high = sum(digit << i for i, digit in enumerate(word))
            n = 3 + 8 * high
            carry = 1
            output = [1, 0]
            for digit in word:
                value = 3 * digit + carry
                output.append(value % 2)
                carry = value // 2
            while carry:
                output.append(carry % 2)
                carry //= 2
            expected = (1 - bit,) + (bit,) * (length - 1)
            continuations &= tuple(output[2 : 2 + length]) == expected
            continuations &= output[-1] == 1 and n > 1 and depth(n) == 2
            continuations &= sum(
                digit << i for i, digit in enumerate(output)
            ) == shortcut(n)
    check.check(
        'carry-one forcing tails have canonical positive extensions and full flushes',
        continuations,
    )
    negative_cycle = (-5, -7, -10)
    positive_twin = (5, 7, 10)
    check.check(
        'sign boundary uses the conjugate depth and excludes negative starts',
        all(
            shortcut(x) == negative_cycle[(i + 1) % 3]
            for i, x in enumerate(negative_cycle)
        )
        and [depth(-x) for x in positive_twin] == [2, 1, 0]
        and [depth(x) for x in positive_twin] == [1, 3, 0]
        and rejected(replay, -5, '110'),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
