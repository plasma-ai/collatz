"""Symbolic original-source kernel budget and its exact small first test.

The original-source theorem is conditional on the source actually having
3m native digits. No source is substituted to fulfill this premise.
"""
from .check_support import need, output_path
from fractions import Fraction as F
from itertools import product
import json
from .native import original

def mul(c):
    q = [0] * (len(c) + 1)
    for i, x in enumerate(c):
        q[i] -= 9 * x
        q[i + 1] += 8 * x
    return q

def strip(c, delta, m):
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    while sum((F(v) * F(9, 8) ** j for j, v in enumerate(c))) == 0:
        q = [0] * (len(c) - 1)
        work = c[:]
        for j in range(len(q) - 1, -1, -1):
            need(work[j + 1] % 8 == 0, 'work[j + 1] % 8 == 0')
            q[j] = work[j + 1] // 8
            work[j + 1] -= 8 * q[j]
            work[j] += 9 * q[j]
        need(work == [0] * len(work) and mul(q) == c, 'work == [0] * len(work) and mul(q) == c')
        need(sum(map(abs, q)) <= sum(map(abs, c)), 'sum(map(abs, q)) <= sum(map(abs, c))')
        need(all((sum((q[j] * delta[t + j] for j in range(len(q)))) == 0 for t in range(m))), 'all((sum((q[j] * delta[t + j] for j in range(len(q)))) == 0 for t in range(m)))')
        c = q
    return c

def first_test():
    m = 2
    n = 4
    H = 8
    informative = 0
    maxnorm = 0
    affordable = 0
    for bits in product((0, 1), repeat=m + n):
        delta = [b - a for a, b in zip(bits, bits[1:])]
        Q = [delta[t:t + n] for t in range(m)]
        seen = {}
        for x in product(range(H + 1), repeat=n):
            target = tuple((sum((a * b for a, b in zip(row, x))) for row in Q))
            if target in seen:
                c = [a - b for a, b in zip(x, seen[target])]
                break
            seen[target] = x
        else:
            raise AssertionError('pigeonhole failure')
        need(any(c) and sum(map(abs, c)) <= 8 * m * m < 8 ** m, 'any(c) and sum(map(abs, c)) <= 8 * m * m < 8 ** m')
        c = strip(c, delta, m)
        need(any(c) and sum((F(v) * F(9, 8) ** j for j, v in enumerate(c))) != 0, 'any(c) and sum((F(v) * F(9, 8) ** j for j, v in enumerate(c))) != 0')
        need(all((sum((c[j] * delta[t + j] for j in range(len(c)))) == 0 for t in range(m))), 'all((sum((c[j] * delta[t + j] for j in range(len(c)))) == 0 for t in range(m)))')
        informative += 1
        maxnorm = max(maxnorm, sum(map(abs, c)))
        G = original(list(bits))[0]
        g = G
        f = []
        for e in bits:
            need((9 * g + e) % 8 == 0, '(9 * g + e) % 8 == 0')
            new = (9 * g + e) // 8
            f.append(new - g)
            g = new
        bill = sum((abs(c[j]) * f[j] for j in range(len(c))))
        affordable += int(bill < 8 ** m)
        need(G + 1 > 4 ** (m - 1), 'G + 1 > 4 ** (m - 1)')
    return dict(words=informative, max_l1=maxnorm, affordable=affordable)

def main():
    ratios = {m: F(2 * m * m, 9) * F(81, 128) ** m for m in (2, 3, 4)}
    need(all((x < 1 for x in ratios.values())), 'all((x < 1 for x in ratios.values()))')
    need(F(5, 4) ** 2 * F(81, 128) == F(2025, 2048) < 1, 'F(5, 4) ** 2 * F(81, 128) == F(2025, 2048) < 1')
    need(8 * 2 ** 2 < 8 ** 2, '8 * 2 ** 2 < 8 ** 2')
    need(F(3, 2) ** 2 < 8, 'F(3, 2) ** 2 < 8')
    for m in range(2, 101):
        n = 2 * m
        H = 2 * n
        need((H + 1) ** n > (2 * n * H + 1) ** m, '(H + 1) ** n > (2 * n * H + 1) ** m')
        need(8 * m * m < 8 ** m, '8 * m * m < 8 ** m')
        need(F(2 * m * m, 9) * F(81, 128) ** m < 1, 'F(2 * m * m, 9) * F(81, 128) ** m < 1')
    example = first_test()
    result = dict(base_ratios={str(k): str(v) for k, v in ratios.items()}, monotone_ratio='2025/2048', small_test=example)
    with open(output_path(__file__), 'w') as stream:
        json.dump(result, stream, indent=2)
