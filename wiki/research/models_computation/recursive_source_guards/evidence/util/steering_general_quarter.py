"""Re-derive the general original quarter-merger, independent of pure powers."""
import json
from fractions import Fraction as F
from pathlib import Path
from util.steering_core import ti
from util.steering_core import SW, CW, v3, rho
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
a, c, h = (1, -1, 1)
rows = []
for t, p in enumerate(map(int, SW)):
    if p:
        s = v3(c + h)
        rows.append(dict(t=t, alpha=str(F(a, h) * F(2, 3) ** s), beta=str(F(c + h, h) * F(2, 3) ** s)))
        a, c = (3 * a, 3 * c + h)
    h *= 2
s = v3(c + h)
rows.append(dict(t=15, alpha=str(F(a, h) * F(2, 3) ** s), beta=str(F(c + h, h) * F(2, 3) ** s)))
if not min((F(r['alpha']) for r in rows)) == F(81, 16384):
    raise ArithmeticError("min((F(r['alpha']) for r in rows)) == F(81, 16384)")
if not all((F(r['beta']) > 0 for r in rows)):
    raise ArithmeticError("all((F(r['beta']) > 0 for r in rows))")
if not 3 ** 18 > 2 ** 28:
    raise ArithmeticError('3 ** 18 > 2 ** 28')
tests = []
for i in (14, 15, 21, 40):
    w0 = 37811 * pow(3 ** i, -1, 65536) % 65536
    for lift in range(3):
        w = w0 + 65536 * lift
        if w % 3 == 0:
            continue
        R = (1 << i) * w
        n, p = (R - 1, (1 << i - 2) * w - 1)
        if not (rho(n) == R and rho(p) == R // 4):
            raise ArithmeticError('rho(n) == R and rho(p) == R // 4')
        x, y = (n, p)
        for _ in range(i):
            if not (x & 1 and rho(x) == R):
                raise ArithmeticError('x & 1 and rho(x) == R')
            x = ti(x)
        for _ in range(i - 2):
            if not y & 1:
                raise ArithmeticError('y & 1')
            y = ti(y)
        U = 3 ** i * w
        if not (x == U - 1 and y == U // 9 - 1):
            raise ArithmeticError('x == U - 1 and y == U // 9 - 1')
        for ps, pc in zip(SW, CW):
            if not (x % 2 == int(ps) and y % 2 == int(pc)):
                raise ArithmeticError('x % 2 == int(ps) and y % 2 == int(pc)')
            if not rho(x) > R:
                raise ArithmeticError('rho(x) > R')
            x, y = (ti(x), ti(y))
        if not (x == y and x & 1 and (rho(x) > R)):
            raise ArithmeticError('x == y and x & 1 and (rho(x) > R)')
        tests.append(dict(i=i, w=w, rank=R, source_clock=i + 15, companion_clock=i + 13))
out = {'guard': dict(i_min=14, U_modulus=65536, U_residue=37811), 'price_rows': rows, 'tests': tests}
print(json.dumps(out), flush=True)
(HERE / 'general_quarter.json').write_text(json.dumps(out, indent=2) + '\n')
