"""Check the ternary digit estimate and stopping exponents with python3 check_rates.py."""

from __future__ import annotations

from fractions import Fraction

# lower probabilities in units of 10**(-14) and initial mass in the recurrence
_P, _Q, _DEN = 63_092_975_357_145, 36_907_024_642_854, 10**14
_MASS = 10**24
_L = 3**8


def _log_bounds(value: Fraction) -> tuple[Fraction, Fraction]:
    """Bound the natural logarithm for 1 < value <= 3."""
    t = (value - 1) / (value + 1)
    lower = sum(2 * t**i / i for i in range(1, 49, 2))
    upper = lower + 2 * t**49 / (49 * (1 - t**2))
    return lower, upper


def _correlation(a: list[int]) -> list[int]:
    """Multiply the two coefficient lists and fold at their common length."""
    # every product coefficient is at most the square of the total mass
    width = 25
    assert _MASS**2 < 1 << (8 * width)
    n = len(a)
    coefficients = [v.to_bytes(width, 'little') for v in a]
    left = int.from_bytes(b''.join(coefficients), 'little')
    right = int.from_bytes(b''.join(reversed(coefficients)), 'little')
    product = (left * right).to_bytes((2 * n - 1) * width, 'little')
    b = [0] * n
    for i in range(2 * n - 1):
        # the pair with indices j and k occurs at i = n - 1 + j - k
        block = product[i * width : (i + 1) * width]
        b[(i - n + 1) % n] += int.from_bytes(block, 'little')
    assert sum(b) == sum(a) ** 2
    return b


def _rounded_sum(a: list[int]) -> int:
    """Compute the sum of the least integer upper bounds for one residue."""
    b = _correlation(a)
    denominator = sum(a) ** 28
    total = 0
    for h in range(_L):
        u, v, w = b[h::_L]
        square = u * u + v * v + w * w - u * v - v * w - w * u
        target = _MASS**5 * square**7
        lower, upper = -1, _MASS
        while upper - lower > 1:
            mid = (lower + upper) // 2
            if mid**5 * denominator < target:
                lower = mid
            else:
                upper = mid
        assert lower**5 * denominator < target <= upper**5 * denominator
        total += upper
    return total


def _main() -> None:
    """Verify the rounding, finite inequalities and endpoint comparisons."""
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    log2, log3 = _log_bounds(Fraction(2)), _log_bounds(Fraction(3))
    assert Fraction(_P, _DEN) < log2[0] / log3[1]
    assert log2[1] / log3[0] < 1 - Fraction(_Q, _DEN)
    assert log2[1] < Fraction(52, 75)

    masses = [_MASS]
    for depth in range(1, 12):
        modulus = 3**depth
        inverse = pow(2, -1, modulus)
        new = [0] * modulus
        for x, mass in enumerate(masses):
            z, weight = 1 + 3 * x, _P * mass // _DEN
            for _ in range(64):
                z = z * inverse % modulus
                new[z] += weight
                weight = _Q * weight // _DEN
        masses = new

    deficit = _MASS - sum(masses)
    print('deficit', deficit)
    assert deficit == 174_347_953_838
    for y in (1, 2, 4, 5, 7, 8):
        a = masses[y::9]
        total = _rounded_sum(a)
        print('residue', y, 'mass', sum(a), 'sum', total)
        assert total == (1_534_396_745_362_618 if y in (4, 8) else 562_406_127_741_969)
        assert 1_000 * sum(a) > 11 * _MASS
        assert _L**9 * Fraction(total, _MASS) ** 5 < Fraction(20_225, 100_000) ** 14
        assert 2 * deficit * 10**11 < 4 * sum(a)
        assert 4 * _L * deficit * 10**6 < sum(a)

    r = Fraction(174, 143)
    assert 2 / r - 2 / Fraction(28, 23) == Fraction(1, 1_218)
    assert _L < Fraction(10_073, 10_000) ** 1_218
    assert 2_023 * 10_073 < 2_039 * 10_000
    assert Fraction(2_039, 10_000) ** 25 < (r - 1) ** 26
    assert 5**87 > 2**202 and 3**13 > 5**7 and 3**53 > 2**84
    d, rate = Fraction(28, 87), Fraction(87, 59)
    assert 2 / r - 1 == 2 * d and rate * (1 - d) == 1
    for fraction, first, second in (
        (rate - 1, Fraction(49, 50), Fraction(49, 50) + (rate - 1) / 2),
        (d, 1 - 4 * d / 3, 1 - 2 * d / 3),
    ):
        margins = (3 * first / 7 - fraction / 2, 3 * second / 7 - fraction)
        print('margins', *margins)
        assert min(margins) > 0

    # entropy decreases to the right of one half
    for p in (Fraction(_P, _DEN), 1 - Fraction(_Q, _DEN)):
        for i in (0, 1):
            entropy = p * _log_bounds(1 / p)[i] + (1 - p) * _log_bounds(1 / (1 - p))[i]
            exponent = 1 - rate * (1 - entropy / log2[1 - i])
            assert 926_205_607_887 < 10**12 * exponent < 926_205_607_889
    print('All comparisons hold.')


if __name__ == '__main__':
    _main()
