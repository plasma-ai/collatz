"""Check the product bound for distinct odd departures using integers."""

from __future__ import annotations

from array import array
from bisect import bisect_right
from fractions import Fraction

SMALL = 2**22
LARGE = 2**32
HORIZON = 500


def _small_products() -> None:
    """Round upward at the first odd integer smaller than the starting point."""
    scale = 2**32
    upper = array('Q', [scale])
    longest = 0
    for x in range(3, SMALL, 2):
        v = x
        steps = 0
        power = 1
        while v >= x:
            value = 3 * v + 1
            gap = (value & -value).bit_length() - 1
            v = value >> gap
            steps += gap
            power *= 3
            assert steps <= 4096
        longest = max(longest, steps)
        numerator = (upper[v // 2] * v) << steps
        denominator = power * x
        upper.append(-(-numerator // denominator))
    assert len(upper) == SMALL // 2
    largest = max(upper)
    assert 500 * largest < 627 * scale
    print('largest R_u, first u, longest time', largest, 2 * upper.index(largest) + 1, longest)


def _ten_steps(r: int) -> tuple[int, int]:
    """Return a, b with T^10(1024 q + r) = a q + b."""
    power = 1
    for _ in range(10):
        if r % 2:
            power *= 3
            r = 3 * r + 1
        r //= 2
    return power, r


def _middle_descents() -> None:
    """Check a drop to at most 7x/8 within 1020 steps for SMALL <= x < LARGE."""
    stride = 1 << 20
    table = [_ten_steps(r) for r in range(1024)]
    tested = 0
    longest = 0
    for base in range(SMALL + 1, SMALL + stride, 2):
        v = base
        power = 1
        for k in range(1, 21):
            if v % 2:
                power *= 3
                v = 3 * v + 1
            v //= 2
            if 8 * v <= 7 * base:
                assert 8 * power <= 7 << k
                break
        else:
            # After twenty steps, lifting the start by 2^20 adds power.
            for x in range(base, LARGE, stride):
                y = v
                for h in range(30, 1021, 10):
                    a, b = table[y & 1023]
                    y = a * (y >> 10) + b
                    if 8 * y <= 7 * x:
                        break
                else:
                    raise ArithmeticError(x)
                tested += 1
                longest = max(longest, h)
                v += power
    print('individual tests, latest sampled drop', tested, longest)


def _log_bound(u: Fraction) -> Fraction:
    """Upper bound for ln(1+u) by a geometric tail."""
    t = u / (2 + u)
    return 2 * (t + t**3 / (3 * (1 - t**2)))


def _high_sum() -> Fraction:
    """Average the rounded potential over all binary words of each length."""
    steps = 256
    last = 20 * steps
    grid = [7 * (steps + i % steps) << (i // steps) for i in range(last + 1)]
    numerator = 2 * LARGE
    denominator = 3 * LARGE + 1
    odd = []
    costs = []
    for z in grid:
        update = max(grid[0], numerator * z // denominator - steps)
        odd.append(bisect_right(grid, update) - 1)
        costs.append(max(0, 8 * steps * denominator - numerator * z))

    counts = [1] + [0] * last
    scale = 10**12
    subtotal = 0
    for level in range(HORIZON):
        mass = sum(count * cost for count, cost in zip(counts, costs))
        mean = Fraction(mass, (steps * denominator) << level)
        u = Fraction(2**level, LARGE // 4 + 2**level)
        subtotal += -(-scale * mean * _log_bound(u) // 9)
        following = [0] * (last + 1)
        for i, count in enumerate(counts):
            following[min(last, i + steps)] += count
            following[odd[i]] += count
        counts = following

    assert HORIZON == 500
    print('rounded sum in trillionths', subtotal)
    return (
        Fraction(7 * 2**20 + 1, 3 * LARGE)
        + Fraction(80, 9 * LARGE)
        + Fraction(subtotal, scale)
        + Fraction(8 * 200, 3 * 2**25)
    )


def main() -> None:
    """Certify both the high reciprocal sum and the full product bound."""
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    high = _high_sum()
    print('upper sum above 2^32 in millionths', -(-high * 10**6 // 1))
    assert high < Fraction(165, 1000)
    _small_products()
    _middle_descents()
    assert Fraction(165, 1000) + Fraction(9 * 1020, 3 * SMALL) < Fraction(166, 1000)
    t = Fraction(40 * 500 - 27 * 627, 40 * 500 + 27 * 627)
    assert Fraction(166, 1000) < 2 * t
    print('Verified the bound on the product of the odd factors.')


if __name__ == '__main__':
    main()
