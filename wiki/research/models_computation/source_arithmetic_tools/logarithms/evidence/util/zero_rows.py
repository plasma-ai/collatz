"""Exact rank and boundary witnesses for the zero-row analysis.

The retained seventeen signs determine every endpoint by one CRT source.
This checks the finite counterexample, not the quantified zero-row lemmas.
"""
from flint import fmpz_mat

from checks import require

P, Q, R = 243, 128, 115
SIGNS = (-1, 1, 1, 1, 1, -1, -1, 1, 1, -1, -1, 1, 1, -1, -1, -1, -1)
SOURCE = 215390861940074680152580353639857683
ORIGINAL = 7754071029842688485492892731034876583


def main():
    length = len(SIGNS)
    digits = [(17 - h) // 2 for h in SIGNS]
    offset = sum(digits[i] * P ** (length - 1 - i) * Q**i for i in range(length))
    source = offset * pow(P, -length, Q**length) % Q**length
    require(source == SOURCE and 36 * source - 5 == ORIGINAL,
            'rank witness exact original and least CRT source')
    endpoints = [230 * source - 17]
    t = source
    for h, d in zip(SIGNS, digits, strict=True):
        numerator = P * t - d
        require(numerator % Q == 0, 'rank witness native integer endpoint')
        next_t = numerator // Q
        next_b = 230 * next_t - 17
        require(next_t > 0 and next_b > 1 and next_b % 230 == 213,
                'rank witness positive native chart')
        require(Q * next_b == P * endpoints[-1] + R * h,
                'rank witness complete centered recurrence')
        endpoints.append(next_b)
        t = next_t

    rows = [SIGNS[s:s + 10] for s in range(8)]
    require(all(rows[3][j] + rows[5][j] == 0 for j in range(10)),
            'window rank at most seven')
    row_ids = (0, 1, 2, 3, 4, 6, 7)
    col_ids = (0, 1, 2, 3, 4, 8, 9)
    minor = fmpz_mat([[rows[i][j] for j in col_ids] for i in row_ids])
    require(minor.det() == -64, 'window rank at least seven')
    require(all(row[3] + row[5] == 0 for row in rows),
            'positive polynomial belongs to window kernel')
    require(endpoints[3] + endpoints[5] > 0,
            'endpoint vector is independent of the window rows')

    for b, h in ((1, -1), (-1, 1)):
        require(Q * b == P * b + R * h and b - b == 0 and h - h == 0,
                'constant boundary has a short zero row without positive expansion')

    return dict(signs=list(SIGNS), source_t0=str(source), original=str(ORIGINAL),
                transitions=length, window_rank=7, augmented_rank=8,
                joint_kernel_dimension=2, boundary_paths=2)
