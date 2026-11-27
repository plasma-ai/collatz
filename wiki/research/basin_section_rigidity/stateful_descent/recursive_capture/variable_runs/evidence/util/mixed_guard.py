"""Replay new ternary cylinders and test the mixed finite-cover repair."""
from paths import OUT, ASSETS
import json
import sys
from pathlib import Path
base = OUT
from core import inverse, step

def check(condition, detail):
    if not condition:
        raise RuntimeError(detail)

def crt_two_power_odd(b, D, a, M):
    return b + (1 << D) * ((a - b) * pow(1 << D, -1, M) % M)
families = json.loads((base / 'inverse_price.12.json').read_text())
old = json.loads((base / 'power_exponent_cover_16.json').read_text())
word = 'PUPUU' + 'V' * 9
modulus = 3 ** 12
residue = -635 * pow(1024, -1, modulus) % modulus
h_class = []
for h in range(1, families['period'], 2):
    nmod = (pow(64, pow(2, h - 1, 3 ** 10), modulus) - 3) % modulus
    if nmod == residue:
        h_class.append(h)
check(len(h_class) == 1, ('unique ternary h cylinder', h_class))
a = h_class[0]
replays = []
for t in range(6):
    n = residue + modulus * t
    m = inverse(n, word)
    check(m is not None and 0 <= m < n, ('literal inverse replay', n, m))
    check(531441 * m == 524288 * n - 206321, 'affine formula')
    replays.append(dict(n=n, m=m))
first_mixed = []
for b in old['missing_classes'][:20]:
    h = crt_two_power_odd(b, 14, a, 3 ** 9)
    check(h % 2 == 1 and h % families['period'] == a, 'mixed parity and CRT')
    first_mixed.append(dict(binary_h=b, first_h=h))
orbits = {}
for n in range(61):
    x = n
    path = []
    seen = set()
    while x not in seen and x:
        seen.add(x)
        path.append(x)
        x, _ = step(x)
    path.append(x)
    check(x == 0, ('nonzero finite native cycle', n, path))
    orbits[n] = path
check(all((7 not in p for n, p in orbits.items() if n < 7)), '7 is a reverse minimum')
owners61 = [n for n, p in orbits.items() if n < 61 and 61 in p]
roots = []
period = 2
root = 1
for E in range(3, 33):
    next_period = 2 * 3 ** (E - 3)
    candidates = range(root, next_period, period)
    hits = []
    for h in candidates:
        nmod = (pow(64, pow(2, h - 1, 3 ** (E - 2)), 3 ** E) - 3) % 3 ** E
        if nmod == 7:
            hits.append(h)
    check(len(hits) == 1, ('root lift', E, root, period, hits))
    root = hits[0]
    period = next_period
    h = crt_two_power_odd(1, 14, root, 3 ** (E - 3))
    if h == 0:
        h += (1 << 14) * 3 ** (E - 3)
    check(h % (1 << 14) == 1, 'binary hole')
    check((pow(64, pow(2, h - 1, 3 ** (E - 2)), 3 ** E) - 3) % 3 ** E == 7, ('ternary obstruction', E, h))
    roots.append(dict(E=E, h_root=root, period=period, mixed_h=h))
out = dict(word=word, n_residue=residue, n_modulus=modulus, h_class=a, h_period=families['period'], literal_replays=replays, new_binary_intersections=first_mixed, completed_orbits_below_7={str(n): p for n, p in orbits.items() if n < 7}, owners_of_61_below_61=owners61, obstruction_lifts=roots, complete_inverse_coverage=False)
(base / 'mixed_guard.json').write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k not in ('obstruction_lifts', 'completed_orbits_below_7')}, indent=1))
print('last obstruction lift', roots[-1])
