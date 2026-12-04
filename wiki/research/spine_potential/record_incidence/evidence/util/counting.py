from support import require
'Exact branch-count strata and adjacent-swap tests; no asymptotic inference.'
from fractions import Fraction
from itertools import product
from math import comb
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / 'assets'

def affine(w):
    a, d, b = (1, 1, 0)
    for letter in w:
        if letter == 'A':
            a, d, b = (3 * a, 2 * d, 3 * b)
        else:
            a, d, b = (9 * a, 8 * d, 9 * b + d)
    return (a, d, b)

def residue(w):
    a, d, b = affine(w)
    r = -b * pow(a, -1, d) % d
    return r if r else d

def literal(k, n):
    w = ''
    for _ in range(n):
        if k % 2 == 0:
            w += 'A'
            k = 3 * k // 2
        elif k % 8 == 7:
            w += 'B'
            k = (9 * k + 1) // 8
        else:
            return None
    return (w, k)

def exact_strata(n):
    groups = [[] for _ in range(n + 1)]
    for letters in product('AB', repeat=n):
        w = ''.join(letters)
        groups[w.count('B')].append((residue(w), w))
    out = []
    for bcount, rows in enumerate(groups):
        rows.sort()
        d = 2 ** (n + 2 * bcount)
        number = len(rows)
        worst = max(((Fraction(i + 1) - Fraction(number * r, d), r, w, i + 1) for i, (r, w) in enumerate(rows)))
        require(len({r for r, _ in rows}) == number, 'len({r for r, _ in rows}) == number')
        if n % 2 == 0 and bcount == n // 2:
            base = 'AB' * (n // 2)
            a0, d0, b0 = affine(base)
            r0 = residue(base) % d0
            for orientation in product((0, 1), repeat=n // 2):
                w = ''.join(('BA' if x else 'AB' for x in orientation))
                predicted = r0 - sum((x * 2 ** (4 * i) * pow(3 ** (3 * i + 3), -1, d0) for i, x in enumerate(orientation)))
                require(predicted % d0 == residue(w) % d0, 'predicted % d0 == residue(w) % d0')
        out.append({'b': bcount, 'size': number, 'modulus': d, 'first_two': rows[:2], 'max_prefix_discrepancy': str(worst[0]), 'discrepancy_witness': {'Y': worst[1], 'last_word': worst[2], 'count': worst[3]}, 'R25over16_window_count': sum((r * 16 ** n <= 25 ** n for r, _ in rows))})
    return out

def retained():
    out = []
    for K, t in ((28, 9), (300, 7)):
        X = K * 9 ** t // 4 ** t
        groups = {}
        for k in range(1, X + 1):
            f = literal(k, t)
            if f is None:
                continue
            y = k
            for _ in range(t):
                if y % 3 == 0:
                    y = 2 * y // 3
                elif y % 9 == 8:
                    y = (8 * y - 1) // 9
                else:
                    break
            else:
                whole = literal(y, 2 * t)
                require(whole is not None, 'whole is not None')
                w = whole[0]
                groups.setdefault(w.count('B'), []).append({'k': k, 'y': y, 'word': w})
        out.append({'K': K, 't': t, 'by_total_B': groups})
    return out

def sharp_swap():
    rows = []
    for j in range(8):
        t = 2 * j + 2
        n = 2 * t
        M = 2 ** (2 * j) * 3 ** (2 * j + 1)
        multiplier = [93, 141, 45][j % 3]
        points = []
        for k in (multiplier * M, (multiplier + 1) * M):
            y = k
            for _ in range(t):
                if y % 3 == 0:
                    y = 2 * y // 3
                elif y % 9 == 8:
                    y = (8 * y - 1) // 9
                else:
                    raise AssertionError('illegal backward swap prefix')
            w, endpoint = literal(y, n)
            require((y - residue(w)) % 2 ** (n + 2 * w.count('B')) == 0, "(y - residue(w)) % 2 ** (n + 2 * w.count('B')) == 0")
            require(literal(y, t)[1] == k, 'literal(y, t)[1] == k')
            points.append({'k': k, 'y': y, 'word': w, 'B': w.count('B')})
        require(points[0]['y'] == multiplier * 2 ** n // 12, "points[0]['y'] == multiplier * 2 ** n // 12")
        require(points[1]['y'] == ((multiplier + 1) * 2 ** n - 1) // 9, "points[1]['y'] == ((multiplier + 1) * 2 ** n - 1) // 9")
        require([p['B'] for p in points] == [1, 2], "[p['B'] for p in points] == [1, 2]")
        rows.append({'j': j, 't': t, 'n': n, 'points': points})
    return rows

def critical_windows(n, Ks=(1, 2, 7, 28, 100, 300)):
    groups = [[] for _ in range(n + 1)]
    for letters in product('AB', repeat=n):
        w = ''.join(letters)
        groups[w.count('B')].append((residue(w), w))
    for group in groups:
        group.sort()
    out = []
    for K in Ks:
        Y = K * 3 ** n // 2 ** n
        rows = []
        for b, group in enumerate(groups):
            d = 2 ** (n + 2 * b)
            count = sum((0 if r > Y else (Y - r) // d + 1 for r, w in group))
            main = Fraction(comb(n, b) * Y, d)
            whole, tail = divmod(Y, d)
            residues = sorted((r % d for r, w in group))
            twice = residues + [r + d for r in residues]
            high = 0
            best = (0, 0)
            if tail:
                for low in range(len(residues)):
                    high = max(high, low)
                    while high < low + len(residues) and twice[high] - twice[low] < tail:
                        high += 1
                    best = max(best, (high - low, twice[low] - 1))
            translated_max = whole * len(group) + best[0]
            rows.append({'b': b, 'count': count, 'main': str(main), 'excess': str(Fraction(count) - main), 'translated_max': translated_max, 'translated_start': best[1] % d, 'first_points': [(r, w) for r, w in group if r <= Y][:20]})
        out.append({'n': n, 'K': K, 'Y': Y, 'count': sum((row['count'] for row in rows)), 'sum_translated_max': sum((row['translated_max'] for row in rows)), 'positive_excess': str(sum((max(Fraction(row['excess']), 0) for row in rows))), 'unit_failures': [row for row in rows if Fraction(row['excess']) > 1], 'rows': rows})
    return out
