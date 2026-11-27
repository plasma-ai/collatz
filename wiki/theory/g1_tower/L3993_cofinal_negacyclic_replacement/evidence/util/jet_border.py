"""Exact finite-jet recurrence for the limiting inverse border.

Works modulo 3^12 through m=200; no matrices of size 2^m are built.
"""
from checks import require
from pathlib import Path
import math, json
import numpy as np
from negacyclic_inverse import smith_values
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
maximum = 200
precision = 12
q = 3 ** precision
half = pow(2, -1, q)
T = np.zeros((maximum + 1, maximum + 2), dtype=np.int64)
for k in range(maximum + 1):
    n = k + 1
    for j in range((n + 1) // 2, n + 1):
        T[k, j] = math.comb(j, n - j) * pow(2, 2 * j - n, q) % q
jets = np.zeros(maximum + 2, dtype=np.int64)
jets[0] = 1
low = [1] + [0] * 11
B = 1
out = []
previous = {r['m']: r for r in json.loads((OUTPUT / 'border_selection.json').read_text())}
for m in range(1, maximum + 1):
    S = int(jets[0])
    count = maximum + 2 - m
    choose = 1
    tail = []
    for n in range(1, count + 1):
        choose = choose * (2 * B - n + 1) // n
        tail.append(S * half * choose % q)
    jets = (np.array(tail, dtype=np.int64) - T[:count, :len(jets)] @ jets) % q
    low = [(sum(low[:i // 2 + 1]) - S * half) % q if i < 2 * B else 0 for i in range(12)]
    B *= 2
    if m < 3:
        continue
    S = int(jets[0])
    der = int(jets[1])
    js = [(S - 2 * sum(low[:r + 2])) % q for r in range(3)]
    total = (4 * low[0] - (B + 2) * S + 2 * der) % q
    R = [[low[2 + i + j] for j in range(3)] + [js[i]] for i in range(3)]
    R.append(js + [(total - pow(5, -1, q)) % q])
    piv, ok = smith_values(R, precision)
    loss = piv[-1] if ok else None
    row = dict(m=m, precision=precision, border=R, smith=piv, complete=ok, loss=loss, low_loss=ok and loss < 6)
    if m in previous:
        require(R == previous[m]['border'] and piv == previous[m]['smith'], "R == previous[m]['border'] and piv == previous[m]['smith']")
    uu = 3 ** 6 * pow(2 ** 10, -1, q) % q
    weights = [[(0, 1)], [(1, 1)], [(2, 1), (3, uu)]]

    def coef(n):
        return (1 if n // B % 2 == 0 else -1) * low[n % B]
    jj = [(S - 2 * sum(low[:i + 2])) % q for i in range(4)]
    J = [[sum((c * d * coef(2 + n + l) for n, c in wi for l, d in wj)) % q for wj in weights] + [sum((c * jj[n] for n, c in wi)) % q] for wi in weights]
    J.append([sum((c * jj[n] for n, c in wi)) % q for wi in weights] + [(total - pow(5, -1, q)) % q])
    p2, ok2 = smith_values(J, precision)
    row.update(coupled_border=J, coupled_smith=p2, coupled_complete=ok2, coupled_loss=p2[-1] if ok2 else None, sufficient_certificate=ok2 and 12 * B + 44 + p2[-1] < 20 * B + 7)
    out.append(row)
    if not ok or loss >= 3:
        print('m', m, 'smith', piv, 'loss', loss, 'coupled', p2, flush=True)
(OUTPUT / 'border_jets.json').write_text(json.dumps(out, indent=2))
print('checked', len(out), 'max_loss', max((r['loss'] for r in out if r['complete'])), 'failures', [r['m'] for r in out if not r['low_loss']], 'coupled_failures', [r['m'] for r in out if not r['sufficient_certificate']])
