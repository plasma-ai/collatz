"""Unbounded one-slot selected distortion with full integral cap modules.

The universal lower bound is proved symbolically in the owning mathematical proof.  These finite
tests check the parameterization, complete literal prefixes, and witnesses.
No value or constant head is fixed in the lower bound.
"""
from .common import need, ASSETS, OUTPUT
from fractions import Fraction as Q
import math
from .cap_lifts import cap_basis
from .literal_words import realize
from .lattice import Source, RHO, I_value, integer_source, wnorm

def main():
    for t in [2, 3, 5, 8]:
        s = 2 * t
        H = 2 ** s
        b = 2 ** t - 1
        a = H - 1
        B = H * b
        D = H * (b + 1)
        word = [0] * s + [1, 1] + [0] * t + [1, 0, 1]
        x = realize(word)
        c, C, actual = integer_source(x, 6)
        need(actual[:len(word)] == word and c[:4] == [a, 0, B, D], 'actual[:len(word)] == word and c[:4] == [a, 0, B, D]')
        src = Source(c, C)
        old = [[-a, 0, -B, -D], [1, 0, 0, 0], [0, 0, 0, 0]]
        need(not any(src.series(old, 4)) and I_value(old, C, 4) != 0, 'not any(src.series(old, 4)) and I_value(old, C, 4) != 0')
        fresh = [[0, a * a, 0], [0, -2 * a, 0], [0, 1, 0]]
        need(not any(src.series(fresh, 4)) and I_value(fresh, C, 3) != 0, 'not any(src.series(fresh, 4)) and I_value(fresh, C, 3) != 0')
        bs = cap_basis(src, (2, 1, 1), 4)
        for A in bs:
            S0 = A[1][0] + 2 * a * A[2][0]
            S1 = A[1][1] + 2 * a * A[2][1]
            need(D * S0 + B * S1 == 0, 'D * S0 + B * S1 == 0')
            need(S0 % b == 0 and S1 == -(b + 1) * (S0 // b), 'S0 % b == 0 and S1 == -(b + 1) * (S0 // b)')
            need(A[0][2] == -B * S0, 'A[0][2] == -B * S0')
        lower = min(RHO ** 2 * H * b * b, RHO * H * H)
        ratio = lower / wnorm(old)
        need(ratio == Q(12 * b * b, 35 + 20 * b), 'ratio == Q(12 * b * b, 35 + 20 * b)')
        need(wnorm(fresh) == RHO * H * H, 'wnorm(fresh) == RHO * H * H')
        print('t', t, 'C', C, 'old upper', wnorm(old), 'new universal lower', lower, 'ratio lower', ratio, 'fresh selected upper', wnorm(fresh))
if __name__ == '__main__':
    main()
