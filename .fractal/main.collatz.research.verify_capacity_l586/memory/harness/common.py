"""Local exact-arithmetic helpers for the independent verification harness.

This module is self-contained inside the verifier's memory.  It imports no
project or frozen-artifact code.  All arithmetic is integer arithmetic unless
``fractions.Fraction`` is requested explicitly by a caller.
"""

from __future__ import annotations

from collections.abc import Iterable


class CheckFailure(RuntimeError):
    """A falsifiable harness check failed."""


def require(condition: bool, label: str) -> None:
    if not condition:
        raise CheckFailure(label)


def step(n: int, c: int) -> int:
    """The shortcut map T_c, for odd c (the docket uses c = +/-1)."""
    return n // 2 if n % 2 == 0 else (3 * n + c) // 2


def sign(n: int) -> int:
    return (n > 0) - (n < 0)


def v2_nonzero(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    require(n != 0, "v2 called at zero")
    n = abs(n)
    return (n & -n).bit_length() - 1


def rotations(xs: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    require(bool(xs), "rotation of empty tuple")
    return tuple(xs[i:] + xs[:i] for i in range(len(xs)))


def canonical_rotation(xs: tuple[int, ...]) -> tuple[int, ...]:
    return min(rotations(xs))


def least_period(word: tuple[int, ...]) -> int:
    require(bool(word), "least period of empty word")
    for p in range(1, len(word) + 1):
        if len(word) % p == 0 and word == word[:p] * (len(word) // p):
            return p
    raise CheckFailure("finite least-period loop exhausted")


def word_data(word: Iterable[int]) -> tuple[int, int, int]:
    """Return (E,k,rho) for 2^E T_c^E(n) = 3^k n + c*rho."""
    rho = 0
    k = 0
    bits = tuple(word)
    for j, bit in enumerate(bits):
        require(bit in (0, 1), f"nonbinary word letter {bit}")
        if bit:
            rho = 3 * rho + (1 << j)
            k += 1
    return len(bits), k, rho


def itinerary(n: int, c: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    x = n
    for _ in range(length):
        out.append(x & 1)
        x = step(x, c)
    return tuple(out)


def orbit(n: int, c: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    x = n
    for _ in range(length):
        out.append(x)
        x = step(x, c)
    return tuple(out)

