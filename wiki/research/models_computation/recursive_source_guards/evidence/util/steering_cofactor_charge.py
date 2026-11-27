"""First test of a ternary-free displacement rank across actual exits."""
import json
from pathlib import Path
from util.steering_core import ti
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
CENTERS = (-1, -5, -7, -10, -17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34)

def v3(n):
    if not n:
        raise ArithmeticError('n')
    s = 0
    while n % 3 == 0:
        n //= 3
        s += 1
    return s

def cofactor(n):
    return n // 3 ** v3(n)
table = [(c, 29 + 2 * c, v3(abs(29 + 2 * c))) for c in CENTERS]
if not max((s for c, b, s in table)) == 5:
    raise ArithmeticError('max((s for c, b, s in table)) == 5')
out = {'exit_constants': table, 'tests': []}
for r in (8, 20, 80, 160):
    for q in (1, 5, 7, 101):
        x = 3 ** r * q - 10
        y = ti(x)
        before = min((cofactor(x - c) for c in CENTERS))
        after = min((cofactor(y - c) for c in CENTERS))
        if not (before == q and after > q):
            raise ArithmeticError('before == q and after > q')
        if not all((v3(y - c) == v3(abs(29 + 2 * c)) for c in CENTERS)):
            raise ArithmeticError('all((v3(y - c) == v3(abs(29 + 2 * c)) for c in CENTERS))')
        out['tests'].append(dict(r=r, q=q, before=before, after=after))
print('fixed integer shadow centers: max exit valuation 5; all 16 exact tests increase the minimum cofactor', flush=True)
(HERE / 'cofactor_charge.json').write_text(json.dumps(out, indent=2) + '\n')
