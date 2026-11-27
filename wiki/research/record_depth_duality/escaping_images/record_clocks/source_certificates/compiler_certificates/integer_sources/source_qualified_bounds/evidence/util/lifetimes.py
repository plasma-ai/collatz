"""Complete positive-source lifetime test retaining the zero cylinder."""
from .check_support import need, output_path
from fractions import Fraction
import json

def levels(X):
    cur = [(0, 0)]
    mod = 1
    p9 = 1
    t = 0
    while cur:
        yield (t, mod, cur)
        nxt = []
        for r, y in cur:
            for digit in (0, 1):
                k = (-y - digit) % 8
                r2 = r + k * mod
                least = r2 if r2 else 8 * mod
                if least <= X:
                    y2 = (9 * (y + k * p9) + digit) // 8
                    need(9 * (y + k * p9) + digit == 8 * y2, '9 * (y + k * p9) + digit == 8 * y2')
                    nxt.append((r2, y2))
        t += 1
        mod *= 8
        p9 *= 9
        cur = nxt

def lifetime(g):
    n = 0
    while g % 8 in (0, 7):
        g = (9 * g + int(g % 8 == 7)) // 8
        n += 1
    return n

def main(bits):
    small = 2 ** 12
    ls = [lifetime(g) for g in range(1, small + 1)]
    for t, mod, cur in levels(small):
        roots = {r for r, y in cur}
        need(all(((g % mod in roots) == (ls[g - 1] >= t) for g in range(1, small + 1))), 'all(((g % mod in roots) == (ls[g - 1] >= t) for g in range(1, small + 1)))')
    X = 2 ** bits
    best = (Fraction(0), 0, 0)
    for t, mod, cur in levels(X):
        if not t:
            continue
        roots = [r if r else mod for r, y in cur]
        minimum = min(roots)
        score = Fraction(4**t, minimum)
        if score > best[0]:
            best = (score, minimum, t)
    result = dict(bits=bits, maximum_lifetime=t, least_maximum_source=minimum,
                  largest_deviation_source=best[1], largest_deviation_lifetime=best[2])
    with open(output_path(__file__), 'w') as stream:
        json.dump(result, stream, indent=2)
