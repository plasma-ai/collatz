"""Check the two fourfold inequalities and exponent for L14499.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14499_coupled_mahler_count/evidence/main.py

Allow one minute for a full check. The quick check samples operator rows
after reconstructing both supports. NumPy handles bounded integer arrays.
All roots, powers and logarithm bounds use Python integers and fractions.
The all-length estimates and the projection argument are on paper.
"""

from __future__ import annotations

import zlib
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import isqrt
from pathlib import Path
from struct import Struct

import numpy as np

from tools import Checker, evidence_parser

DEN = 100000000
LEFT = 267490555
RIGHT = 261942026
ASSETS = Path(__file__).parent / 'assets'

# Section 1 in reading order. A negative entry rejects the bit.
REVERSED = [
    (0, 1), (2, -1), (3, 4), (5, 6), (7, -1), (8, 6), (9, -1),
    (10, -1), (0, 6), (3, -1), (3, 11), (12, -1), (13, -1), (3, 6),
]
FORWARD = [
    (0, 1), (2, -1), (0, 3), (4, -1), (5, -1), (6, -1),
    (7, -1), (8, -1), (0, 9), (10, -1), (0, -1),
]

Pair = tuple[int, int]
Table = list[Pair]
Rows = list[tuple[Pair, Pair]]


def recognizer(length: int, reverse: bool) -> Table:
    """Track the longest proper prefix of a forbidden word at the end."""
    x = Fraction(1)
    prefix = ''
    forbidden = []
    for _ in range(length):
        bit, x = divmod(3 * x / 2, 1)
        if bit == 0:
            word = prefix + '1'
            forbidden.append(word[::-1] if reverse else word)
        prefix += str(bit)

    suffixes = {w[:j] for w in forbidden for j in range(len(w))}
    states = sorted(suffixes, key=lambda w: (len(w), w))
    edges = []
    for w in states:
        row = []
        for bit in '01':
            v = w + bit
            if v.endswith(tuple(forbidden)):
                row.append(-1)
            else:
                row.append(max(i for i, u in enumerate(states) if v.endswith(u)))
        edges.append(tuple(row))

    # Merge suffixes with identical acceptance on all continuations.
    labels = [0] * len(states)
    while True:
        signatures = [tuple(labels[i] if i >= 0 else -1 for i in e) for e in edges]
        distinct = list(dict.fromkeys(signatures))
        refined = [distinct.index(sig) for sig in signatures]
        if refined == labels:
            break
        labels = refined

    # Number classes from the empty suffix in breadth-first order.
    order = [labels[0]]
    table = []
    for state in order:
        a, b = distinct[state]
        for child in (a, b):
            if child >= 0 and child not in order:
                order.append(child)
        table.append(
            (order.index(a) if a >= 0 else -1, order.index(b) if b >= 0 else -1)
        )
    return table


def pair_supports(
    table: Table, base: int, depth: int, pairs: list[Pair]
) -> dict[Pair, set[int]]:
    """Enumerate words directly using normalized place values in reading order."""
    width = base**depth
    unit = 2 if base == 3 else 3
    ratio = base * pow(unit, -1, width)
    values = []
    for start in range(len(table)):
        paths = [(start, 0)]
        for i in range(depth):
            place = pow(ratio, i, width)
            paths = [
                (child, (z + digit * place) % width)
                for s, z in paths
                for digit, child in enumerate(table[s])
                if child >= 0
            ]
        values.append({z for _, z in paths})
    return {
        (a, b): {(x + y) % width for x in values[a] for y in values[b]}
        for a, b in pairs
    }


def support(
    table: Table, base: int, depth: int, pairs: list[Pair], rows: Rows
) -> np.ndarray:
    """Pack each difference set into a bit mask by shifts and cyclic folding."""
    width = base**depth
    sums = pair_supports(table, base, depth, pairs)
    negative = {pair: sum(1 << (-x % width) for x in xs) for pair, xs in sums.items()}
    stride = (width + 7) // 8
    packed = bytearray()
    for left, right in rows:
        bits = 0
        for x in sums[left]:
            bits |= negative[right] << x
        mask = (bits | (bits >> width)) & ((1 << width) - 1)
        packed.extend(mask.to_bytes(stride, 'little'))
    data = np.frombuffer(packed, dtype=np.uint8).reshape(len(rows), stride)
    return np.unpackbits(data, axis=1, count=width, bitorder='little').view(np.bool_)


def read_vector(base: int, active: np.ndarray, numerator: int) -> np.ndarray:
    """Check the complete header and insert the omitted zeros in row order."""
    rows, width = active.shape
    if base == 3:
        path = ASSETS / 'cert_32_left_M14_d5_k7_2.zlib'
        fields = (b'L4CRT001', 0, 3, 2, 14, 5, 7, 2)
    else:
        path = ASSETS / 'cert_32_right_2adic_M11_d12.zlib'
        fields = (b'Q2CRT001', 3, 2, 11, 12)
    count = int(active.sum())
    header = Struct(f'<8s{len(fields) + 2}I2Q')
    size = header.size + 4 * count
    stream = zlib.decompressobj()
    raw = stream.decompress(path.read_bytes(), size + 1)
    if len(raw) != size or not stream.eof or stream.unused_data:
        raise ValueError(f'Wrong vector length for {path.name}')
    if header.unpack_from(raw) != (*fields, rows, width, count, numerator, DEN):
        raise ValueError(f'Wrong parameters for {path.name}')
    data = np.frombuffer(raw, dtype='<u4', offset=header.size)
    if not data.all():
        raise ValueError(f'Zero in the support of {path.name}')
    vector = np.zeros_like(active, dtype=np.uint32)
    vector[active] = data
    return vector


