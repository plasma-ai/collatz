"""Check L14484 by enumerating the two odd return graphs with smooth endpoints.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/evidence/main.py

Full mode tests all 262144 radicands through prime 67. Allow several
minutes on one core with a C++17 compiler. Quick mode checks both signs
through prime 23 against unscreened Pell enumeration in a few seconds.
The helper uses unsigned 64-bit arithmetic. Python uses exact integers.
The proof justifies the denominator screen and the index ceiling.
"""

from __future__ import annotations

import subprocess
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

PRIMES = tuple(p for p in range(2, 68) if all(p % j for j in range(2, isqrt(p) + 1)))


def smooth(n: int, bound: int) -> bool:
    for p in PRIMES:
        if p > bound:
            break
        while n % p == 0:
            n //= p
    return n == 1


def screen(values: list[int]) -> list[tuple[int, int]]:
    """Check that the helper accounts for every input in order."""
    lines = []
    for index, d in enumerate(values):
        root = isqrt(d)
        lines.append(f'{index} {root} {d - root**2}\n')
    with TemporaryDirectory() as folder:
        source = Path(__file__).parent / 'util' / 'denominator.cpp'
        binary = Path(folder) / 'denominator'
        subprocess.run(
            ['c++', '-std=c++17', '-O3', str(source), '-o', str(binary)], check=True
        )
        result = subprocess.run(
            [str(binary)],
            input=''.join(lines),
            text=True,
            capture_output=True,
            check=True,
        )
    survivors = []
    for index, line in zip(range(len(values)), result.stdout.splitlines(), strict=True):
        row, k, bits = map(int, line.split())
        if row != index or k < 1 or bits < 0:
            raise ValueError(f'bad row at {index}')
        if bits >= (k - 1) // 2:
            survivors.append((values[index], k))
    return survivors


def unit(d: int) -> tuple[int, int, int]:
    """Run the whole continued fraction to the first norm-one convergent."""
    root = isqrt(d)
    m, t = 0, 1
    a, b, x, y = 0, 1, 1, 0
    steps = 0
    while True:
        digit = (root + m) // t
        a, x = x, digit * x + a
        b, y = y, digit * y + b
        m = digit * t - m
        t = (d - m * m) // t
        steps += 1
        if t == 1:
            if x * x - d * y * y != 1:
                raise ValueError(f'bad convergent at {d}')
            return x, y, steps


def graphs(rows: list[tuple[int, int]], bound: int) -> dict[int, dict[int, int]]:
    edges: dict[int, dict[int, int]] = {1: {}, -1: {}}
    for d, k in rows:
        a, b, steps = unit(d)
        if k and steps != 2 * k:
            raise ValueError(f'bad midpoint at {d}')
        if b % 3 == 0 or not smooth(b, bound):
            continue
        x, y = 1, 0
        for _ in range((bound + 1) // 2):
            x, y = a * x + b * d * y, a * y + b * x
            if y % 3 == 0 or not smooth(y, bound):
                continue
            for sign, graph in edges.items():
                z, r = divmod(x - sign, 6)
                if r or z % 2 == 0 or z % 3 == 0:
                    continue
                target = 3 * z + sign
                target //= target & -target
                if not smooth(z, bound) or not smooth(target, bound):
                    raise ValueError(f'bad edge from {z}')
                graph[z] = target
    return edges


def cycles(edges: dict[int, int]) -> list[list[int]]:
    found = []
    for start in sorted(edges):
        walk = [start]
        while walk[-1] in edges:
            y = edges[walk[-1]]
            if y <= start or y in walk:
                if y == start:
                    found.append(walk)
                break
            walk.append(y)
    return found


def main() -> int:
    args = evidence_parser('Enumerate both smooth odd return graphs.').parse_args()
    checker = Checker()
    bound = 23 if args.quick else 67
    values = [3]
    for p in PRIMES:
        if p != 3 and p <= bound:
            values += [d * p for d in values]
    checker.check('all radicands', len(set(values)) == (256 if args.quick else 262144))
    rows = screen(values)
    print(f'Prime bound {bound}, {len(values)} radicands, {len(rows)} retained')
    edges = graphs(rows, bound)
    if args.quick:
        direct = graphs([(d, 0) for d in values], bound)
        checker.check('both unscreened graphs through 23', edges == direct)
    else:
        checker.check(
            'positive sign', len(edges[1]) == 394 and max(edges[1]) == 1205545875499
        )
        checker.check('retained radicands', len(rows) == 6143)
        checker.check(
            'negative sign', len(edges[-1]) == 352 and max(edges[-1]) == 1527430445875
        )
        mirror = {x: y for x, y in edges[-1].items() if smooth(x, 61) and smooth(y, 61)}
        checker.check(
            'negative sign through 61',
            len(mirror) == 279 and max(mirror) == 1527430445875,
        )
    expected = [[1], [5, 7]]
    if not args.quick:
        expected.append([17, 25, 37, 55, 41, 61, 91])
    for sign, graph in edges.items():
        print(f'Sign {sign}, {len(graph)} edges, largest input {max(graph)}')
        checker.check(
            f'cycles at sign {sign}',
            cycles(graph) == ([[1]] if sign == 1 else expected),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
