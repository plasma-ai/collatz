from support import require
'Exact progression-refinement replay of retained finite witnesses.'
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from math import comb
import json
ROOT = Path(__file__).resolve().parent.parent / 'assets'

def f(k):
    if k % 2 == 0:
        return (3 * k // 2, 'A')
    if k % 8 == 7:
        return ((9 * k + 1) // 8, 'B')
    return (None, None)

def walk(k, n):
    letters = []
    for _ in range(n):
        k, letter = f(k)
        if k is None:
            return None
        letters.append(letter)
    return (''.join(letters), k)

def source_class(w):
    r = 0
    mod = 1
    endpoint = 0
    slope = 1
    for letter in w:
        denominator = 2 if letter == 'A' else 8
        target = 0 if letter == 'A' else 7
        digit = (target - endpoint) * pow(slope, -1, denominator) % denominator
        r += mod * digit
        endpoint += slope * digit
        if letter == 'A':
            endpoint = 3 * endpoint // 2
            slope *= 3
        else:
            endpoint = (9 * endpoint + 1) // 8
            slope *= 9
        mod *= denominator
    return (r or mod, mod)

def count_forward(n, Y):
    count = 0
    for w in product('AB', repeat=n):
        r, mod = source_class(w)
        if r <= Y:
            count += (Y - r) // mod + 1
    return count

def main(partition):
    data = json.loads((ROOT / 'strata_windows.json').read_text())
    checked = 0
    cache = {}
    for row in data['critical_windows']:
        n, Y = (row['n'], row['Y'])
        if n not in cache:
            cache[n] = [[] for _ in range(n + 1)]
            for letters in product('AB', repeat=n):
                cache[n][letters.count('B')].append(source_class(letters))
        actual = [0] * (n + 1)
        for b, classes in enumerate(cache[n]):
            for r, mod in classes:
                if r <= Y:
                    actual[b] += (Y - r) // mod + 1
        require(sum(actual) == row['count'], "sum(actual) == row['count']")
        for s in row['rows']:
            b = s['b']
            mod = 2 ** (n + 2 * b)
            require(actual[b] == s['count'], "actual[b] == s['count']")
            require(Fraction(s['main']) == Fraction(comb(n, b) * Y, mod), "Fraction(s['main']) == Fraction(comb(n, b) * Y, mod)")
            start = s['translated_start']
            total = 0
            for r, d in cache[n][b]:
                least = (r - start - 1) % d + 1
                if least <= Y:
                    total += (Y - least) // d + 1
            require(total == s['translated_max'], "total == s['translated_max']")
        checked += 1
    pair_counts = []
    for r in data['retained']:
        t = r['t']
        K = r['K']
        num = 0
        for b, points in r['by_total_B'].items():
            for p in points:
                require(walk(p['y'], 2 * t)[0] == p['word'], "walk(p['y'], 2 * t)[0] == p['word']")
                require(p['word'].count('B') == int(b), "p['word'].count('B') == int(b)")
                require(walk(p['y'], t)[1] == p['k'], "walk(p['y'], t)[1] == p['k']")
                require(p['k'] * 4 ** t <= K * 9 ** t, "p['k'] * 4 ** t <= K * 9 ** t")
                num += 1
        pair_counts.append(num)
    require(pair_counts == [2, 12], 'pair_counts == [2, 12]')
    for r in data['sharp_swap']:
        for p in r['points']:
            require(walk(p['y'], r['n'])[0] == p['word'], "walk(p['y'], r['n'])[0] == p['word']")
            require(walk(p['y'], r['t'])[1] == p['k'], "walk(p['y'], r['t'])[1] == p['k']")
            require(p['word'].count('B') == p['B'], "p['word'].count('B') == p['B']")
    fd = json.loads((ROOT / 'fourier_spacing.json').read_text())
    fourier = 0
    for key in ('early_family', 'after_elementary_peeling'):
        for row in fd[key]:
            n = row['n']
            d = row['modulus']
            Y = row['Y']
            m = row['m']
            points = []
            for i in row['indices']:
                rr, dd = source_class('A' * i + 'B' + 'A' * (n - i - 1))
                require(dd == d, 'dd == d')
                points.append(rr % d)
            require(points == row['points'], "points == row['points']")
            sums = sorted(((points[i] + points[j]) % d for i in range(m) for j in range(i, m)))
            sep = min([v - u for u, v in zip(sums, sums[1:])] + [sums[0] + d - sums[-1]])
            require(sep == row['pair_sum_circular_separation'], "sep == row['pair_sum_circular_separation']")
            require(sep > 2 * (Y - 1), 'sep > 2 * (Y - 1)')
            require(not any((1 <= p <= Y for p in points)), 'not any((1 <= p <= Y for p in points))')
            require(Fraction(row['absolute_Fourier_majorant_squared_lower_bound']) == Fraction(3 * m * m * Y * Y, (2 * m - 1) * (2 * Y * Y + 1)), "Fraction(row['absolute_Fourier_majorant_squared_lower_bound']) == Fraction(3 * m * m * Y * Y, (2 * m - 1) * (2 * Y * Y + 1))")
            fourier += 1
    toy = 0
    for Y in [1, 2, 3, 7]:
        n = 12
        d = 2 ** (n + 2)
        m = 3
        points = [source_class('A' * i + 'B' + 'A' * (n - i - 1))[0] for i in range(m)]
        support = {(r - j) % d for r in points for j in range(1, Y + 1)}
        require(len(support) == m * Y, 'len(support) == m * Y')
        sums = Counter(((a + b) % d for a in support for b in support))
        energy = sum((v * v for v in sums.values()))
        require(energy == (2 * m * m - m) * (2 * Y ** 3 + Y) // 3, 'energy == (2 * m * m - m) * (2 * Y ** 3 + Y) // 3')
        toy += 1
    consumer = 0
    boosted = 0
    for s in [7, 1148, 2416, 1820, 3112, 6842, 39872]:
        states = [s]
        letters = []
        while True:
            k, c = f(states[-1])
            if k is None:
                break
            states.append(k)
            letters.append(c)
            require(len(letters) < 1000, 'len(letters) < 1000')
        D = len(letters)
        K = s + 1
        for n in range(1, D // 2 + 1):
            B = letters[:n].count('B')
            h = 0
            while 3 ** (h + 1 + B) <= 2 ** (h + 1 + 2 * B):
                h += 1
            if 2 * n + h > D:
                continue
            Y = K * 3 ** n // 2 ** n
            require(states[n + h] <= Y, 'states[n + h] <= Y')
            require(all((walk(k, n) is not None for k in states[:n + h + 1])), 'all((walk(k, n) is not None for k in states[:n + h + 1]))')
            require(count_forward(n, Y) >= n + h + 1, 'count_forward(n, Y) >= n + h + 1')
            consumer += 1
            boosted += int(h > 0)
    output = {'critical_window_replays': checked, 'retained_joint_counts': pair_counts, 'sharp_swap_points': sum((len(r['points']) for r in data['sharp_swap'])), 'Fourier_pair_sum_certificates': fourier, 'moment_toy_replays': toy, 'finite_consumer_checks': consumer, 'with_positive_logarithmic_boost': boosted, 'partition_prefixes': partition['prefixes'], 'partitions_replayed': partition['partitions_checked'], 'standing': 'author exact finite checks; no asymptotic supplier verified'}
    return output
