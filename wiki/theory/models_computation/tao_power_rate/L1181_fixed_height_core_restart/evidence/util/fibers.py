"""Exact crossing and reverse-word checks, plus a floating cross-check."""
from __future__ import annotations

import cmath
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations

from .checks import require


def compositions(h, r):
    for cuts in combinations(range(1, h), r - 1):
        points = (0,) + cuts + (h,)
        yield tuple((points[i + 1] - points[i] for i in range(r)))


def offset(word, modulus):
    height, value, power3 = (0, 0, 1)
    for a in word:
        height += a
        value += power3 * pow(2, -height, modulus)
        power3 *= 3
    return value % modulus


def family(M, E=7):
    q2 = 3 ** (6 * M - 2)
    D = (3 ** (8 * M)).bit_length() - 1 - 4 * M - E - 5
    u = (q2 + (1 << D) - 1) // (1 << D)
    while u % 2 == 0 or u % 3 == 0:
        u += 1
    L = 6 * M - 4
    k = D - E - 4
    H = 2 * L + 2 - E
    return dict(M=M, L=L, H=H, k=k, h=H - k, u=u)


def column_float(u, h, max_r):
    """Return c_r(h;u) for r<=max_r in O(h*max_r) arithmetic operations.

    Reverse the word. At i letters and height s the next phase is
    e(-u 2^(s-h)/3^(i+1)), followed by a positive geometric increment.
    """
    current = [0j] * (h + 1)
    current[0] = 1 + 0j
    answer = [0j]
    modulus = 1
    for i in range(max_r):
        modulus *= 3
        residue = u * pow(2, i - h, modulus) % modulus
        following = [0j] * (h + 1)
        running = 0j
        for s in range(i, h):
            centered = residue if 2 * residue <= modulus else residue - modulus
            phase = cmath.exp(-2j * math.pi * (centered / modulus))
            running = (running + phase * current[s]) / 2
            following[s + 1] = running
            residue = 2 * residue % modulus
        answer.append(following[h])
        current = following
    return answer


def exact_checks():
    counts = dict(
        crossing_histograms=0,
        crossing_words=0,
        reverse_word_phases=0,
        gauge_identities=0,
        floating_brute_coefficients=0,
    )
    for H in range(2, 11):
        for L in range(1, H + 1):
            q = 3**L
            words = list(compositions(H, L))
            for u in (1, 5):
                direct_offset = [offset(w, q) for w in words]
                for k in range(1, H):
                    eta = (1 << k) * u
                    left = Counter((eta * x % q for x in direct_offset))
                    right = Counter()
                    for B in range(0, min(k, L - 1) + 1):
                        r, h = (L - B, H - k)
                        if r > h:
                            continue
                        suffix = Counter(
                            (u * offset(w, 3**r) % 3**r for w in compositions(h, r))
                        )
                        for S in combinations(range(1, k + 1), B):
                            prefix = u * sum(
                                (3**j * (1 << k - s) for j, s in enumerate(S))
                            )
                            for x, multiplicity in suffix.items():
                                right[(prefix + 3**B * x) % q] += multiplicity
                        expected = math.comb(k, B) * math.comb(h - 1, r - 1)
                        actual = sum(
                            (
                                sum((sum(w[:j]) <= k for j in range(1, L))) == B
                                for w in words
                            )
                        )
                        require(actual == expected, 'actual == expected')
                    require(left == right, 'left == right')
                    counts['crossing_histograms'] += 1
                    counts['crossing_words'] += len(words)
    for h in range(1, 11):
        for u in (1, 5, 7):
            column = column_float(u, h, h)
            for r in range(1, h + 1):
                q = 3**r
                total = 0j
                for word in compositions(h, r):
                    direct = u * offset(word, q) % q
                    reverse, B = (0, 0)
                    for i, a in enumerate(reversed(word)):
                        reverse += u * pow(2, B - h, q) * 3 ** (r - i - 1)
                        B += a
                    require(direct == reverse % q, 'direct == reverse % q')
                    counts['reverse_word_phases'] += 1
                    total += cmath.exp(-2j * math.pi * direct / q) * 2.0 ** (-h)
                require(
                    abs(total - column[r]) < 1e-13, 'abs(total - column[r]) < 1e-13'
                )
                counts['floating_brute_coefficients'] += 1
    for u in range(1, 102, 2):
        for power in (1, 2):
            argument = Fraction(0)
            for n in range(1, 41):
                q = 3**n
                residue = u * pow(2**power, -1, q) % q
                argument += Fraction(1, 2) - Fraction(residue, q)
                smooth = -Fraction(u, 2 ** (power + 1)) * (1 - Fraction(1, q))
                alternating = Fraction(u, 4) if power == 2 and n % 2 else 0
                require(
                    (argument - smooth - alternating).denominator == 1,
                    '(argument - smooth - alternating).denominator == 1',
                )
                counts['gauge_identities'] += 1
    return counts
