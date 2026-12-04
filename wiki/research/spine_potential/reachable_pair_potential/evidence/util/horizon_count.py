"""Exact parity bijections and horizon counts through 16384."""

from fractions import Fraction as Q
from util.paid.checks import require


def certificate():
    rows = []
    for k in range(2, 15):
        N = 2**k
        words = set()
        plus = minus = 0
        for y in range(1, N + 1):
            x = y
            word = 0
            hit = False
            for j in range(k):
                word |= x % 2 << j
                x = (3 * x + 1) // 2 if x % 2 else x // 2
                hit |= x * x > N**3
            words.add(word)
            plus += hit
            x = y
            hit = False
            for j in range(k):
                x = (3 * x - 1) // 2 if x % 2 else x // 2
                hit |= x * x > N**3
            minus += hit
        require(len(words) == N, 'Exact check: len(words) == N')
        require(
            plus**2 <= 4 * N and minus**2 <= N,
            'Exact check: plus ** 2 <= 4 * N and minus ** 2 <= N',
        )
        require(
            Q(3**k) + Q(3, 2) ** k - 1 < N * N,
            'Exact check: Q(3 ** k) + Q(3, 2) ** k - 1 < N * N',
        )
        rows.append(
            {
                'k': k,
                'N': N,
                'plus_fast_A_3_over_2': plus,
                'minus_fast_A_3_over_2': minus,
                'first_k_parities_bijective': True,
                'A_2_fast_count_zero': True,
            }
        )
    require(
        Q(1, 2) * Q(3, 2) + Q(1, 2) * Q(1, 2) == 1,
        'Exact check: Q(1, 2) * Q(3, 2) + Q(1, 2) * Q(1, 2) == 1',
    )
    require(
        Q(1, 2) * Q(5, 2) + Q(1, 2) * Q(1, 2) == Q(3, 2),
        'Exact check: Q(1, 2) * Q(5, 2) + Q(1, 2) * Q(1, 2) == Q(3, 2)',
    )
    require(
        (3 * 3 + 1) // 2 == (3 * 13 + 1) // 8 == 5,
        'Exact check: (3 * 3 + 1) // 2 == (3 * 13 + 1) // 8 == 5',
    )
    require(
        pow(2, -1, 3) == pow(2, -3, 3) == 2,
        'Exact check: pow(2, -1, 3) == pow(2, -3, 3) == 2',
    )
    out = {
        'horizon': rows,
        'same_offset_counterexample': {
            'sources': [3, 13],
            'valuations': [1, 3],
            'common_syracuse_endpoint': 5,
            'offset_mod3': 2,
            'slopes': ['3/2', '3/8'],
        },
    }
    return out
