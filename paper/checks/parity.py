"""Check the complex enclosure for G_1 with python3 -I -B parity.py.

The integer calculation in parity.cpp requires c++ with C++17 and __int128.
The proof gives the recurrence, truncation errors and infinite tail estimate.
"""

from __future__ import annotations

import subprocess
from fractions import Fraction
from math import comb, factorial, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory


def _arctan(q: int) -> Fraction:
    """Sum sixteen alternating terms for the arctangent of 1/q."""
    return sum(Fraction((-1) ** j, (2 * j + 1) * q ** (2 * j + 1)) for j in range(16))


def _errors() -> None:
    """Bound the angular error, central truncation and the two infinite tails."""
    approx = 16 * _arctan(5) - 4 * _arctan(239)
    error = Fraction(16, 33 * 5**33) + Fraction(4, 33 * 239**33)
    if abs(2**49 * approx - 1768559438007110) + 2**49 * error >= 1:
        raise ArithmeticError('Machin interval misses the angular constant.')
    if Fraction(1571, 1000) ** 25 * 2**48 >= factorial(25):
        raise ArithmeticError('Taylor remainder exceeds one coordinate unit.')
    # The exact squared half-moment factor is (2 + sqrt(3))/4.
    rho = Fraction(966, 1000)
    if 4 * rho**2 <= 2 or (4 * rho**2 - 2) ** 2 <= 3:
        raise ArithmeticError('The half-moment factor exceeds its upper bound.')
    if approx + error >= 4 * 27**2 * (1 - rho) ** 2:
        raise ArithmeticError('The central truncation constant is too small.')
    truncation = 27 * 3**21 * rho**1024 + 81 * 2**41 * Fraction(3, 4) ** 1024
    if truncation >= Fraction(4, 10000):
        raise ArithmeticError('The truncation error exceeds the central allowance.')
    if 81 * 1024 * 1000 * 10**6 >= 2**48:
        raise ArithmeticError('Central arithmetic exceeds its error allowance.')
    if 17 * 1000 * 2**31 >= 2**48:
        raise ArithmeticError('The block error exceeds a single upper rounding unit.')

    # Round each square root up separately for the period estimate.
    total = sum(isqrt(comb(24, h) - 1) + 1 for h in range(25))
    bound = Fraction(9, 10000)
    if total != 14281 or Fraction(total, 2**24) >= bound:
        raise ArithmeticError('The root sum misses the period bound.')
    cutoff = 2**22
    root = Fraction(541, 1000)
    if Fraction(7, 24) + Fraction(1, cutoff) >= root**2:
        raise ArithmeticError('The square root in the tail is too large.')
    factor = Fraction(8000**2, cutoff) / Fraction(158, 100) ** 2
    if factor * (4 * bound * root + Fraction(1, cutoff)) >= Fraction(12, 1000):
        raise ArithmeticError('The two infinite tails exceed their allowance.')


def main() -> None:
    """Compile the finite calculation and verify all five output lines."""
    _errors()
    source = Path(__file__).with_suffix('.cpp')
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'parity'
        command = ['c++', '-O3', '-std=c++17', str(source), '-o', str(binary)]
        subprocess.run(command, check=True)  # noqa: S603 -- compile the bundled source
        result = subprocess.run(  # noqa: S603 -- run the temporary executable
            [str(binary)], check=True, stdout=subprocess.PIPE, text=True
        )
    print(result.stdout, end='')
    if result.stdout.splitlines() != [
        'central (-5411608201549,-79577820905653) / 2^48',
        'block 150 max 163559499 / 2^31',
        'block 2000 max 56324727 / 2^31',
        'block 5000 max 40429087 / 2^31',
        'middle 8390020 / 2^31',
    ]:
        raise ArithmeticError('The five integer enclosures do not match the paper.')
    print('Re G_1 < -0.002, Im G_1 < -0.265')


if __name__ == '__main__':
    main()
