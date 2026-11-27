"""Exact rational literal-cycle controls with odd denominators."""

from __future__ import annotations

from fractions import Fraction as Fr

WORDS = {
    'P': (1, 2),
    'Q': (1, 1, 3),
    'Dp': (1, 2, 2),
    'R': (1, 3, 1),
    'V': (1, 3, 1, 1),
}
DELTA = {'Q': -1, 'Dp': 0, 'R': 6}
UPC = {'P': 0, 'A': 10, 'B': -10}
DOWNC = {'Q': 11, 'Dp': 12, 'R': 14}


def mod2k(x: Fr, k: int) -> int:
    """Reduce a rational with odd denominator modulo a power of two."""
    M = 1 << k
    return x.numerator * pow(x.denominator, -1, M) % M


def v2q(x: Fr) -> int:
    """Return the valuation of a rational with odd denominator."""
    n = x.numerator
    return (n & -n).bit_length() - 1


def cycle_states(labels: list[str]) -> tuple[list[int], list[Fr]]:
    """Reconstruct the unique rational closure of the physical word."""
    word = [e for t in labels for e in WORDS[t]]
    K, E, C = (0, 0, 0)
    for e in word:
        C = 3 * C + (1 << E)
        K += 1
        E += e
    x0 = Fr(C, (1 << E) - 3**K)
    xs = [x0]
    for e in word[:-1]:
        xs.append((3 * xs[-1] + 1) / (1 << e))
    return (word, xs)


def is_hole(x: Fr, b: int) -> bool:
    """Test the rational residue and all real hole guards."""
    return b <= x < 2 * b and mod2k(x, 2) == 3 and (3 * x + 1 >= 4 * b)


def check_literal(labels: list[str]) -> tuple[int, list[Fr], list[Fr]] | None:
    """Check every exact valuation and literal first-return guard."""
    word, xs = cycle_states(labels)
    if min(xs) <= 0:
        return None
    for x, e in zip(xs, word):
        if v2q(3 * x + 1) != e:
            return None
    holes = []
    i = 0
    for t in labels:
        holes.append(xs[i])
        i += len(WORDS[t])
    hi = max(holes)
    H = hi.numerator.bit_length() - hi.denominator.bit_length()
    if hi < 2**H:
        H -= 1
    b = 1 << H
    if not all(is_hole(h, b) for h in holes):
        return None
    i = 0
    for t in labels:
        for j in range(1, len(WORDS[t])):
            x = xs[i + j]
            if x >= 4 * b or is_hole(x, b):
                return None
        i += len(WORDS[t])
    return (H, holes, xs)
