"""All-length one-odd-stem test at fixed positive sources.

For n with (110)^j literal, each donor in this class cuts at original odd
count 2j, then puts all remaining odd letters in one initial odd run.
Positivity bounds that run: 2^h < n+5. The shifted signed potential bounds
its bank by M<=1+4*(9/4)^d. These are complete bounds for this class.
"""
from fractions import Fraction as F
import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)


def need(value, reason):
    if not value:
        raise RuntimeError(reason)


def value(word, n, sign=1):
    for b in word:
        need(n % 2 == int(b), 'literal parity')
        n = (3*n+sign)//2 if b == '1' else n//2
    return n


def bank_list(j, dmax):
    result = []
    bound = int(1+4*F(9, 4)**dmax)
    for M in range(5, bound+1):
        x, p, word, seen = M, 0, '', set()
        while x != 5 and x not in seen and len(word) <= 3*j+dmax:
            seen.add(x)
            b = x % 2
            p += b
            word += str(b)
            if p > 2*j:
                break
            x = (3*x-1)//2 if b else x//2
        if x != 5 or p % 2 or p > 2*j:
            continue
        d = len(word)-3*(p//2)
        if d <= dmax:
            need(d >= 0, 'negative deficit')
            result.append((M, d, p, word))
    return result


N = 12000
hmax = (N+4).bit_length()-1
dmax = max(d for d in range(hmax+1) if 3**hmax > 2**(hmax+d))
maxj = (N+5).bit_length()//3
banks = {j: bank_list(j, dmax) for j in range(1, maxj+1)}
data = {}
for n in range(3, N+1, 8):
    if n % 3 == 0:
        continue
    j = 0
    q = n+5
    while q % 8 == 0:
        q //= 8
        j += 1
    y = 9**j*q-5
    A = F(9**j, 8**j)
    one_stems = []
    for M, d, P, word in banks[j]:
        x = 2**d*(n+5)-M
        for h in range(1, hmax+1):
            if 2**h >= n+5 or 3**h <= 2**(d+h) or (x+1) % 3**h:
                continue
            m = 2**h*(x+1)//3**h-1
            if m <= 0 or m % 3 == 0:
                continue
            v = '1'*h+word+'110'*(j-P//2)
            need(value(v, m) == y, 'one-stem endpoint')
            gain = F(3**h, 2**(d+h))
            need(gain > 1 and m < n+5, 'one-stem cost')
            one_stems.append({'m': m, 'word': v, 'h': h, 'd': d,
                              'M': M, 'gain': str(gain)})
    data[n] = {'n': n, 'j': j, 'y': y, 'A': A, 'one_stems': one_stems,
               'best': (A, n, '110'*j), 'min_extra_zeros': None,
               'min_extra_witness': None}
targets = {}
source_best = {n: (F(1), n, '') for n in data}
for n, row in data.items():
    targets.setdefault(row['y'], []).append(n)
visits = 0
for m in range(1, N+5):
    if m % 3 == 0:
        continue
    x, p, word, seen = m, 0, '', set()
    while x not in seen:
        need(len(word) < 10000, 'unresolved source')
        if x in source_best or x in targets:
            k = F(3**p, 2**len(word))
            if x in source_best and k > source_best[x][0]:
                source_best[x] = (k, m, word)
        if x in targets:
            for n in targets[x]:
                if m < n+5 and k > data[n]['best'][0]:
                    data[n]['best'] = (k, m, word)
                if m < n+5 and k > data[n]['A']:
                    h = p-2*data[n]['j']
                    need(h > 0, 'capped optimality contradicted')
                    used, cut = 0, 0
                    for bit in word:
                        cut += 1
                        used += int(bit)
                        if used == h:
                            break
                    e = word[:cut].count('0')
                    old = data[n]['min_extra_zeros']
                    if old is None or e < old:
                        data[n]['min_extra_zeros'] = e
                        data[n]['min_extra_witness'] = {
                            'm': m, 'word': word, 'stem': word[:cut],
                            'tail': word[cut:], 'gain': str(k/data[n]['A'])}
        seen.add(x)
        bit = x % 2
        p += bit
        word += str(bit)
        visits += 1
        x = (3*x+1)//2 if bit else x//2
    need(x in (1, 2), 'unclassified repeated cycle')
misses = []
for row in data.values():
    need(bool(row['one_stems']) == (row['min_extra_zeros'] == 0),
         'analytic all-length bounds disagree with complete source scan')
    if not row['one_stems'] and row['best'][0] > row['A']:
        misses.append({'n': row['n'], 'j': row['j'], 'y': row['y'],
                       'A': str(row['A']), 'm': row['best'][1],
                       'word': row['best'][2],
                       'gain': str(row['best'][0]/row['A']),
                       'source_best': str(source_best[row['n']][0]),
                       'min_extra_zeros': row['min_extra_zeros'],
                       'min_extra_witness': row['min_extra_witness']})
report = {'N': N, 'hmax': hmax, 'dmax': dmax, 'visits': visits,
          'tested': len(data), 'banks': {j: len(b) for j, b in banks.items()},
          'one_stem_covered': sum(bool(r['one_stems']) for r in data.values()),
          'has_gain': sum(r['best'][0] > r['A'] for r in data.values()),
          'miss_count': len(misses), 'misses': misses,
          'initially_tight_misses': [r for r in misses if r['source_best'] == '1']}
(OUTPUT_DIR / 'full_stem.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({k: v for k, v in report.items() if k not in ('misses', 'initially_tight_misses')}, indent=2))
print(json.dumps(misses[:8], indent=2))
print('initially tight misses', json.dumps(report['initially_tight_misses'][:10], indent=2))
print('one-zero failures', json.dumps([r for r in report['initially_tight_misses']
                                      if r['min_extra_zeros'] > 1][:10], indent=2))
