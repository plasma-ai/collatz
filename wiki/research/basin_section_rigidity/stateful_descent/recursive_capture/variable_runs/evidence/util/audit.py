"""Adversarial scope fixtures and independent arithmetic replay."""
from paths import OUT, ASSETS
import json
from fractions import Fraction as F
from pathlib import Path
from core import step, inverse, counts
from heads import heads, forward_rational
g = 'opooop'
G = 'UVVP'
z = forward_rational(g, -2)
if not z == -F(11, 64):
    raise RuntimeError('z == -F(11, 64)')
if not not heads(z, 0):
    raise RuntimeError('not heads(z, 0)')
replays = []
for r in (1, 9, 17, 33, 65):
    n = 12 * 8 ** r - 3
    x = n
    for _ in range(2 * r):
        x, ch = step(x)
    if not (x == 12 * 9 ** r - 3 and x % 256 == 105):
        raise RuntimeError('x == 12 * 9 ** r - 3 and x % 256 == 105')
    for l in g:
        x, ch = step(x)
        if not ch == l:
            raise RuntimeError('ch == l')
    m = inverse(x, G + 'UV' * (r + 1))
    if not m == 8 ** (r + 1) - 3 < n:
        raise RuntimeError('m == 8 ** (r + 1) - 3 < n')
    y = m
    for _ in range(len(G) + 2 * (r + 1)):
        y, ch = step(y)
    if not x == y:
        raise RuntimeError('x == y')
    replays.append(dict(r=r, n=n, m=m, merge=x))
for n in range(1, 100000, 2):
    h = (n + 1 & -(n + 1)).bit_length() - 1
    q = n + 1 >> h
    x = n
    for _ in range(h):
        x, ch = step(x)
        if not ch == 'o':
            raise RuntimeError("ch == 'o'")
    if not (x == 3 ** h * q - 1 and q % 2 and (q > 0)):
        raise RuntimeError('x == 3 ** h * q - 1 and q % 2 and (q > 0)')
z = forward_rational('oou', -F(4, 11))
if not z == -F(4, 11):
    raise RuntimeError('z == -F(4, 11)')
out = dict(non_absorbed_cycle_supplier=dict(g=g, G=G, companion=str(-F(11, 64)), ratio='2/3', replays=replays), odd_negative_shadow_checks=50000, rational_packet=dict(word='oou', w_center='-4/11', x_center='-15/11'))
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=1))
