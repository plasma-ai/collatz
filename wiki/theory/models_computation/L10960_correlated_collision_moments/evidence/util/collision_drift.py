"""First test of exact-matrix collision fibres and inverse-lift drift.
The triangular representation retains 1, #0, #01; its full matrix also
retains #1. The equal matrices for 0110 and 1001 have identical #0,#1,#01.
"""
from pathlib import Path
from fractions import Fraction as F
import json
D = Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def sig(w):
    a = b = c = 0
    for ch in w:
        if ch == '0':
            a += 1
        else:
            b += 1
            c += a
    return (a, b, c)

def c01(n):
    return sig(bin(n)[2:][::-1])[2]
a, b = ('0110', '1001')
if not sig(a) == sig(b) == (2, 2, 2):
    raise ValueError('Exact obligation failed: sig(a) == sig(b) == (2, 2, 2)')
records = []
for t in [4, 6, 8, 10, 12, 14, 16]:
    base = 3 + 24 * (16 ** t - 1) // 15 + 2 ** (4 * t + 2)
    choices = [0]
    for j in range(t):
        choices += [x + 12 * 16 ** j for x in choices]
    target_value = c01(base)
    if not target_value == 2 * t * t + 2 * t:
        raise ValueError('Exact obligation failed: target_value == 2 * t * t + 2 * t')
    for e in [2, 3, 4, 5]:
        mod = 3 ** (e + 1)
        wanted = -pow(2, -1, mod) % mod
        values = []
        witness = None
        for add in choices:
            y = base + add
            if y % mod != wanted:
                continue
            if not c01(y) == target_value:
                raise ValueError('Exact obligation failed: c01(y) == target_value')
            u = (2 * y + 1) // 3 ** e
            n = 2 ** e * u - 1
            if not (n > 1 and n % 3 and ((2 * y + 1) % 3 ** e == 0)):
                raise ValueError('Exact obligation failed: n > 1 and n % 3 and ((2 * y + 1) % 3 ** e == 0)')
            x = n
            for i in range(e):
                v = 3 * x + 1
                k = (v & -v).bit_length() - 1
                x = v >> k
                if not k == (2 if i == e - 1 else 1):
                    raise ValueError('Exact obligation failed: k == (2 if i == e - 1 else 1)')
            if not x == y:
                raise ValueError('Exact obligation failed: x == y')
            delta = c01(n) - target_value
            values.append(delta)
            if witness is None or delta < witness['drop']:
                witness = {'source': str(n), 'target': str(y), 'drop': delta}
        if values:
            records.append({'t': t, 'e': e, 'accepted': len(values), 'mean_drop': str(F(sum(values), len(values))), 'min_drop': min(values), 'max_drop': max(values), 'witness': witness})
    print('t', t, 'last', records[-4:], flush=True)
linear = []
for k in [1, 2, 5, 20]:
    n = 1 + 2 ** (2 * k)
    m = n + 2 ** (2 * k + 1)
    if not (n % 3 and m % 3):
        raise ValueError('Exact obligation failed: n % 3 and m % 3')
    f = lambda v: 1 + v.bit_length() * int(v.bit_count() % 2 == 0)
    linear.append({'k': k, 'source': str(n), 'one_bit_extension': str(m), 'values': [f(n), f(m)]})
out = {'full_matrix_collision': [a, b], 'collision_signature': sig(a), 'target_formula': '2*t^2+2*t', 'inverse_lift_e': records, 'linear_terminal_countermodel': linear, 'scope': 'first tests only, no universal drift or payer claim'}
(D / 'collision_drift.json').write_text(json.dumps(out, indent=2) + '\n')
