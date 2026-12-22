"""Check the two leaders by a fixed-point recurrence around the units."""

from __future__ import annotations

from fractions import Fraction

from tools import Checker

BITS = 80
SCALE = 1 << BITS
CAP = Fraction(1463, 1000)
EXCESS = 34
DEPTH = 64
SPLIT = 10


def error(h: int) -> int:
    """Bound the error of a row in units of the last binary place."""
    return 3 * (2**h - 1)


def tables(chk: Checker) -> list[list[int]]:
    """Propagate lower values by halving modulo each power of three."""
    rows = [[SCALE]]
    for h in range(1, SPLIT + 2):
        previous = rows[-1]
        modulus = 3**h
        row = [0] * modulus
        v = 1
        value = 0
        for _ in range(BITS + h + 2 + 2 * len(previous)):
            value //= 2
            if v % 3 == 1:
                value += previous[v // 3]
            v = (v + (v % 2) * modulus) // 2
            row[v] = value
        chk.check(
            f'Binary table at depth {h} covers all units',
            all((value > 0) == (i % 3 != 0) for i, value in enumerate(row)),
        )
        rows.append(row)
    return rows


def check_small(chk: Checker, rows: list[list[int]]) -> None:
    """Separate the first two classes in each short row."""
    for n in range(1, SPLIT + 1):
        row = rows[n]
        r = (0, 1, 1, 2)[n - 1] if n <= 4 else n - 3
        second = (3**r * pow(2, -r - 1, len(row)) - 1) % len(row)
        other = max(value for i, value in enumerate(row[:-1]) if i != second)
        chk.check(
            f'Binary ordering and ratio at depth {n}',
            second != len(row) - 1
            and other + error(n) < row[second]
            and 1000 * (row[second] + error(n)) < 754 * row[-1],
        )


def arrivals(
    chk: Checker, rows: list[list[int]]
) -> tuple[list[Fraction], list[list[int]], list[int]]:
    """Collect first arrivals and count shifted arguments for the omitted gaps."""
    weights = [0] * (DEPTH + 1)
    residual = [[0] * (DEPTH + 1) for _ in range(SPLIT + 1)]
    counts = [0] * len(rows[SPLIT + 1])
    stack = [(1, 0, 0)]
    nodes = 0
    while stack:
        y, k, excess = stack.pop()
        nodes += 1
        weight = 1 << (EXCESS - excess)
        weights[k] += weight
        if y > 3:
            v = (1 << (excess - 1)) - y
            for h in range(1, SPLIT + 1):
                row = rows[h]
                residual[h][k] += weight * row[v % len(row)]
        if k == DEPTH or y % 3 == 0:
            continue
        counts[(-(y << (EXCESS - excess + 1))) % len(counts)] += 1
        first = 3 if y == 1 else y % 3
        for gap in range(first, EXCESS - excess + 2, 2):
            child = ((y << gap) + 1) // 3
            stack.append((child, k + 1, excess + gap - 1))

    mass = [Fraction(sum(weights[: k + 1]), 1 << EXCESS) for k in range(DEPTH + 1)]
    chk.check('Binary tree size', nodes == 487_438)
    chk.check('Binary tree mass', mass[-1] == Fraction(1_570_026_883, 1_073_741_824))
    return mass, residual, counts


def omitted(rows: list[list[int]], counts: list[int]) -> Fraction:
    """Evaluate the entire first omitted gap by translating the table argument."""
    fringe = []
    for j in range(SPLIT + 1):
        row = rows[j + 1]
        total = sum(
            count * (row[i % len(row)] + error(j + 1)) for i, count in enumerate(counts)
        )
        fringe.append(Fraction(total, SCALE << (EXCESS + 1)))
    start = DEPTH + 1
    short = Fraction(5 * start * (start + 1), 2) * Fraction(2, 3) ** start
    tail = short * Fraction(10, 3) + Fraction(1, 2**DEPTH)
    return sum(fringe[:SPLIT], tail) + (DEPTH - SPLIT) * CAP * fringe[SPLIT]


def verify(chk: Checker) -> None:
    """Check a second enclosure of every comparison, including the infinite tail."""
    rows = tables(chk)
    check_small(chk, rows)
    mass, residual, counts = arrivals(chk, rows)
    loss = omitted(rows, counts)
    chk.check('Binary omission', loss < Fraction(41, 10**6))
    chk.check(
        'Binary enclosure of the maximum in the limit',
        Fraction(1_462_192, 10**6) < mass[-1]
        and mass[-1] + loss < Fraction(1_462_254, 10**6) < CAP,
    )

    def bounds(h: int, r: int) -> tuple[Fraction, Fraction]:
        main = Fraction(3 * rows[h][-1], 4 * SCALE)
        lower = main + Fraction(sum(residual[h][: r + 1]), SCALE << EXCESS)
        upper = lower + (1 + CAP) * Fraction(error(h), SCALE) + CAP * loss
        return lower, upper

    def long_bound(r: int) -> Fraction:
        main = Fraction(3 * rows[SPLIT][-1], 4 * SCALE)
        return Fraction(3, 4) * (mass[-1] + loss) + CAP * (bounds(SPLIT, r)[1] - main)

    # At the last iteration all prefix bounds have stabilized, even for h > SPLIT.
    for n in range(SPLIT + 1, DEPTH + SPLIT + 2):
        lower, upper = bounds(3, n - 3)
        rival = max(bounds(h, n - h)[1] for h in range(1, SPLIT + 1) if h != 3)
        if n > SPLIT + 1:
            rival = max(rival, long_bound(n - SPLIT - 1))
        chk.check(
            f'Binary comparison at depth {n}',
            rival < lower and 1000 * upper < 754 * mass[min(n, DEPTH)],
        )

    lower, upper = bounds(3, DEPTH)
    chk.check(
        'Binary enclosure of the runner-up in the limit',
        Fraction(1_100_648, 10**6) < lower <= upper < Fraction(1_100_739, 10**6),
    )
    chk.check(
        'Binary enclosure of the limiting ratio',
        Fraction(752_706, 10**6) < lower / (mass[-1] + loss)
        and upper / mass[-1] < Fraction(752_801, 10**6),
    )
