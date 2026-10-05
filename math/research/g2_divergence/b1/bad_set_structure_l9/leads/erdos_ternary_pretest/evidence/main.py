#!/usr/bin/env python3
"""Exact finite calibration for the Erdős ternary pre-test.

WHAT THIS CHECKS.  For every exponent 1 <= n <= 10^4, construct the
base-3 digits of 2^n in two independent exact ways: repeated doubling
with ternary carries, and repeated integer divmod by 3.  Assert that the
two digit strings and their digit counts agree, and that the exponents
whose expansions contain no digit 2 are exactly {2, 8}.

SCOPE.  This is a finite calibration only.  The conjecture that every
2^n with n > 8 has a ternary digit 2 remains open.  This script checks
the calibration data through n = 10^4, not the conjecture.

Deterministic, standard library only, single process, seconds.
Exit 0 = green.
"""

from hashlib import sha256


LIMIT = 10_000


def double_ternary(digits: list[int]) -> None:
    """Replace a little-endian base-3 digit vector by twice its value."""
    carry = 0
    for index, digit in enumerate(digits):
        total = 2 * digit + carry
        digits[index] = total % 3
        carry = total // 3
    if carry:
        digits.append(carry)


def ternary_by_divmod(value: int) -> list[int]:
    """Return the little-endian base-3 digits of a positive integer."""
    assert value > 0
    digits: list[int] = []
    while value:
        value, digit = divmod(value, 3)
        digits.append(digit)
    return digits


def main() -> None:
    value = 1
    carried_digits = [1]
    digit_two_free: list[int] = []
    table_hash = sha256()

    for exponent in range(1, LIMIT + 1):
        value *= 2
        double_ternary(carried_digits)
        reconstructed = ternary_by_divmod(value)
        assert carried_digits == reconstructed

        counts = tuple(reconstructed.count(digit) for digit in range(3))
        assert sum(counts) == len(reconstructed)
        table_hash.update(f"{exponent}:{counts[0]},{counts[1]},{counts[2]}\n".encode())
        if counts[2] == 0:
            digit_two_free.append(exponent)

    assert digit_two_free == [2, 8]
    print(f"PASS: {LIMIT} exact base-3 reconstructions agree")
    print(f"digit-2-free exponents: {digit_two_free}")
    print(f"digit-count table sha256: {table_hash.hexdigest()}")
    print(
        "SCOPE: n <= 10^4 only; the conjecture for all n > 8 is open; "
        "this checks the calibration data, not the conjecture"
    )


if __name__ == "__main__":
    main()
