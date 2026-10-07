"""A toy complete reversible two-counter machine compiled to an rcwa permutation.

The encoding is the lead page's base-point offset compiler: an integer
``n = q + s N`` carries the state ``q`` in ``[0, s)`` with ``s = 4`` and the
counters in the carrier ``M = 5 N + 1``, which is never zero, as
``x = floor(v_2(M) / 4)`` and ``y = floor(v_3(M) / 4)``. Since
``16 = 81 = 1 (mod 5)`` the carrier stays congruent to 1 modulo 5. The
instructions are ``x + 1: N -> 16 N + 3``, ``x - 1: N -> (N - 3) / 16`` on
``N = 3 (mod 16)``, ``y + 1: N -> 81 N + 16`` and ``y - 1: N -> (N - 16) / 81``
on ``N = 16 (mod 81)``; the zero tests are the same residue conditions.

The machine has four states. ``POUR_A`` and ``POUR_B`` pour the counters back
and forth: ``(A, x, y)`` lies on a cycle of length ``2 (x + y) + 2``, so every
orbit of this block is finite and the lengths are unbounded. ``UP`` and
``DOWN`` form a two-way infinite stream (``DOWN`` empties x, then ``UP`` fills
it forever), so every orbit of that block is infinite. Both blocks are
bijections of their configuration spaces, so ``g`` is a permutation of Z.
"""

from __future__ import annotations

STRIDE = 4
POUR_A, POUR_B, UP, DOWN = 0, 1, 2, 3
MODULUS = STRIDE * 16 * 81


def valuation(p: int, m: int) -> int:
    """Return the exponent of the prime p in the nonzero integer m."""
    k = 0
    while m % p == 0:
        m //= p
        k += 1
    return k


def decode(n: int) -> tuple[int, int, int]:
    """Return the configuration ``(state, x, y)`` the integer n encodes."""
    q, big_n = n % STRIDE, n // STRIDE
    carrier = 5 * big_n + 1
    return q, valuation(2, carrier) // 4, valuation(3, carrier) // 4


def step(n: int) -> int:
    """Apply one machine step to the encoded configuration n."""
    q, big_n = n % STRIDE, n // STRIDE
    if q == POUR_A:
        if big_n % 16 == 3:
            return POUR_A + STRIDE * ((81 * big_n + 13) // 16)
        return POUR_B + STRIDE * big_n
    if q == POUR_B:
        if big_n % 81 == 16:
            return POUR_B + STRIDE * ((16 * big_n - 13) // 81)
        return POUR_A + STRIDE * big_n
    if q == UP:
        return UP + STRIDE * (16 * big_n + 3)
    if big_n % 16 == 3:
        return DOWN + STRIDE * ((big_n - 3) // 16)
    return UP + STRIDE * big_n


def step_inverse(n: int) -> int:
    """Apply the inverse machine step, written from the rule table."""
    q, big_n = n % STRIDE, n // STRIDE
    if q == POUR_A:
        if big_n % 81 == 16:
            return POUR_A + STRIDE * ((16 * big_n - 13) // 81)
        return POUR_B + STRIDE * big_n
    if q == POUR_B:
        if big_n % 16 == 3:
            return POUR_B + STRIDE * ((81 * big_n + 13) // 16)
        return POUR_A + STRIDE * big_n
    if q == UP:
        if big_n % 16 == 3:
            return UP + STRIDE * ((big_n - 3) // 16)
        return DOWN + STRIDE * big_n
    return DOWN + STRIDE * (16 * big_n + 3)
