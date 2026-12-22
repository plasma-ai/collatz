"""Affine identities, small scalar paths and the exact five-cycle modulo 28."""

from __future__ import annotations

import csv
import re
from collections.abc import Callable
from pathlib import Path


def check_cycle(check: Callable[[str, bool], bool]) -> None:
    """Check all 28 rows, keeping the six parameters independent."""
    with (Path(__file__).resolve().parents[1] / 'assets' / 'table28.csv').open(newline='') as f:
        header, zero, *rows = csv.reader(f)
    if not check(
        'modulus 28 header, division row and exact residue coverage',
        header == ['r', 'a', 'b', 'm', 'o', 'o_next', 'control', 'next', 'dx', 'dy']
        and zero == ['0', '', '', '', '', '', 'z/28', '', '', '']
        and [row[0] for row in rows] == list(map(str, range(1, 28))),
    ):
        return

    # (i, j, o) means z = 2^(i+X) 7^(j+2Y) + o.
    controls = {
        'D': (1, 1, 1),
        'F': (1, 1, 12),
        'H': (0, 1, 2),
        'A': (0, 1, 4),
        'B': (0, 1, 13),
        'R': (3, 0, 17),
        'U': (4, 0, 3),
        'Ceven': (2, 0, 6),
        'Codd': (4, 0, 7),
        'Eeven': (4, 0, 5),
        'Eodd': (4, 0, 8),
    }

    def encode(s: str, x: int, y: int = 0) -> int:
        i, j, o = controls[s]
        return 2 ** (i + x) * 7 ** (j + 2 * y) + o

    # An affine expression is determined by its value at one point and
    # differences along the coordinate axes. The base point also gives
    # small scalar examples satisfying P=T UA/11 and Q=T V/31.
    base = {'K': 3, 'UA': 5, 'V': 7, 'T': 1023, 'P': 465, 'Q': 231}
    table = {0: (1, 0)}
    lower = {}
    for axis in (None, *base):
        param = {key: n + (axis == key) for key, n in base.items()}

        def value(expr: str, param: dict[str, int] = param) -> int:
            term = re.fullmatch(r'(-?)(2?)([A-Z]+)([+-]\d+)?', expr)
            if not term:
                return int(expr)
            sign, coeff, key, shift = term.groups()
            return (-1 if sign else 1) * int(coeff or 1) * param[key] + int(shift or 0)

        # Representative (X,Y) for each outgoing branch of each control.
        moves = {}
        for s, stride, amount, dest in (
            ('D', 2 * param['K'], 1, 'Eeven'),
            ('F', 1296, 1, 'Ceven'),
            ('H', 5, 1, 'R'),
            ('A', 11, param['UA'], 'Eeven'),
            ('B', 31, param['V'], 'Eeven'),
        ):
            moves[encode(s, stride) % 28] = (s, s, -stride, amount)
            moves[encode(s, 0) % 28] = (s, dest, 0, 0)
        for s, dest, x in (
            ('H', 'Codd', 1),
            ('A', 'U', param['P']),
            ('B', 'U', param['Q']),
        ):
            moves[encode(s, 1) % 28] = (s, dest, x - 1, 0)
        for s, dest, amount, exit_to in (
            ('R', 'R', 16, 'H'),
            ('U', 'U', param['T'], 'D'),
            ('Ceven', 'Codd', 5, 'F'),
            ('Codd', 'Ceven', 5, 'H'),
            ('Eeven', 'Eodd', param['K'], 'D'),
            ('Eodd', 'Eeven', param['K'], 'H'),
        ):
            moves[encode(s, 0, 1) % 28] = (s, dest, amount, -1)
            moves[encode(s, 0) % 28] = (s, exit_to, 0, 0)
        for x, dest in [(1, 'A'), (2, 'B')]:
            moves[encode('Ceven', x) % 28] = ('Ceven', dest, 0, 0)

        ok = set(moves) == set(range(1, 28))
        for r, (_, a0, b0, m0, o, d, s, dest, dx, dy) in enumerate(rows, 1):
            i, j, offset = controls[s]
            h, l7, target = controls[dest]
            a, b, m, x, y = map(value, (a0, b0, m0, dx, dy))
            ok &= moves.get(r) == (s, dest, x, y)
            ok &= (int(o), int(d)) == (offset, target)
            ok &= (a, b) == (2 * m + h - i + x, m + l7 - j + 2 * y)
            if axis is None:
                lower[r] = (a, b, m)
                ok &= min(a, b) >= 0 and a + b > 0 and m >= 1
                ok &= r >= offset > 0 and target > 0
                factor = 2**a * 7**b
                table[r] = (28 * factor, (r - offset) * factor + 28**m * target)
            else:
                ok &= all(n >= low for n, low in zip((a, b, m), lower[r]))
                # Decreasing m by one would make a or b negative.
                lo_a, lo_b, _ = lower[r]
                ok &= (a == lo_a < 2) if lo_b else (b == 0)
                if r in (15, 21):
                    ok &= (a, b, m) == lower[r]  # The cycle is parameter independent.
        if not check(
            f'27 ordinary control tests and exponent identities at {axis or "base"}', ok
        ):
            return

    # The true exponents only increase from these lower bounds. All
    # ordinary rows have integral slope > 1. Only row 0 has slope 1/28.
    check(
        'ordinary rows increase z and give multiples of 28',
        all(a > 28 and b > r and b % 28 == 0 for r, (a, b) in table.items() if r),
    )
    check(
        'the unique slope 1/28 forces least modulus 28',
        [r for r, (a, _) in table.items() if a == 1] == [0],
    )
    seen = set()

    def step(z: int) -> int:
        q, r = divmod(z, 28)
        seen.add(r)
        a, b = table[r]
        return a * q + b

    # Codd at the stop is 15 mod 196. Two points determine the affine
    # paths on that progression because each pair uses the same residue.
    check(
        'stop congruences',
        all(pow(a, 6, 21) == 1 for a in (11, 31, 5))
        and 341**10 * 5**29 % 21 == 20
        and pow(2, 21, 49) == 1
        and encode('Codd', 20) % 196 == 15,
    )
    for n in (0, 1):
        initial = z = 15 + 196 * n
        path = []
        for _ in range(5):
            path.append(z)
            z = step(z)
        check(
            f'least period five for 15 + 196n at n={n}',
            path == [initial, 588 + 6272 * n, 21 + 224 * n, 784 * initial, 28 * initial]
            and [v % 28 for v in path] == [15, 0, 21, 0, 0]
            and z == initial,
        )

    seen.clear()
    for s, x, dest, target in (
        ('H', 6, 'F', 6),
        ('H', 30, 'F', 96),
        ('F', 1296 * 2, 'A', 10),
        ('F', 1296 * 4, 'B', 20),
        ('F', 1296 * 3, 'H', 15),
        ('F', 1296 * 6, 'F', 30),
        ('F', 1296 * 25, 'Codd', 125),
        ('A', 22, 'H', 15),
        ('B', 62, 'H', 21),
        ('A', 12, 'H', 1395),
        ('B', 32, 'H', 231),
    ):
        z, end = encode(s, x), encode(dest, target)
        for _ in range(50_000):
            z = step(z)
            if z == end:
                break
        check(f'28-row trace from {s}({x}) to {dest}({target})', z == end)
    check('the eleven scalar traces visit all 28 residues', seen == set(range(28)))
