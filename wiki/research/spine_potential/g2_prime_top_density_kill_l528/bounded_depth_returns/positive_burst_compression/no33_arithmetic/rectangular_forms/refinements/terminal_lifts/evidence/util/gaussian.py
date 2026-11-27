"""Exact Gaussian family with two tied leading tail terms."""

from fractions import Fraction as F

from common import require, valuation


def add(a, b, shift=0, scale=1):
    result = list(a) + [0] * max(0, shift + len(b) - len(a))
    for j, x in enumerate(b):
        result[j + shift] += scale * x
    while len(result) > 1 and not result[-1]:
        result.pop()
    return result


def gaussian(n):
    row = [[1]]
    for nn in range(1, n + 1):
        row = [
            add(row[k] if k < len(row) else [0], row[k - 1], nn - k) if k else [1]
            for k in range(nn + 1)
        ]
    return row


def relation(n, width):
    row = gaussian(n)
    return (
        [[0]]
        + [
            [0] * (n + 1 - k) + [(-1) ** (n + k - 1) * x for x in row[k - 1]]
            for k in range(1, n + 2)
        ]
        + [[0] for _ in range(n + 2, width + 1)]
    )


def check(n):
    m, degree = 18 * n, n * n
    tval = 3 * m + 7
    r = [
        add(s, a, m + 2, 2) for s, a in zip(relation(n + 1, 2 * n), relation(n, 2 * n))
    ]
    require(max(len(p) - 1 for p in r) <= degree, 'Degree-square budget')
    require(
        max(abs(x) for p in r for x in p) <= 2 ** (n + 1), 'Small coefficient height'
    )
    require(r[n + 2] == [1], 'Primitive two-adic content')
    for i in range(1, n + 1):
        moment = [0]
        for k, p in enumerate(r):
            moment = add(moment, p, (i - k) * (i - k - 1) // 2)
        require(not any(moment), 'Every exact polynomial zero moment')
    q = F(8, 9)
    t = q**m * F(128, 243)
    require(2 * q ** (m + 2) == 3 * t, 'Exact first-moment scale')
    values = [sum((F(x) * q**j for j, x in enumerate(p)), F(0)) for p in r]

    def moment(i):
        return sum(
            (x * q ** ((i - k) * (i - k - 1) // 2) for k, x in enumerate(values)), F(0)
        )

    require(valuation(moment(n + 1)) == tval, 'First moment at the strict threshold')
    require(valuation(moment(n + 2)) == 0, 'Second moment a unit')
    pair = moment(n + 1) * t ** (n + 1) + moment(n + 2) * t ** (n + 2)
    require(
        valuation(pair) == (n + 2) * tval + 2 < (n + 3) * tval,
        'Combined first two terms certify a nonzero remainder',
    )
