"""Symbolic arbitrary odd-run return and complementary-branch first tests."""
from paths import OUT, ASSETS
import json
from fractions import Fraction as F
from pathlib import Path
from core import affine, counts, inverse, step
from heads import heads, decode, forward_rational

def formula_test(k):
    g = 'p' + 'o' * k + 'p'
    h = 'opu' + 'o' * (k - 1) + 'u'
    sg, cg = affine(g)
    sh, ch = affine(h)
    if not sg / sh == F(4, 9):
        raise RuntimeError('sg / sh == F(4, 9)')
    if not forward_rational(g, -2) == forward_rational(h, -2):
        raise RuntimeError('forward_rational(g, -2) == forward_rational(h, -2)')
    return (g, h)
literal = []
for k in range(1, 129):
    g, h = formula_test(k)
    for r in (1, 2, 7):
        a, b = counts(g)
        sg, cg = affine(g)
        xres = (-int(cg * 2 ** b) * pow(3 ** a, -1, 2 ** b) - 1) % 2 ** b
        q = (xres + 3) * pow(9 ** r, -1, 2 ** b) % 2 ** b or 2 ** b
        for q0 in (q, q + 2 ** b):
            n = q0 * 8 ** r - 3
            x = q0 * 9 ** r - 3
            for ch in g:
                x, l = step(x)
                if not l == ch:
                    raise RuntimeError('l == ch')
            H = 'U' + 'V' * (k - 1) + 'UPV' + 'UV' * (r - 1)
            m = inverse(x, H)
            if not (m == q0 * 8 ** r // 2 - 3 and 0 <= m < n):
                raise RuntimeError('m == q0 * 8 ** r // 2 - 3 and 0 <= m < n')
            y = m
            for _ in H:
                y, _ = step(y)
            if not y == x:
                raise RuntimeError('y == x')
            literal.append(dict(k=k, r=r, q=q0, n=n, m=m))
cheap = []
equal = []
for k in range(1, 2049):
    af = k + 1
    bf = k + 4
    val = (1 << k + 2) - 3 ** (k + 1)
    found = []
    for db in range(3):
        b = bf + db
        for da in range(1, db + 4):
            a = af + da
            ceil = (da + 1) // 2
            ratio = F(2) ** (db - 3 * ceil) * F(3) ** (2 * ceil - da)
            if ratio >= 1:
                continue
            D = (val << db) + 2 * 3 ** a
            h = decode(a, b, D)
            if h is not None:
                found.append(dict(da=da, db=db, h=h, ratio=str(ratio)))
    if found:
        cheap.append(dict(k=k, heads=found))
out = dict(symbolic_k_range=[1, 128], literal_replays=len(literal), literal_sample=literal[:6], complement_k_range=[1, 2048], complementary_paying_heads=cheap)
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print(json.dumps({k: v for k, v in out.items() if k != 'literal_sample'}, indent=1))
