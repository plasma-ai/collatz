"""Exact finite end of the 2^N-3^K gap used to reject a single block slide.

Published input: Rhin 1987, Proposition (7), p.160: for H>=2,
|u0+u1 log2+u2 log3| >= H^(-13.3). The proof is not reverified here.

If 0<D=2^N-3^K <= 2^(N-K)-1 and 1<=K<N<=2K, then
0<N log2-K log3 <2^(1-K), whereas Rhin gives >(2K)^(-14).
The exact comparison below forces K<128; every remaining (N,K) is checked.
"""

from fractions import Fraction as F

if not 2**127 > 256**14:
    raise ArithmeticError('Failed exact obligation: 2 ** 127 > 256 ** 14')
if not 129**14 < 2 * 128**14:
    raise ArithmeticError('Failed exact obligation: 129 ** 14 < 2 * 128 ** 14')
if not 2 * F(128, 129) ** 14 > 1:
    raise ArithmeticError('Failed exact obligation: 2 * F(128, 129) ** 14 > 1')
exceptions = []
pairs = positive = 0
for K in range(1, 128):
    for N in range(K + 1, 2 * K + 1):
        pairs += 1
        D = 2**N - 3**K
        if D > 0:
            positive += 1
            if D <= 2 ** (N - K) - 1:
                exceptions.append((N, K, D))
if not exceptions == [(2, 1, 1)]:
    raise ArithmeticError('Failed exact obligation: exceptions == [(2, 1, 1)]')
if not 0 < 2**7 - 5**3 == 3 <= 2 ** (7 - 3) - 1:
    raise ArithmeticError(
        'Failed exact obligation: 0 < 2 ** 7 - 5 ** 3 == 3 <= 2 ** (7 - 3) - 1'
    )
print(
    dict(
        pairs=pairs,
        positive=positive,
        exceptions=exceptions,
        threshold=128,
        monotone_ratio_lower=str(2 * F(128, 129) ** 14),
    )
)
