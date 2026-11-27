"""Saturated integer kernels by unimodular Bezout elimination and exact prefixes."""
from fractions import Fraction

def egcd(a, b):
    if not b:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - a // b * y)

def kernel(rows, m):
    cols = [[int(i == j) for i in range(m)] for j in range(m)]
    for row in rows:
        w = [sum((a * b for a, b in zip(row, col))) for col in cols]
        if not any(w):
            continue
        j = next((j for j, x in enumerate(w) if x))
        cols[0], cols[j] = (cols[j], cols[0])
        w[0], w[j] = (w[j], w[0])
        for j in range(1, len(cols)):
            a, b = (w[0], w[j])
            if not b:
                continue
            g, u, v = egcd(a, b)
            c0, cj = (cols[0], cols[j])
            cols[0] = [u * x + v * y for x, y in zip(c0, cj)]
            cols[j] = [-(b // g) * x + a // g * y for x, y in zip(c0, cj)]
            w[0], w[j] = (g, 0)
        cols = cols[1:]
    if not all((sum((a * b for a, b in zip(r, c))) == 0 for r in rows for c in cols)):
        raise AssertionError('exact check failed')
    return cols

def orbit(z, count, p=3, eps=1):
    states, pref, letters = ([Fraction(z)], [(1, 0)], [])
    for s in range(count):
        y = states[-1]
        if not y.denominator % 2:
            raise AssertionError('exact check failed')
        a, b = pref[-1]
        even = y.numerator % 2 == 0
        states.append(p * y / 2 if even else (y + eps) / 2)
        pref.append((p * a, p * b) if even else (a, b + eps * 2 ** s))
        letters.append('E' if even else 'C')
        if not pref[-1][0] * z + pref[-1][1] == 2 ** (s + 1) * states[-1]:
            raise AssertionError('exact check failed')
    return (states, pref, ''.join(letters))
