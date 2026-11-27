"""Exact prefix witnesses for arbitrary finite odd-step slack (small first tests)."""
import json
from pathlib import Path

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def prefix(r, y):
    m, length = (y, 0)
    for i in range(r, 0, -1):
        for a in range(1, 7):
            if (2 ** a * m - 1) % 3:
                continue
            next_m = (2 ** a * m - 1) // 3
            if next_m <= 0 or (i > 1 and next_m % 3 == 0):
                continue
            m, length = (next_m, length + a)
            break
        else:
            raise AssertionError((r, y, i, m))
    if not 0 < m < 2 ** length:
        raise ValueError('Exact evidence obligation failed')
    return (m, length)

def odd_clock(n, count):
    clock = 0
    while count:
        if not n:
            raise ValueError('Exact evidence obligation failed')
        count -= n % 2
        n = T(n)
        clock += 1
    return clock
rows = []
for r in range(1, 5):
    q = 3 ** r
    ys = [y for y in range(1, q) if y % 3]
    prefixes = {y: prefix(r, y) for y in ys}
    for slack in (0, 1, 3):
        horizon = max((odd_clock(d, slack + 1) for d in range(1 - q, q) if d))
        js = {}
        for y in ys:
            j = horizon + q.bit_length() + 4
            while pow(2, j, q) != y:
                j += 1
            js[y] = j
        checks = 0
        for y in ys:
            x, length = prefixes[y]
            for other in ys:
                j = js[other]
                w = (2 ** j - other) // q
                n = x + 2 ** length * w
                m, odds = (n, 0)
                for _ in range(length):
                    if not m > 1:
                        raise ValueError('Exact evidence obligation failed')
                    odds += m % 2
                    m = T(m)
                if not (odds == r and m == 2 ** j + y - other):
                    raise ValueError('Exact evidence obligation failed')
                if y == other:
                    if not m & m - 1 == 0:
                        raise ValueError('Exact evidence obligation failed')
                else:
                    count = 0
                    while count <= slack:
                        if not m > 1:
                            raise ValueError('Exact evidence obligation failed')
                        count += m % 2
                        m = T(m)
                checks += 1
        rows.append(dict(r=r, slack=slack, fooling_size=len(ys), checks=checks, largest_exponent=max(js.values())))
out = dict(rows=rows)
print(json.dumps(out), flush=True)