def left_ok(value: int, sums: list[int]) -> bool:
    """Round each scaled square root upward before clearing denominators."""
    scale = 10**24
    upper = sum(isqrt(scale * a**7 - 1) + 1 for a in sums if a)
    return DEN**7 * upper**2 <= scale * (LEFT * value)**7


def operator(
    checker: Checker, base: int, table: Table, rows: Rows, vector: np.ndarray, quick: bool
) -> None:
    """Apply every accepted digit quadruple, preserving its multiplicity."""
    width = vector.shape[1]
    index = {row: i for i, row in enumerate(rows)}
    # For a parent lift w + c W, the child index before swapping pairs is
    # unit * (w + c W - sigma) / base modulo W.
    unit = 2 if base == 3 else 3
    lifts = np.arange(base * width, dtype=np.int64).reshape(base, width)
    columns = {}
    for sigma in range(-2, 3):
        offsets = (lifts[:, sigma % base :: base] - sigma) // base
        for sign in (-1, 1):
            columns[sigma, sign] = (sign * unit * offsets) % width

    checked = 0
    for i in range(0, len(rows), 173 if quick else 1):
        left, right = rows[i]
        choices = [
            [(bit, child) for bit, child in enumerate(table[s]) if child >= 0]
            for s in left + right
        ]
        # At most 16 unsigned 32-bit entries per sum. Even multiplied by
        # DEN the result is below 2^63. The left powers use Python ints.
        sums = np.zeros((base, width), dtype=np.int64)
        for (a, u), (b, v), (c, y), (d, z) in product(*choices):
            sigma = a + b - c - d
            pos = tuple(sorted((u, v)))
            neg = tuple(sorted((y, z)))
            sign = 1 if pos <= neg else -1
            child = index[min(pos, neg), max(pos, neg)]
            sums[:, sigma % base :: base] += vector[child, columns[sigma, sign]]
        if base == 3:
            valid = all(
                left_ok(v, row)
                for v, row in zip(vector[i].tolist(), sums.T.tolist(), strict=True)
            )
        else:
            valid = np.all(DEN * sums <= RIGHT * vector[i].astype(np.int64))
        if not valid:
            checker.check(f'base {base} operator at row {i}', False)
            return
        checked += width
    expected = len(rows) * width
    if quick:
        expected = len(range(0, len(rows), 173)) * width
    checker.check(f'base {base} operator on {checked} coordinates', checked == expected)


def check_vector(checker: Checker, base: int, quick: bool) -> None:
    """Verify support, symmetry and the componentwise bound for one side."""
    length, depth, count = (14, 5, 1081627) if base == 3 else (11, 12, 7128704)
    table = recognizer(length, base == 3)
    expected = REVERSED if base == 3 else FORWARD
    if not checker.check(f'base {base} transitions', table == expected, str(table)):
        return
    pairs = list(combinations_with_replacement(range(length), 2))
    rows = list(combinations_with_replacement(pairs, 2))
    active = support(table, base, depth, pairs, rows)
    if not checker.check(f'base {base} support {count}', active.sum() == count):
        return
    vector = read_vector(base, active, LEFT if base == 3 else RIGHT)
    checker.check(
        f'base {base} symmetry on equal pairs',
        all(
            np.array_equal(vector[i, 1:], vector[i, :0:-1])
            for i, (a, b) in enumerate(rows)
            if a == b
        ),
    )
    operator(checker, base, table, rows, vector, quick)


def log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose ln x for x >= 1 by rational sums and a geometric remainder."""
    t = (x - 1) / (x + 1)
    lo = sum((2 * t**i / i for i in range(1, 41, 2)), Fraction())
    return lo, lo + 2 * t**41 / (41 * (1 - t**2))


def main() -> int:
    """Verify the certificates and substitute upper endpoints in the exponent."""
    args = evidence_parser('Check the two Mahler moment bounds.').parse_args()
    checker = Checker()
    log_two, _ = log_bounds(Fraction(2))
    alpha = log_bounds(Fraction(3))[1] / log_two
    phi = log_bounds(Fraction(LEFT, DEN))[1] / log_two
    energy = log_bounds(Fraction(RIGHT, DEN))[1] / log_two
    checker.check('left rate', phi < Fraction('1.419487952'))
    checker.check('right rate', energy < Fraction('1.389247545'))
    gamma = (phi + alpha * 5 * energy / 21) / 4
    checker.check('strict count exponent', gamma < Fraction('0.485937777244'))
    checker.check('strict box exponent', gamma / (1 + gamma) < Fraction('0.327024310631'))
    target = Fraction('0.485938')
    blocks = 3500000
    checker.check(
        'count including both buffers',
        blocks % 7 == 0 and gamma + Fraction(2, 3 * blocks + 2) < target,
    )
    checker.check('rounded box', target / (1 + target) < Fraction('0.327025'))
    if args.quick:
        print('Quick mode checks the full supports and every 173rd operator row.')
    check_vector(checker, 3, args.quick)
    check_vector(checker, 2, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
