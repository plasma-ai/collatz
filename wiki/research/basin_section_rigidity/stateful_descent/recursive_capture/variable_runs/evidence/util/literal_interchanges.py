"""Literal CRT and delayed-stem replay of run interchange and its best repair."""
from paths import OUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
from core import affine, counts, inverse, step
from heads import inv_word, forward_rational
rows = []
for B, C, D, s, ratio in (('p', 'opu', 'u', -1, F(1, 2)), ('uoppu', 'up', 'uoouop', -2, F(3, 8)), ('upppppu', 'pou', 'ppooupoop', -3, F(1, 8))):
    for k in (max(1, -s), max(1, -s) + 1, max(1, -s) + 31, 129):
        g = 'p' + 'o' * k + B
        h = C + 'o' * (k + s) + D
        if not forward_rational(g, -2) == forward_rational(h, -2):
            raise RuntimeError('forward_rational(g, -2) == forward_rational(h, -2)')
        ag, bg = counts(g)
        ah, bh = counts(h)
        da = ah - ag
        db = bh - bg
        loss = (da + 1) // 2
        if not F(2) ** (db - 3 * loss) * F(3) ** (2 * loss - da) == ratio:
            raise RuntimeError('F(2) ** (db - 3 * loss) * F(3) ** (2 * loss - da) == ratio')
        sg, cg = affine(g)
        modulus = 2 ** bg
        residue = (-int(cg * modulus) * pow(3 ** ag, -1, modulus) - 1) % modulus
        for r in (max(1, loss), max(1, loss) + 1, 17):
            q2 = (residue + 3) * pow(9 ** r, -1, modulus) % modulus
            q3 = 210 * pow(8 ** r, -1, 243) % 243
            q = q2 + modulus * ((q3 - q2) * pow(modulus, -1, 243) % 243)
            if not q:
                q = modulus * 243
            R = 8 ** r * q
            n = R - 3
            origin = (64 * R - 237) // 81
            if not ((64 * R - 237) % 81 == 0 and origin > 0):
                raise RuntimeError('(64 * R - 237) % 81 == 0 and origin > 0')
            x = origin
            for ch in 'oouu':
                x, l = step(x)
                if not ch == l:
                    raise RuntimeError('ch == l')
            if not x == n:
                raise RuntimeError('x == n')
            for ch in 'ou' * r + g:
                x, l = step(x)
                if not ch == l:
                    raise RuntimeError('ch == l')
            H = inv_word(h) + 'UV' * (r - loss)
            m = inverse(x, H)
            if not (m is not None and m >= 0 and (m < n) and (m < origin)):
                raise RuntimeError('m is not None and m >= 0 and (m < n) and (m < origin)')
            if not m + 3 == ratio * R:
                raise RuntimeError('m + 3 == ratio * R')
            y = m
            for _ in H:
                y, l = step(y)
            if not y == x:
                raise RuntimeError('y == x')
            rows.append(dict(B=B, k=k, r=r, q=q, origin=origin, packet=n, m=m, ratio=str(ratio), g=g, h=h, inverse=H))
r = 32
q = 1
k = 6
n = 8 ** r - 3
g = 'p' + 'o' * k + 'u'
h = 'op' + 'o' * (k + 1) + 'p'
x = 9 ** r - 3
for ch in g:
    x, l = step(x)
    if not ch == l:
        raise RuntimeError('ch == l')
up = inverse(x, inv_word(h) + 'UV' * (r - 1))
if not (up + 3 == F(3, 2) * (n + 3) and up > n):
    raise RuntimeError('up + 3 == F(3, 2) * (n + 3) and up > n')
back = inverse(x, inv_word(g) + 'UV' * r)
if not back == n:
    raise RuntimeError('back == n')
out = dict(literal_replays=len(rows), rows=rows, failed_complementary_rank=dict(r=r, k=k, n=n, up=up, back=back))
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print('literal replays', len(rows), 'failed complementary rank', out['failed_complementary_rank'])
