"""Native gap maps, their exact inverses and finite signed survivor classes."""
from __future__ import annotations

from .native import require


def gap(d, e):
    require(e in (1, 2), 'gap driver alphabet')
    if e == 1:
        return None if d % 3 else 2 * d // 3
    return (4 * d + 1) // 3


def trace(d, word):
    states = [d]
    for e in word:
        d = gap(d, e)
        if d is None:
            return states, False
        states.append(d)
    return states, True


def classes(word):
    modulus = 3 ** len(word)
    exponent = 0
    residues = {0}
    for i, e in enumerate(word):
        exponent += e
        if e == 2:
            weight = 3**i * pow(2, -exponent, modulus) % modulus
            residues = {
                (r + c * weight) % modulus for r in residues for c in (-1, 0, 1)
            }
    return residues


def back(d, e):
    require(e in (1, 2), 'inverse gap driver alphabet')
    if e == 1:
        return None if d % 2 else 3 * d // 2
    return None if d % 4 == 2 else (3 * d + 2) // 4


def fibre(m, word, radius):
    out = []
    for initial in range(1, m + 1):
        d = initial
        for e in reversed(word[:radius]):
            d = back(d, e)
            if d is None or not 1 <= d <= m:
                break
        else:
            d = initial
            for e in word[radius:]:
                d = gap(d, e)
                if d is None or not 1 <= d <= m:
                    break
            else:
                out.append(initial)
    return out
