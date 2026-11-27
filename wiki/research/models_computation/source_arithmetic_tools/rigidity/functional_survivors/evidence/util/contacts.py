"""First tests of the relayed missed-contact criteria at unchanged sources."""
from common import require
from pathlib import Path

def prefix(p, q, source, cap):
    ys, word = ([source], [])
    for _ in range(cap):
        e = -ys[-1] % q
        if e > 1:
            break
        word.append(e)
        ys.append((p * ys[-1] + (p - q) * e) // q)
    return (ys, word)

def v2(x):
    require(x, 'x')
    x = abs(x)
    return (x & -x).bit_length() - 1

def run():
    counts = dict(rows=0, unique_minimum=0, small_nonzero=0, all_zero_missed=0, closing=0)
    for p, q, s, cap in ((9, 8, 891711488, 100), (3, 2, 1, 80)):
        ys, word = prefix(p, q, s, cap)
        a = q.bit_length() - 1
        for n in range(1, 9):
            for m in range(min(7, len(word) - 2 * n + 2)):
                rows = [[int(r == j) for r in range(n)] for j in range(n)]
                rows += [[0] * n]
                rows += [[((r + 1) * (h + 1) + r * r) % 7 - 3 for r in range(n)] for h in range(19)]
                for row in sorted(set(map(tuple, rows))):
                    d = [sum((row[r] * word[m + r + i] for r in range(n))) for i in range(n)]
                    k = next((i for i, x in enumerate(d) if x), n)
                    phi = sum((row[r] * ys[m + r] for r in range(n)))
                    endpoint = sum((row[r] * ys[m + n + r] for r in range(n)))
                    total = sum((p ** (n - 1 - i) * q ** i * d[i] for i in range(k, n)))
                    require(p ** n * phi == q ** n * endpoint - (p - q) * total, 'p ** n * phi == q ** n * endpoint - (p - q) * total')
                    carry, closes = (0, True)
                    for x in d[k:]:
                        numerator = p * carry + x
                        if numerator % q:
                            closes = False
                            break
                        carry = numerator // q
                    require(closes == (phi % q ** n == 0), 'closes == (phi % q ** n == 0)')
                    counts['closing'] += closes
                    counts['rows'] += 1
                    if k == n:
                        require(closes, 'closes')
                        counts['all_zero_missed'] += 1
                        continue
                    vals = [a * i + v2(d[i]) for i in range(k, n) if d[i]]
                    low = min(vals)
                    if low < a * n and vals.count(low) == 1:
                        require(phi and v2(phi) == low, 'phi and v2(phi) == low')
                        counts['unique_minimum'] += 1
                    if max((abs(x) for x in d)) < q:
                        require(not closes and phi, 'not closes and phi')
                        counts['small_nonzero'] += 1
    require(all(counts.values()), 'all(counts.values())')
    return counts
