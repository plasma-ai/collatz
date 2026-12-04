"""Exact affine prefixes, complete numerators, and scalar cap thresholds."""

from fractions import Fraction as F


def affine(w):
    a, b = (F(1), F(0))
    phases = [(a, b)]
    for bit in w:
        a, b = (3 * a / 2, (3 * b + 1) / 2) if bit == "1" else (a / 2, b / 2)
        phases.append((a, b))
    return (a, b, phases)


def numerator(w):
    a, b, _ = affine(w)
    return int(b * 2 ** len(w))


def cap_threshold(w, v):
    n = len(w) // 4
    _, _, src = affine(w)
    _, _, dst = affine(v)
    A, B = src[4 * (n - 1) + 2]
    ratio = F(numerator(v), numerator(w))
    lower = F(0)
    for a, b in dst:
        slope = A - a * ratio
        if slope <= 0:
            return None
        lower = max(lower, (b - B) / slope)
    return (ratio, lower, A, B)
