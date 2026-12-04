"""All possible primitive unit determinant types permitting 0 1^r <-> 1^r 0.

Rhin's 13.3 bound bounds K below 256, as proved in L11496.
This program checks all remaining types, without a period or height premise.
"""

from fractions import Fraction as F
from itertools import combinations
from word_trades import carry

if not 2**127 > 512**14:
    raise ArithmeticError('Failed exact obligation: 2 ** 127 > 512 ** 14')
if not 2 * 256**28 > 257**28:
    raise ArithmeticError('Failed exact obligation: 2 * 256 ** 28 > 257 ** 28')
exceptions = []
types = 0
tests = 0
for K in range(1, 256):
    powers = [3**r - 2**r for r in range(1, K + 1)]
    for N in range(K + 1, 2 * K + 1):
        D = 2**N - 3**K
        if D <= 0:
            continue
        types += 1
        for r, A in enumerate(powers, 1):
            tests += 1
            if A % D == 0:
                B = 2 ** (N - r) - 3 ** (K - r)
                if not (B > 0 and B % D == 0):
                    raise ArithmeticError(
                        'Failed exact obligation: B > 0 and B % D == 0'
                    )
                exceptions.append((N, K, r, D))
print(dict(types=types, tests=tests, exceptions=exceptions))
if not exceptions == [(2, 1, 1, 1), (5, 3, 2, 5), (8, 5, 4, 13)]:
    raise ArithmeticError(
        'Failed exact obligation: exceptions == [(2, 1, 1, 1), (5, 3, 2, 5), (8, 5, 4, 13)]'
    )
checked = 0
for N, K in [(5, 3), (8, 5)]:
    D = 2**N - 3**K
    residues = set()
    for places in combinations(range(N), K):
        W = [int(i in places) for i in range(N)]
        residues.add(carry(W) % D)
        checked += 1
    if not 0 not in residues:
        raise ArithmeticError('Failed exact obligation: 0 not in residues')
    print(dict(N=N, K=K, D=D, carry_residues=sorted(residues)))
if not checked == 66:
    raise ArithmeticError('Failed exact obligation: checked == 66')
