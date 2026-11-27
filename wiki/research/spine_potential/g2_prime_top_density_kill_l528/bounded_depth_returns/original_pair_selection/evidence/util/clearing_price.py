"""Exact exploratory tests of source payment and clearing-clock transport.

This is a finite research check, not an independent verification or an H2 test.
"""

from fractions import Fraction as F
from pathlib import Path


def step(x, p=3, sign=1):
    return (p * x + sign) // 2 if x % 2 else x // 2


def clear(num, a, p=3, sign=1):
    word = []
    while a:
        if len(word) >= 10000:
            raise ArithmeticError("clearing horizon")
        odd = num % 2
        if odd:
            num = (num + sign * p ** (a - 1)) // 2
            a -= 1
        else:
            num //= 2
        word.append(odd)
    return num, word


def scan(limit, p=3, sign=1):
    count = positives = 0
    failures = []
    largest = (F(0), None)
    for n in range(3, limit + 1, 2):
        x, y, s, r = step(n, p, sign), (n - 1) // 2, 1, 0
        floor = True
        seen = set()
        for t in range(1000):
            state = (x, y, s - r)
            if state in seen:
                break
            seen.add(state)
            count += 1
            floor &= x >= n
            a = s - r
            if a > 0:
                num = y * p**a - x
                if num > 0:
                    positives += 1
                    m, word = clear(num, a, p, sign)
                    row = dict(
                        n=n,
                        t=t,
                        X=x,
                        Y=y,
                        a=a,
                        M=m,
                        floor=floor,
                        k=len(word),
                        word="".join(map(str, word)),
                    )
                    if F(m, n) > largest[0]:
                        largest = (F(m, n), row)
                    if m >= n:
                        failures.append(row)
                        if len(failures) >= 8:
                            return dict(
                                limit=limit,
                                p=p,
                                sign=sign,
                                cuts=count,
                                positives=positives,
                                failures=failures,
                                largest=[str(largest[0]), largest[1]],
                            )
            if x > 2**1024 or y > 2**1024:
                raise ArithmeticError("integer horizon")
            sx, sy = x % 2, y % 2
            x, y = step(x, p, sign), step(y, p, sign)
            s, r = s + sx, r + sy
        else:
            raise ArithmeticError("ordinary horizon")
    return dict(
        limit=limit,
        p=p,
        sign=sign,
        cuts=count,
        positives=positives,
        failures=failures,
        largest=[str(largest[0]), largest[1]],
    )
