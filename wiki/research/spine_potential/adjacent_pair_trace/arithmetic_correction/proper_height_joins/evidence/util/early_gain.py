"""Classify early bank witnesses against all source-time-zero unit heads."""
from fractions import Fraction as F
import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)


def need(value, reason):
    if not value:
        raise RuntimeError(reason)


base = OUTPUT_DIR
data = json.loads((base/'banks.json').read_text())
witnesses = []
for row in data['unit_prefix']:
    b = row['bank']
    r, h, d = b['P']//2, row['stem_h'], b['d']
    if r == 0:
        continue
    binary = 8**r
    ternary = 3**row['h']
    n0 = binary-5
    n = n0+binary*((row['r']-n0)*pow(binary, -1, ternary) % ternary)
    if not 1 < n < 50000 or n % 3 == 0:
        continue
    m = 2**h*(2**d*n+b['b']+1)//3**h-1
    need(0 < m < n and m % 3, 'bad source')
    v = '1'*h+b['word']
    x, p = m, 0
    for bit in v:
        need(x % 2 == int(bit), 'parity')
        p += x % 2
        x = (3*x+1)//2 if x % 2 else x//2
    need(x == 9**r*((n+5)//binary)-5, 'early endpoint')
    gain = F(3**h, 2**(d+h))
    need(gain > 1, 'gain')
    witnesses.append({'n': n, 'm': m, 'r': r, 'h': h, 'd': d,
                      'M': b['M'], 'word': v, 'gain': str(gain), 'endpoint': x})
targets = {w['n'] for w in witnesses}
best = {n: (F(1), n, 0, 0) for n in targets}
max_source = max(targets, default=0)
visits = 0
for m in range(1, max_source):
    if m % 3 == 0:
        continue
    x, p, t, seen = m, 0, 0, set()
    while x not in seen:
        need(t < 10000, 'unresolved source: no all-length certificate')
        if x in targets:
            k = F(3**p, 2**t)
            if k > best[x][0]:
                best[x] = (k, m, t, p)
        seen.add(x)
        p += x % 2
        t += 1
        visits += 1
        x = (3*x+1)//2 if x % 2 else x//2
    need(x in (1, 2), 'unclassified cycle')
for w in witnesses:
    w['time_zero_best'] = [str(best[w['n']][0]), *best[w['n']][1:]]
novel = [w for w in witnesses if best[w['n']][0] == 1]
report = {'source_scan_max': max_source, 'visits': visits,
          'witnesses': witnesses, 'no_time_zero_gain': novel}
(base/'early_gain.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({'source_scan_max': max_source, 'visits': visits,
                  'witness_count': len(witnesses),
                  'new_early_gain_count': len(novel),
                  'new_early_gains': novel[:10]}, indent=2))
