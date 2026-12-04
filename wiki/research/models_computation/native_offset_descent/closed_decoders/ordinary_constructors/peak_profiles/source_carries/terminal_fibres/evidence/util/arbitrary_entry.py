"""Exact modular certificate for the arbitrary-entry terminal family.

The fixed-entry result is stronger in its reachability requirement. This
separate family preserves the earlier mathematical counterexample without
allocating any of its enormous ordinary integer inputs.
"""

from fractions import Fraction as F
from .checks import require


def run():
    D = 5077565
    N = 65536
    t = 4719546
    k = 287526
    order = 1001140
    q = 13 * 3**7
    require(D == 2**27 - 3**17 and N == 2**16, 'source A fixed point')
    require(
        pow(2, order, D) == 1 and (N + t * pow(2, k, D)) % D == 0,
        'infinite exponent progression',
    )
    require(0 < t < D and t % (2 * q) == 0, 'positive slope and actual odd guards')
    for rep in (0, 1, 2, 17):
        K = k + order * rep
        res = (N + t * pow(2, K, D * q)) % (D * q)
        require(res % D == 0, 'ordinary normalized input along the progression')
        z = res // D
        require(
            z % 13 == 10 and (2048 * z - 1) % 2187 == 0,
            'normalized residue and incoming Q',
        )
    require(
        N + t < D and 0 < 1 - F(t, D) < 1, 'positive offset and formal-anchor target'
    )
    word = (1, 2, 1, 2, 2) * 2 + (1, 2, 1, 2, 1, 2, 2)
    bits = 27 * 10 + 16
    z = (-0 + N * pow(D, -1, 2**bits)) % 2**bits
    x = (93312 * z + 319) * pow(13, -1, 2**bits) % 2**bits
    require(x % 2 == 1, 'ordinary source input is odd')
    for a in word * 10:
        prod = (3 * x + 1) % 2**bits
        require(
            prod != 0 and (prod & -prod).bit_length() - 1 == a,
            'native repeated A prefix',
        )
        x = prod // 2**a
        bits -= a
    require(k // 27 == 10649, 'base guaranteed source-window length')
    print(
        'arbitrary-entry terminal family: actual odd guards and native A prefixes verified'
    )
