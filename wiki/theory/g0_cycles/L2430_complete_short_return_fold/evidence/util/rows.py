"""Exact literal short returns, ordinary guards and affine rows."""

from __future__ import annotations

from util.checks import require


def v2(n: int) -> int:
    """Return the valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def hole(x: int, b: int) -> bool:
    """Test the full ordinary old-hole guard."""
    return b <= x < 2 * b and x % 4 == 3 and (3 * x + 1 >= 4 * b)


def first_return(
    h: int, H: int, cap: int = 3000
) -> tuple[tuple[int, ...], list[int]] | None:
    """Find a literal first return below the specified height cap."""
    b = 1 << H
    x = h
    word, path = ([], [h])
    for _ in range(cap):
        n = 3 * x + 1
        e = v2(n)
        x = n >> e
        word.append(e)
        path.append(x)
        if x >= 4 * b or x == 1:
            return None
        if hole(x, b):
            return (tuple(word), path)
    return None


def row_of_word(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose the complete physical exponent word."""
    K, E, C = (0, 0, 0)
    for e in word:
        C = 3 * C + (1 << E)
        K += 1
        E += e
    return (K, E, C)


def U_row(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Conjugate the physical row to U=(h+5)/4."""
    K, E, C = row_of_word(word)
    num = C + 5 * ((1 << E) - 3**K)
    require(num % 4 == 0, 'num % 4 == 0')
    return (3**K, num // 4, 1 << E)


names = {
    (1, 2): 'P',
    (1, 1, 3): 'Q',
    (1, 2, 2): 'Dp',
    (1, 3, 1): 'R',
    (1, 3, 1, 1): 'V',
}
