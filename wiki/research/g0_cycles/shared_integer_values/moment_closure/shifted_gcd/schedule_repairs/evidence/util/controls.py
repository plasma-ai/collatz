from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
from defects import physical, close
from schedules import schedule_word, primitive
p = Path(__file__).resolve().parents[1]
records = json.loads((p / 'assets' / 'schedules.json').read_text())['records']
counts = Counter()
by_h = {}
best = {}
bad = []
for rec in records:
    w = tuple(schedule_word(rec['P'], rec['Q'], rec['p'], rec['r'], rec['mode']))
    den, above = physical(w, rec['H'])
    require(den >= 2 ** rec['H'] - 1, "den >= 2 ** rec['H'] - 1")
    require(primitive(list(w)) and above == rec['min_gt1'], "primitive(list(w)) and above == rec['min_gt1']")
    counts['words'] += 1
    counts['minimum_above_one'] += above
    counts['primitive'] += 1
    row = by_h.setdefault(rec['H'], Counter())
    row['words'] += 1
    row['minimum_above_one'] += above
    if above and (rec['H'] not in best or den < best[rec['H']]['d']):
        best[rec['H']] = {k: rec[k] for k in ('H', 'P', 'Q', 'p', 'r', 'mode')}
        best[rec['H']]['d'] = den
        best[rec['H']]['ratio'] = str(Fraction(2 ** rec['H'] - 1, den))
    if not above and (not bad):
        A, B, N, W = close(w, rec['H'])
        g = gcd(W, B - A)
        q = (B - A) // g
        n = W // g
        minimum = n
        for e in w:
            minimum = min(minimum, n)
            n = (3 * n + q) // 2 ** e
        bad.append(dict(H=rec['H'], P=rec['P'], Q=rec['Q'], p=rec['p'], r=rec['r'], mode=rec['mode'], minimum=str(Fraction(minimum, q))))
require(dict(counts) == {'words': 532, 'minimum_above_one': 277, 'primitive': 532}, "dict(counts) == {'words': 532, 'minimum_above_one': 277, 'primitive': 532}")
controls = []
for word, H in [((2,), 1), ((1, 1, 3), 2), ((4, 1, 1, 1, 1), 3), ((1, 1, 1, 4), 3)]:
    den, above = physical(word, H)
    controls.append({'word': word, 'H': H, 'd': den, 'min_gt1': above})
for multiplier, offset, ns in [(3, -1, (5, 7)), (3, -1, (17, 25, 37, 55, 41, 61, 91)), (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27)), (3, 5, (19, 31, 49)), (3, 59, (217, 355, 281, 451, 353, 559))]:
    es = []
    for i, n in enumerate(ns):
        v = multiplier * n + offset
        e = (v & -v).bit_length() - 1
        require(v >> e == ns[(i + 1) % len(ns)], 'v >> e == ns[(i + 1) % len(ns)]')
        es.append(e)
    controls.append({'multiplier': multiplier, 'offset': offset, 'numerators': ns, 'word': es})
u = (169, 32, 48, 72, 108, 162, 243)
for a, b, e in zip(u, u[1:], (4, 1, 1, 1, 1, 1)):
    require(2 ** e * b == 3 * a + 5 * ((2 ** (e - 1) - 1) // 7), '2 ** e * b == 3 * a + 5 * ((2 ** (e - 1) - 1) // 7)')
v = 3 * (14 * u[-1] - 5) + 5
require((v & -v).bit_length() - 1 == 2, '(v & -v).bit_length() - 1 == 2')
out = {'advance_replay': dict(counts), 'by_H': {h: dict(r) for h, r in by_h.items()}, 'qualified_maxima': best, 'first_minimum_failure': bad, 'controls': controls, 'nonclosed_prefix_last_next_exponent': 2}
(p / 'output' / 'controls.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps({k: out[k] for k in ('advance_replay', 'by_H', 'first_minimum_failure')}, indent=2))
