"""Finite unit-transfer test; no all-type minimality is claimed."""

from fractions import Fraction as F
from math import gcd

from sympy import factorint

from .checks import require
from .roots import pts


def run():
    tests = hits = 0
    best_floor = F(0)
    largest_complexity = 0
    for n in range(20, 41):
        first_sum = (3**n).bit_length()
        for e in range(first_sum, min(first_sum + 4, 2 * n)):
            D = 2**e - 3**n
            factors = factorint(D)
            bad = 1
            for p, multiplicity in factors.items():
                if p % 8 not in (1, 3):
                    bad *= int(p) ** int(multiplicity)
            base = tuple((i + 1) * e // n - i * e // n for i in range(n))
            terms = [3 ** (n - 1 - j) * 2 ** sum(base[:j]) for j in range(n)]
            sums = [0]
            for term in terms:
                sums.append(sums[-1] + term)
            N = sums[-1]
            best = None
            for i in range(n):
                for j in range(n):
                    if i == j or base[j] == 1:
                        continue
                    tests += 1
                    numerator = (
                        N + sums[j + 1] - sums[i + 1]
                        if i < j
                        else N - (sums[i + 1] - sums[j + 1]) // 2
                    )
                    if numerator % bad or D // gcd(numerator, D) == 1:
                        continue
                    word = list(base)
                    word[i] += 1
                    word[j] -= 1
                    _, xs, actual, conductor = pts(word)
                    require(
                        actual == numerator and conductor == D,
                        'unit-transfer exact numerator',
                    )
                    hits += 1
                    low = min(xs)
                    if best is None or low > best[0]:
                        best = (low, sum(a >= 2 for a in word))
            if best is not None:
                best_floor = max(best_floor, best[0])
                largest_complexity = max(largest_complexity, best[1])
    require((tests, hits) == (49426, 1016), 'unit-transfer finite domain and hits')
    require(
        best_floor > 57 and largest_complexity == 25,
        'best-per-type candidate thresholds only',
    )
