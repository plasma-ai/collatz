"""Check the two leading rescaled Syracuse masses by truncating the gaps.

The first-visit expansion and the reduction to the remaining trit lengths h
are mathematical inputs. All tables and all error bounds are computed here.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker

EXCESS = 33
LEVELS = 60
GAP_LIMIT = 48
TRANSFER = 9
SIBLINGS = 16
CAP = Fraction(1463, 1000)
EPSILON = Fraction(1, 2**30)
RATIO = Fraction(754, 1000)


def _scale(h: int) -> int:
    """Return the common denominator of the truncated readings at depth h."""
    return 2 ** ((GAP_LIMIT - 1) * h)


def _readings() -> list[list[int]]:
    """Pull back the previous row over all gaps from 1 through 48."""
    rows = [[1]]
    for h in range(1, TRANSFER + 1):
        modulus = 3**h
        previous = rows[-1]
        row = [0] * modulus
        for residue in range(2, modulus, 3):
            # For odd gaps 1, 3, ..., 47 the child changes by z -> 4z + 1.
            child = ((2 * residue - 1) // 3) % len(previous)
            total = 0
            for _ in range(GAP_LIMIT // 2):
                total = 4 * total + previous[child]
                child = (4 * child + 1) % len(previous)

            # Halving the residue gives the same children at gaps 2, 4, ..., 48.
            half = (residue + (residue % 2) * modulus) // 2
            row[residue] = 2 * total
            row[half] = total
        rows.append(row)
    return rows


def _check_rows(chk: Checker, rows: list[list[int]]) -> None:
    """Compare both proposed leaders with every residue through depth nine."""
    lost = Fraction(TRANSFER * 2**TRANSFER, 2**GAP_LIMIT)
    chk.check('48-gap error through depth 9 is below 2^-30', lost < EPSILON)
    chk.check(
        'all 48-gap rows have the exact total and unit support',
        all(
            len(row) == 3**n
            and sum(row) == (2**GAP_LIMIT - 1) ** n
            and all((value > 0) == (v % 3 != 0) for v, value in enumerate(row))
            for n, row in enumerate(rows[1:], 1)
        ),
    )
    initial = (0, 1, 1, 2, 2)
    for n, row in enumerate(rows[1:], 1):
        r = initial[n - 1] if n <= len(initial) else n - 3
        second = (3**r * pow(2, -r - 1, len(row)) - 1) % len(row)
        others = max(value for v, value in enumerate(row[:-1]) if v != second)
        error = EPSILON * _scale(n)
        chk.check(
            f'depth {n}, all {len(row)} residues, leaders -1 and x_{r}, ratio',
            row[-1] > row[second] + error
            and row[second] > others + error
            and row[second] + error < RATIO * row[-1],
            f'second residue {second}',
        )


def _arrivals(
    chk: Checker, rows: list[list[int]]
) -> tuple[list[Fraction], list[list[Fraction]], list[int]]:
    """Sum retained weights, displaced readings and first omitted weights."""
    layer = [(1, 0)]
    nodes = 0
    deepest = 0
    weight = 0
    displaced = [0] * (TRANSFER + 1)
    mass: list[Fraction] = []
    residual: list[list[Fraction]] = [[] for _ in rows]
    frontier = [0] * 3**TRANSFER

    for depth in range(LEVELS + 1):
        if layer:
            deepest = depth
        nodes += len(layer)
        children: list[tuple[int, int]] = []
        for vertex, excess in layer:
            units = 1 << (EXCESS - excess)
            weight += units
            if vertex > 3:
                address = (1 << (excess - 1)) - vertex
                for h in range(1, TRANSFER + 1):
                    row = rows[h]
                    displaced[h] += units * row[address % len(row)]

            trit = vertex % 3
            if trit == 0:
                continue
            # The first compatible gap is 1 or 2. Skip the loop at the root.
            gap = 3 if vertex == 1 else trit
            child = ((vertex << gap) + 1) // 3
            cost = excess + gap - 1
            while cost <= EXCESS:
                children.append((child, cost))
                child = 4 * child - 1
                cost += 2

            # The first crossing costs 34 or 35. Store the negative address.
            frontier[(-child) % len(frontier)] += 1 << (EXCESS + 2 - cost)

        layer = children
        mass.append(Fraction(weight, 2**EXCESS))
        for h in range(1, TRANSFER + 1):
            residual[h].append(Fraction(displaced[h], 2**EXCESS * _scale(h)))

    chk.check(
        'tree exhausted by 60, deepest retained level 36',
        not layer and deepest == 36,
    )
    chk.check('324900 vertices at excess at most 33', nodes == 324_900, str(nodes))
    chk.check(
        'retained mass S(60) = 12560133795 / 2^33',
        mass[-1] == Fraction(12_560_133_795, 2**33),
        str(mass[-1]),
    )
    return mass, residual, frontier


def _continuations(rows: list[list[int]], frontier: list[int]) -> list[Fraction]:
    """Enclose F_0 through F_9 with 16 terms of each omitted sibling list."""
    denominator = 2 ** (EXCESS + 2)
    crossing_mass = Fraction(4 * sum(frontier), 3 * denominator)
    upper: list[Fraction] = []
    for j, row in enumerate(rows):
        bins = [0] * len(row)
        for address, units in enumerate(frontier):
            bins[address % len(row)] += units

        numerator = 0
        for start, units in enumerate(bins):
            if not units:
                continue
            # Sibling w -> 4w - 1 becomes -w -> 4(-w) + 1 on the table.
            address = start
            subtotal = 0
            for _ in range(SIBLINGS):
                subtotal = 4 * subtotal + row[address]
                address = (4 * address + 1) % len(row)
            numerator += units * subtotal

        partial = Fraction(numerator, denominator * _scale(j) * 4 ** (SIBLINGS - 1))
        # For the unsummed fraction 4^-16 use the unrestricted bound D_j <= 2^j.
        error = crossing_mass * (EPSILON + Fraction(2**j, 4**SIBLINGS))
        upper.append(partial + error)
    return upper


def _omission(chk: Checker, upper: list[Fraction]) -> Fraction:
    """Bound deep arrivals and all shorter paths after their first crossing."""
    first = LEVELS + 1
    chk.check(
        'depth 61 onward, duration split at 6k and both geometric ratios',
        Fraction(2 * (first + 2), 3 * first) < Fraction(7, 10)
        and 10 * Fraction(3, 5) ** 6 < Fraction(1, 2),
    )
    initial = Fraction(5 * first * (first + 1), 2) * Fraction(2, 3) ** first
    tail = initial * Fraction(10, 3) + Fraction(1, 2**LEVELS)
    # Only j = 9 through 59 need the cap on a shorter continuation.
    short = sum(upper[:TRANSFER], Fraction(0))
    delta = tail + short + (LEVELS - TRANSFER) * CAP * upper[TRANSFER]
    chk.check('total omission below 0.000062', delta < Fraction(62, 1_000_000))
    return delta


def verify(chk: Checker) -> None:
    """Check the finite certificate, including both limits and the ratio."""
    rows = _readings()
    _check_rows(chk, rows)
    mass, residual, frontier = _arrivals(chk, rows)
    upper = _continuations(rows, frontier)
    delta = _omission(chk, upper)
    total = mass[-1]
    chk.check('inductive upper bound below 1.463', total + delta < CAP)
    chk.check(
        'mode and runner-up exclusions outside the comparison family',
        CAP - Fraction(9, 16) < 1
        and max(CAP / 2, (CAP - 1) * CAP) < Fraction(64, 63)
        and (CAP - Fraction(21, 16)) * CAP < Fraction(16, 63),
    )
    chk.check(
        'first limit strictly between 1.462192 and 1.462254',
        Fraction(1_462_192, 1_000_000) < total
        and total + delta < Fraction(1_462_254, 1_000_000),
    )

    def interval(h: int, r: int) -> tuple[Fraction, Fraction]:
        """Enclose the reading at x_r in row h + r."""
        error = total * EPSILON + CAP * delta
        if h <= TRANSFER:
            mode = Fraction(rows[h][-1], _scale(h))
            lower = Fraction(3, 4) * mode + residual[h][r]
            return lower, lower + EPSILON + error
        leading = Fraction(3, 4) * (mass[h] + delta)
        return Fraction(0), leading + CAP * (residual[TRANSFER][r] + error)

    for n in range(10, 18):
        lower, higher = interval(3, n - 3)
        rival = max(interval(h, n - h)[1] for h in range(1, n) if h != 3)
        chk.check(
            f'depth {n}, x_{n - 3} beats every rival and meets the ratio bound',
            lower > rival and higher < RATIO * mass[n],
        )

    # Both retained sums are constant beyond 60, so their last entries
    # bound all future r and, in the long case, all future h as well.
    short = max(interval(h, LEVELS)[1] for h in range(1, TRANSFER + 1) if h != 3)
    long = interval(LEVELS, LEVELS)[1]
    start = interval(3, 15)[0]
    chk.check('h <= 9 except 3, below 1.100452', short < Fraction(1_100_452, 10**6))
    chk.check('h > 9, below 1.100178', long < Fraction(1_100_178, 10**6))
    chk.check(
        'B(3, 15) above 1.100576 and bigger than both rival bounds',
        start > Fraction(1_100_576, 10**6) and start > max(short, long),
    )
    lower, higher = interval(3, LEVELS)
    chk.check('depth 18 onward, ratio below 0.754', higher < RATIO * mass[18])
    chk.check(
        'second limit strictly between 1.100648 and 1.100739',
        Fraction(1_100_648, 10**6) < lower and higher < Fraction(1_100_739, 10**6),
    )
    chk.check(
        'limiting ratio strictly between 0.752706 and 0.752801',
        Fraction(752_706, 10**6) < lower / (total + delta)
        and higher / total < Fraction(752_801, 10**6),
    )
