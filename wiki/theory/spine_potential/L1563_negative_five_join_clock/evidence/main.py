"""Replay the complete finite obligations of L1563 using exact integers."""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser


def step(value: int, sign: int = 1) -> int:
    return (3 * value + sign) // 2 if value & 1 else value // 2


def depth(value: int) -> int:
    return (value & -value).bit_length() - 1


def height(value: int) -> int:
    d = depth(value + 1)
    return (1 << d) * ((value + 1) >> d) ** 9


def candidates() -> set[int]:
    values = set()
    for d in range(33):
        maximum = 5 * 2 ** ((8 * d + 14) // 9)
        for b in range(1, (maximum - 1) // (1 << d) + 1, 2):
            z = 1 + (1 << d) * b
            if z >= 5:
                values.add(z)
    return values


def valid_path(source: int, path: list[int]) -> bool:
    terminals = {1, 5, 17}
    return (
        bool(path)
        and path[0] == source
        and path[-1] in terminals
        and all(value > 0 and value not in terminals for value in path[:-1])
        and all(step(left, -1) == right for left, right in zip(path, path[1:]))
    )


def stem(source: int, path: list[int]) -> tuple[int, int, int, int, int, int]:
    u = len(path) - 1
    v = sum(value & 1 for value in path[:-1])
    d = depth(source - 1)
    twice_k = 2 * u - 3 * v
    twice_e = 9 * twice_k - 16 * (d - 2)
    return source, u, v, d, twice_k, twice_e


def literal(source: int, word: str) -> tuple[int, bool]:
    value = source
    valid = value > 0
    for letter in word:
        valid = valid and (value & 1) == int(letter)
        value = step(value)
        valid = valid and value > 0
    return value, valid


def main() -> int:
    parser = evidence_parser(__doc__ or '')
    parser.parse_args()
    checker = Checker()
    certificate = json.loads(
        Path(__file__).with_name('assets').joinpath('shadow_paths.json').read_text()
    )
    paths = {int(key): value for key, value in certificate.items()}
    inputs = candidates()
    checker.check('complete 63-source input set', set(paths) == inputs and len(inputs) == 63)
    checker.check('maximum source', max(inputs) == 2**32 + 1)
    for cycle in ([1], [5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]):
        checker.check(
            f'disjoint terminal cycle at {cycle[0]}',
            [step(value, -1) for value in cycle] == cycle[1:] + cycle[:1]
            and len(set(cycle)) == len(cycle),
        )
    all_valid = set(paths) == inputs
    for source in sorted(inputs):
        ok = valid_path(source, paths.get(source, []))
        all_valid = checker.check(f'complete native path from {source}', ok) and all_valid
    if not all_valid:
        return checker.finish()

    one_inputs = {2**d + 1 for d in range(2, 19)}
    checker.check('all 17 one-extra inputs are retained', one_inputs <= inputs)
    one = []
    two = []
    for source in sorted(inputs):
        path = paths[source]
        row = stem(source, path)
        if path[-1] == 5 and row[2] % 2 == 0:
            if source in one_inputs and row[-1] <= 32:
                one.append(row)
            if row[-1] <= 60:
                two.append(row)
    checker.check('one-extra surviving stems', one == [(5, 0, 0, 2, 0, 0), (9, 7, 4, 3, 2, 2)])
    checker.check(
        'two-extra surviving stems',
        two == [
            (5, 0, 0, 2, 0, 0),
            (9, 7, 4, 3, 2, 2),
            (10, 1, 0, 0, 2, 50),
            (19, 5, 2, 1, 4, 52),
        ],
    )
    checker.check('unfinished and altered paths rejected', not valid_path(9, paths[9][:-1]) and not valid_path(9, [9, 5]))
    checker.check(
        'exact analytic constant comparisons',
        20**2 > 8 * 7**2
        and 2 * 4**2 > 5**2
        and 9**9 > 4 * 5**9
        and 3**9 < 2**15
        and 2 * 8**9 < 9**9,
    )
    checker.check('three-extra price constant', 2 * 16**9 < 27**9)
    checker.check('unit-source three-extra price constant', 16 * 17**9 < 27**9)
    for r in (1, 2, 3, 10, 30):
        for odd_t in (1, 3, 5, 101):
            s = 9 * odd_t
            n = 8**r * s - 5
            y = 9**r * s - 5
            q = (n + 1) // 4
            m0 = (8 * n - 5) // 9
            m1 = (16 * n - 1) // 9
            original = '110' * r
            words = ('110' * (r + 1), '1110010' + '110' * (r - 1))
            checker.check(f'original r={r}, t={odd_t}', literal(n, original) == (y, True) and q % 3 != 0)
            for m, word in zip((m0, m1), words):
                checker.check(
                    f'paid boundary donor {m}',
                    literal(m, word) == (y, True)
                    and word.count('1') == 2 * r + 2
                    and height(m) < height(n)
                    and height(2 * m) > height(n),
                )
    for r in (2, 3, 6, 10, 30):
        residue = (23 * pow(2 ** (3 * r - 2), -1, 27)) % 27
        if residue % 2 == 0:
            residue += 27
        for index in (0, 1, 2, 17):
            s = residue + 54 * index
            n = 8**r * s - 5
            y = 9**r * s - 5
            q = (n + 1) // 4
            m = (32 * n - 3) // 27
            word = '11101110010' + '110' * (r - 2)
            values = [n]
            for _ in range(3 * r):
                values.append(step(values[-1]))
            checker.check(
                f'three-extra repair r={r}, index={index}',
                q % 27 == 22
                and s % 9 != 0
                and literal(m, word) == (y, True)
                and word.count('1') == 2 * r + 3
                and m > n
                and height(m) < height(n)
                and min(map(height, values)) == height(n),
            )
    checker.check(
        'comparison progression separates the recorded cells',
        3003 % 216 == 195
        and 3456 % 216 == 0
        and 435 % 216 == 3
        and 648 % 216 == 0
        and depth(3004) == 2,
    )
    for r in (3, 4, 6, 10, 30):
        residue = (6 * pow(2 ** (3 * r - 2), -1, 27)) % 27
        if residue % 2 == 0:
            residue += 27
        for index in (0, 1, 2, 17):
            s = residue + 54 * index
            n = 8**r * s - 5
            y = 9**r * s - 5
            q = (n + 1) // 4
            m = (256 * n + 293) // 27
            word = '11111101000010010' + '110' * (r - 3)
            values = [n]
            for _ in range(3 * r):
                values.append(step(values[-1]))
            checker.check(
                f'unit-source three-extra repair r={r}, index={index}',
                q % 27 == 5
                and n % 3 == 1
                and s % 9 != 0
                and literal(m, word) == (y, True)
                and word.count('1') == 2 * r + 3
                and m > n
                and height(m) < height(n)
                and min(map(height, values)) == height(n),
            )
    checker.check('even-s control', literal(27, '110') == (31, True) and height(31) < height(27))
    checker.check(
        'divisible-Q one-extra control',
        literal(35, '110') == (40, True)
        and literal(23, '1110') == (40, True)
        and height(23) < height(35),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
