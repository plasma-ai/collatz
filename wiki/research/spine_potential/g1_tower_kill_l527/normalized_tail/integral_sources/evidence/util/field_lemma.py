"""Exhaustive finite check of the leading-coefficient consequence of rank two."""

from checks import require
from itertools import product
import json
from pathlib import Path
from source import check
from character import modrank


def trim(a):
    a = [x % 3 for x in a]
    while a and (not a[-1]):
        a.pop()
    return a


def pos(row):
    return max(((len(a) - 1, i) for i, a in enumerate(row)))


def normal(c, L):
    rows = [[[0] * L + [1], []], [trim(c[:L]), [1]]]
    while pos(rows[0])[1] == pos(rows[1])[1]:
        hi, lo = sorted(range(2), key=lambda i: pos(rows[i]), reverse=True)
        d, j = pos(rows[hi])
        e, _ = pos(rows[lo])
        shift = d - e
        factor = rows[hi][j][-1] * pow(rows[lo][j][-1], -1, 3) % 3
        for k in range(2):
            a = rows[hi][k] + [0] * (
                max(len(rows[hi][k]), shift + len(rows[lo][k])) - len(rows[hi][k])
            )
            for i, b in enumerate(rows[lo][k]):
                a[shift + i] -= factor * b
            rows[hi][k] = trim(a)
    check(sum((pos(row)[0] for row in rows)) == L, 'predictable degree sum over F3')
    return rows


def run(D, L):
    total = 0
    rank2 = 0
    for c in product(range(3), repeat=L):
        total += 1
        rows = normal(c, L)
        if max((pos(row)[0] for row in rows)) > D:
            continue
        rank2 += 1
        m = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
        character = [c[D - j] for j in range(D + 1)]
        check(modrank(m) == len(m), 'rank two gives full constraint rank')
        check(
            modrank(m + [character]) == len(m) + 1,
            'rank two gives a unit leading numerator',
        )
        ar = next((row for row in rows if pos(row)[1] == 0))
        check(
            len(ar[0]) - 1 <= D and ar[0][-1] != 0,
            'shift the A-leading row to degree D',
        )
    return dict(D=D, L=L, total=total, rank_two_cases=rank2)
