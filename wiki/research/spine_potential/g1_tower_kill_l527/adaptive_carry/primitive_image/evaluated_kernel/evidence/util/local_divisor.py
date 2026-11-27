from exact import require
from fractions import Fraction as F
from pathlib import Path
import json

def valuation(n, p):
    require(n != 0, 'valuation of zero')
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out

def fp(x, p):
    require(x.denominator % p != 0, 'nonintegral normalized entry')
    return x.numerator % p * pow(x.denominator, -1, p) % p

def rank(rows, p):
    rows = [r[:] for r in rows]
    i = 0
    for j in range(len(rows[0])):
        pivot = next((k for k in range(i, len(rows)) if rows[k][j]), None)
        if pivot is None:
            continue
        rows[i], rows[pivot] = (rows[pivot], rows[i])
        scale = pow(rows[i][j], -1, p)
        rows[i] = [x * scale % p for x in rows[i]]
        for k in range(i + 1, len(rows)):
            c = rows[k][j]
            rows[k] = [(a - c * b) % p for a, b in zip(rows[k], rows[i])]
        i += 1
        if i == len(rows):
            break
    return i

def order(r, p):
    x = 1
    for s in range(1, p):
        x = x * r % p
        if x == 1:
            return s
    raise ValueError('order absent')

def checked(h, p):
    q, r = (F(2, 3), F(8, 27))
    s = order(fp(r, p), p)
    nodes = [r ** i for i in range(h)]
    w = [r ** (i // 2) * (q if i % 2 else 1) for i in range(h)]
    values = [[nodes[i] ** (j // 2) * (w[i] if j % 2 else 1) for j in range(h + 1)] for i in range(h)]
    result = []
    transformation_v = 0
    for a in range(min(2 * s, h)):
        ids = list(range(a, h, 2 * s))
        for j, i in enumerate(ids):
            row = [F(0)] * (h + 1)
            for b in ids[:j + 1]:
                den = F(1)
                for c in ids[:j + 1]:
                    if c != b:
                        den *= nodes[b] - nodes[c]
                row = [u + v / den for u, v in zip(row, values[b])]
            result.append([fp(x, p) for x in row])
            for earlier in ids[:j]:
                difference = nodes[i] - nodes[earlier]
                transformation_v += valuation(difference.numerator, p)
                transformation_v -= valuation(difference.denominator, p)
    expected_v = sum(((h - 2 * j) * valuation(27 ** j - 8 ** j, p) for j in range(1, (h - 1) // 2 + 1)))
    actual_rank = rank(result, p)
    require(actual_rank == h, 'normalized matrix lacks full row rank')
    require(transformation_v == expected_v, 'factor valuation mismatch')
    return dict(h=h, p=p, order=s, divisor_valuation=expected_v, normalized_rank=actual_rank)

def run():
    rows = []
    for p in (5, 7, 13, 19, 31, 37):
        s = order(8 * pow(27, -1, p) % p, p)
        for h in sorted({1, 2, 3, 2 * s - 1, 2 * s, 2 * s + 1, 4 * s + 1, 6 * s + 1}):
            if h <= 25:
                item = checked(h, p)
                rows.append(item)
                pass
    rows.append(checked(41, 19))
    pass
    return rows
