"""Exact author evidence for the Goodstein source application.

From the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/\
outside_methods/goodstein_descent/evidence/main.py

Inputs: assets/controls.json. Exact integers, stdlib and tools only.
Full 203-step terminating control; five three-peak completions; three
delayed-exit completions; every deep nontrivial selected jump within those
eight prefixes. The endpoint bound covers the infinite future. No H1
decision or universal exit theorem is inferred. Default and --quick agree;
a few seconds expected, and no files written.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    return ((n + 1) & -(n + 1)).bit_length() - 1


def carry(word: str) -> int:
    value = 0
    for i, bit in enumerate(map(int, word)):
        value = 3**bit * value + bit * 2**i
    return value


def lift(value: int, base: int, target: int) -> int:
    if value < 0 or not 2 <= base < target:
        raise ValueError('invalid base-change domain')
    total = exponent = 0
    while value:
        value, digit = divmod(value, base)
        if digit:
            total += digit * target**lift(exponent, base, target)
        exponent += 1
    return total


def ordinal(value: int, base: int) -> tuple:
    if value < 0 or base < 2:
        raise ValueError('invalid ordinal domain')
    terms = []
    exponent = 0
    while value:
        value, digit = divmod(value, base)
        if digit:
            terms.append((ordinal(exponent, base), digit))
        exponent += 1
    return tuple(reversed(terms))


def pd_times(values: list[int]) -> list[int]:
    scores = [3 * depth(n) - 2 * i for i, n in enumerate(values)]
    maximum = scores[-1]
    result = []
    for i in reversed(range(len(values))):
        if scores[i] >= maximum:
            result.append(i)
        maximum = max(maximum, scores[i])
    return list(reversed(result))


def completion(prefix: str, checks: Checker, label: str) -> tuple[list[int], list[int]]:
    ones = prefix.count('1')
    length = len(prefix)
    padding = 3 * ones
    total = length + padding
    cp = carry(prefix)
    n = -cp * pow(3**ones, -1, 1 << total) % (1 << total)
    value = n
    values = [value]
    guards = True
    for bit in prefix:
        guards &= value % 2 == int(bit)
        value = step(value)
        values.append(value)
    for _ in range(padding):
        guards &= value % 2 == 0
        value = step(value)
    checks.check(f'{label}: canonical positive seed and all branch guards',
                 prefix[0] == '1' and ones >= 3 and 0 < n < 1 << total and guards)
    checks.check(f'{label}: exact endpoint and infinite-future bound',
                 value * (1 << total) == 3**ones * n + cp
                 and 1 <= value <= 3**ones
                 and (value + 1)**3 < 1 << (2 * padding))
    return values, pd_times(values)


def check_jumps(values: list[int], positions: list[int], checks: Checker, label: str) -> None:
    good = True
    count = 0
    for p, q in zip(positions, positions[1:]):
        n, y = values[p], values[q]
        d, e, h = depth(n), depth(y), q - p
        if d < 15 or h == 1:
            continue
        count += 1
        a = e - d
        if a < 10:
            good = False
            continue
        good &= (
            h >= d + 1 and 2 * h <= 3 * a + 4
            and 3 ** (3 * a + 4) < 2 ** (5 * a + 4)
            and y + 1 < (1 << a) * (n + 1)
        )
    checks.check(f'{label}: every deep nontrivial selected jump',
                 good and count >= 1)
    print(f'{label}: {count} qualifying jumps checked')


def check_terminal(row: dict, checks: Checker) -> None:
    value = row['seed']
    values = [value]
    actual = ''
    for _ in row['word']:
        actual += str(value % 2)
        value = step(value)
        values.append(value)
    checks.check('small control: full word and exact eventual tail',
                 actual == row['word'] and value == 1 and step(value) == 2
                 and step(step(value)) == 1 and 1 not in values[:-1])
    positions = pd_times(values)
    checks.check('small control: whole-future pd inventory through time 10',
                 [p for p in positions if p <= 10] == [0, 7, 8, 9, 10])
    checks.check('small control: named states and depths',
                 all(values[r['time']] == r['value']
                     and depth(values[r['time']]) == r['depth']
                     for r in row['marks']))
    a = ordinal(values[0] + 1, 64)
    b = ordinal(values[7] + 1, 1024)
    c = ordinal(values[10] + 1, 128)
    changed = lift(values[0] + 1, 64, 128)
    checks.check('small control: jump falls and countdown composition rises',
                 b < a < c and changed == row['base_change'] < values[10] + 1)


def check_three_peak(row: dict, checks: Checker) -> None:
    d = row['depth']
    e, b = d + 1, (5 * d + 2) // 3
    c = (5 * e + 2) // 3
    prefix = '1' * d + '0' + '1' * b + '0' + '1' * c
    label = f'three peaks d={d}'
    values, positions = completion(prefix, checks, label)
    x, y = values[0] + 1, values[b] + 1
    checks.check(f'{label}: marked pd positions and finite floor',
                 0 in positions and b in positions
                 and depth(values[0]) == d and depth(values[b]) == e
                 and all(depth(values[t]) >= e for t in positions if 0 < t <= b))
    total = len(prefix) + 3 * prefix.count('1')
    changed = lift(x, 1 << d, 1 << e)
    checks.check(f'{label}: small seed, literal carrier, reversed base change',
                 values[0].bit_length() == row['seed_bits'] and total <= 18 * d
                 and (1 << b) * y == 3**(b - 1) * x + 3**(b - e) * (1 << (e - 1))
                 and y > (1 << 18) * x >= changed
                 and ordinal(y, 1 << e) > ordinal(x, 1 << d))
    check_jumps(values, positions, checks, label)


def check_delayed(row: dict, checks: Checker) -> None:
    s = row['s']
    d, e, b, c = 48 * s, 48 * s + 1, 80 * s, 80 * s + 2
    prefix = '1' * d + '0' + '1' * b + ('0' + '1' * c) * (3 * s)
    label = f'delayed exit s={s}'
    values, positions = completion(prefix, checks, label)
    length = len(prefix)
    first_low = next((p for p in positions if p > b and depth(values[p]) <= d), None)
    checks.check(f'{label}: named seed, mark, and first low pd time',
                 values[0] == int(row['seed_hex'], 16)
                 and values[b] == int(row['marked_value_hex'], 16)
                 and first_low == row['first_low'] == length - d
                 and 0 in positions and b in positions
                 and depth(values[0]) == d and depth(values[b]) == e)
    if first_low is None:
        return
    checks.check(f'{label}: all intervening pd depths and exact exit delay',
                 all(depth(values[p]) >= e for p in positions if 0 < p < first_low)
                 and first_low - b == 240 * s * s + 9 * s + 1)
    total = length + 3 * prefix.count('1')
    degree = 20 * s + 12
    x, y = values[0] + 1, values[b] + 1
    changed = lift(x, 1 << d, 1 << e)
    checks.check(f'{label}: polynomial bound and literal positive carrier',
                 total == 960 * s * s + 539 * s + 1
                 and total <= d * degree and degree < 1 << d
                 and b >= 2 * degree + 3
                 and (1 << b) * y == 3**(b - 1) * x + 3**(b - e) * (1 << (e - 1)))
    checks.check(f'{label}: strict ordinal rise',
                 y > (1 << degree) * x >= changed
                 and ordinal(y, 1 << e) > ordinal(x, 1 << d))
    check_jumps(values, positions, checks, label)


def main() -> int:
    parser = evidence_parser(__doc__)
    parser.add_argument('--assets', type=Path,
                        default=Path(__file__).parent / 'assets' / 'controls.json')
    args = parser.parse_args()
    checks = Checker()
    data = json.loads(args.assets.read_text())
    terminal = data.get('terminal', {})
    triples = data.get('three_peak', [])
    delays = data.get('delayed', [])
    coverage = (
        terminal.get('seed') == 350660031
        and isinstance(terminal.get('word'), str)
        and len(terminal['word']) == 203 and set(terminal['word']) <= {'0', '1'}
        and [row.get('time') for row in terminal.get('marks', [])] == [0, 7, 10]
        and terminal.get('base_change') == 5488937856
        and [row.get('depth') for row in triples] == [32, 33, 50, 64, 128]
        and [row.get('s') for row in delays] == [1, 2, 4]
        and all(isinstance(row.get('seed_hex'), str)
                and isinstance(row.get('marked_value_hex'), str)
                and isinstance(row.get('first_low'), int) for row in delays)
    )
    checks.check('required exact witness coverage', coverage)
    if not coverage:
        return checks.finish()
    check_terminal(terminal, checks)
    for row in triples:
        check_three_peak(row, checks)
    for row in delays:
        check_delayed(row, checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
