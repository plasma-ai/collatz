"""Finite adjacent-square calibration, not an all-order coprimality theorem."""
from math import gcd
from flint import fmpz_mat
from exact import require


def e(k):
    return k * (k + 1) // 2 + (k // 2) * ((k + 1) // 2)


def away6(x):
    x = abs(x)
    require(x != 0, "nonzero square moment determinant")
    for p in (2, 3):
        while x % p == 0:
            x //= p
    return x


def square(h, s):
    return away6(int(fmpz_mat([
        [2 ** (e(s + i + j) - e(s + i))
         * 3 ** (e(s + i + h - 1) - e(s + i + j))
         for j in range(h)] for i in range(h)]).det()))


def run():
    for h in range(1, 26):
        divisor = 1
        for j in range(1, (h - 1) // 2 + 1):
            divisor *= (3 ** (3 * j) - 2 ** (3 * j)) ** (h - 2 * j)
        a, b = square(h, 1), square(h, 2)
        require(a % divisor == b % divisor == 0, "lower square divisor")
        require(gcd(a // divisor, b // divisor) == 1, "finite adjacent residual coprimality")
    return 25
