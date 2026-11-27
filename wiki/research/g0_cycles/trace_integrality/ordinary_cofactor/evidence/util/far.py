"""First tests of the all-height binary-exponent and inversion reductions."""
import json
from pathlib import Path
P = Path(__file__).resolve().parents[1] / 'output'
x = 27
xs = []
es = []
while x != 1:
    xs.append(x)
    z = 3 * x + 1
    e = (z & -z).bit_length() - 1
    es.append(e)
    x = z >> e
xs.append(1)
M = max(xs)
h = [(M // x).bit_length() - 1 for x in xs]
z = [x << a for x, a in zip(xs, h)]
v = [e + h[i] - h[i + 1] for i, e in enumerate(es)]
if not all((a in (1, 2) for a in v)):
    raise ArithmeticError('Failed obligation: all((a in (1, 2) for a in v))')
N = [3 * w + (1 << r) for w, r in zip(z, h)]
inversions = []
for i in range(len(xs)):
    for j in range(len(xs)):
        if z[i] < z[j] and N[i] > N[j]:
            H = h[i] - h[j]
            d = z[j] - z[i] >> h[j]
            if not (H >= 3 and d % 2 == 1 and (3 * d < 2 ** H - 1)):
                raise ArithmeticError('Failed obligation: H >= 3 and d % 2 == 1 and (3 * d < 2 ** H - 1)')
            if not xs[j] == 2 ** H * xs[i] + d:
                raise ArithmeticError('Failed obligation: xs[j] == 2 ** H * xs[i] + d')
            inversions.append(dict(x=xs[i], y=xs[j], heights=[h[i], h[j]], lifts=[z[i], z[j]], H=H, d=d, numerators=[N[i], N[j]]))
if not any((r['x'] == 5 and r['y'] == 161 for r in inversions)):
    raise ArithmeticError("Failed obligation: any((r['x'] == 5 and r['y'] == 161 for r in inversions))")
b = 31
x = 13
cx = []
ce = []
while not cx or x != cx[0]:
    cx.append(x)
    q = 3 * x + b
    a = (q & -q).bit_length() - 1
    ce.append(a)
    x = q >> a
MM = max(cx)
hh = [(MM // x).bit_length() - 1 for x in cx]
vv = [a + hh[i] - hh[(i + 1) % len(cx)] for i, a in enumerate(ce)]
if not (len(cx) == 12 and 3 in vv):
    raise ArithmeticError('Failed obligation: len(cx) == 12 and 3 in vv')
out = dict(ordinary_trajectory_start=27, maximum=M, states=xs, canonical_exponents=v, inversions=inversions, far_control=dict(b=b, states=cx, exponents=ce, heights=hh, canonical_exponents=vv))
(P / 'far.json').write_text(json.dumps(out, indent=2) + '\n')
print('ordinary path inversions', len(inversions))
print([r for r in inversions if r['x'] == 5 and r['y'] == 161])
print('far control', out['far_control'])
