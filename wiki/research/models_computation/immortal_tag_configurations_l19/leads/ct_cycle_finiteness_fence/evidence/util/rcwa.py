"""Class transpositions, residue-class-wise affine pieces and the doubling word.

Every function here works on exact Python integers. A permutation of Z is
represented as a callable ``int -> int``; a class transposition by its two
residue classes ``r1(m1)`` and ``r2(m2)`` with ``0 <= r_i < m_i``; a word in
class transpositions as a list of such quadruples, applied left factor first
(the GAP convention the lead page uses).
"""

from __future__ import annotations

from collections.abc import Callable


def class_transposition(r1: int, m1: int, r2: int, m2: int) -> Callable[[int], int]:
    """Return the involution swapping ``r1 + k m1`` with ``r2 + k m2`` for every k."""
    # refuse an ill-formed class transposition rather than silently fixing it
    if not (0 <= r1 < m1 and 0 <= r2 < m2):
        raise ValueError(("residue outside [0, modulus)", r1, m1, r2, m2))
    if (r1 - r2) % gcd(m1, m2) == 0:
        raise ValueError(("classes intersect", r1, m1, r2, m2))

    def tau(n: int) -> int:
        if n % m1 == r1:
            return r2 + (n - r1) // m1 * m2
        if n % m2 == r2:
            return r1 + (n - r2) // m2 * m1
        return n

    return tau


def gcd(a: int, b: int) -> int:
    """Return the nonnegative greatest common divisor of two integers."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def compose(*maps: Callable[[int], int]) -> Callable[[int], int]:
    """Return the composite applying the leftmost map first."""

    def product(n: int) -> int:
        for f in maps:
            n = f(n)
        return n

    return product


def word(transpositions: list[tuple[int, int, int, int]]) -> Callable[[int], int]:
    """Return the permutation of a word in class transpositions, left factor first."""
    return compose(*(class_transposition(*t) for t in transpositions))


def cycle_length(
    f: Callable[[int], int], n: int, cap: int, bound: int | None = None
) -> int | None:
    """Return the length of the finite cycle through n, or None when it is not found.

    The search stops after ``cap`` steps or when an iterate exceeds ``bound`` in
    absolute value, so None means "no cycle found within the declared window",
    never "the orbit is infinite".
    """
    x, k = f(n), 1
    while x != n and k < cap and (bound is None or abs(x) <= bound):
        x, k = f(x), k + 1
    return k if x == n else None


def pieces(
    g: Callable[[int], int], m: int, samples: int = 4
) -> list[tuple[int, int, int, int]]:
    """Return the affine pieces of g on the classes modulo m as ``(r, m, s_r, n_r)``.

    Each piece must be the canonical order-preserving bijection
    ``r + k m -> s_r + k n_r`` from ``r(m)`` onto ``s_r(n_r)`` with
    ``0 <= s_r < n_r``, the shape every rcwa permutation fixing N_0 setwise has.
    A piece failing that shape raises, so the caller never gets a word that is
    not made of class transpositions.
    """
    table = []
    for r in range(m):
        a = g(r)
        step = g(r + m) - a
        if step <= 0:
            raise ValueError(("piece not order preserving", r, m, step))
        for k in range(-samples, samples + 1):
            if g(r + k * m) != a + k * step:
                raise ValueError(("piece not affine on sampled points", r, m, k))
        if not 0 <= a < step:
            raise ValueError(("piece image not a canonical residue class", r, m, a, step))
        table.append((r, m, a, step))
    return table


def doubling_word(
    table: list[tuple[int, int, int, int]],
) -> list[tuple[int, int, int, int]]:
    """Return the word ``nu * prod_r tau_{(2r+1)(2m), (2 s_r)(2 n_r)}`` for a piece table."""
    return [(0, 2, 1, 2)] + [(2 * r + 1, 2 * m, 2 * s, 2 * n) for (r, m, s, n) in table]


def doubled(
    g: Callable[[int], int], g_inverse: Callable[[int], int]
) -> Callable[[int], int]:
    """Return the formula side of the doubling lemma: 2n -> 2 g(n), 2n+1 -> 2 g^-1(n) + 1."""

    def t(n: int) -> int:
        if n % 2 == 0:
            return 2 * g(n // 2)
        return 2 * g_inverse(n // 2) + 1

    return t


def smooth(n: int, primes: tuple[int, ...]) -> bool:
    """Return whether every prime factor of the positive integer n lies in primes."""
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1
