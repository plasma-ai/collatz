"""Check every sampled affine valuation by direct parity-prefix composition."""
from local_checks import require
import json
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent.parent / 'output'

def prefix_source(name, length):
    seed = 0
    state = 0
    odd_slope = 1
    t = 0
    j = 0
    d = 4
    while t < length:
        for b in [1] * d + [0]:
            if t == length:
                break
            if state & 1 != b:
                seed += 1 << t
                state += odd_slope
            require(state & 1 == b, 'state & 1 == b')
            if b:
                state = (3 * state + 1) // 2
                odd_slope *= 3
            else:
                state //= 2
            t += 1
        d += 1 + (j.bit_count() & 1 if name == 'tm' else j & 1)
        j += 1
    return seed
rows = json.loads((HERE / 'repairs.json').read_text())['pade']
rows += json.loads((HERE / 'scalar_pade.json').read_text())
for row in rows:
    name = row.get('name', 'period2')
    nu = row.get('precision', row.get('v2'))
    a, b = map(int, row['pair'])
    require(gcd(a, b) == 1, 'gcd(a, b) == 1')
    seed = prefix_source(name, nu + 1)
    require((a * seed + b) % (1 << nu + 1) == 1 << nu, '(a * seed + b) % (1 << nu + 1) == 1 << nu')
    require((abs(a) + abs(b)).bit_length() == row['height_bits'], "(abs(a) + abs(b)).bit_length() == row['height_bits']")
print('Direct finite-prefix verification passed for', len(rows), 'primitive forms.')
