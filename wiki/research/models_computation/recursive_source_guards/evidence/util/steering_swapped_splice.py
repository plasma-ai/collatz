"""Exact native and affine checks of the orientation-changing clause."""
from fractions import Fraction as F
import json
from pathlib import Path
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')

def require(ok, message):
    if not ok:
        raise ArithmeticError(message)

def wm(word):
    a, c, h = (1, 0, 1)
    for ch in word:
        if ch == 'O':
            a, c = (3 * a, 3 * c + h)
        h *= 2
    return (a, c, h)

def play(word, x):
    path = [x]
    for ch in word:
        require(x & 1 == (ch == 'O'), 'native word')
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        path.append(x)
    return path

def word_residue(word):
    r, a, c, h = (0, 1, 0, 1)
    for ch in word:
        require((a * r + c) % h == 0, 'residue integrality')
        if (a * r + c) // h & 1 != (ch == 'O'):
            r += h
        if ch == 'O':
            a, c = (3 * a, 3 * c + h)
        h *= 2
    return (r, h)

def v3(x):
    require(x != 0, 'nonzero valuation argument')
    v = 0
    while not x % 3:
        x //= 3
        v += 1
    return v
A = 'EEEEEEOOOOOEOEOOE'
B = 'EOOOOOOOOOOEOEEEO'
W = 'EOEOOEEEEEEOOOOOEOEOOEEOEEOEOOOEE'
V = 'EOEEOEOOOOOOOOOOEOEEEOOEEOEEEEOEO'
require(len(A) == len(B) == 17 and len(W) == len(V) == 33, 'word lengths')
require(W[:22] == 'EOEOO' + A and V[:22] == 'EOEEO' + B, 'word composition')
a, c, h = wm(A)
b, d, j = wm(B)
require(j == h and b == 81 * a and (d == 3 * c - 30 * a - h), 'known endpoint is upper')
for z in (38910, 38910 + 2 ** 17, 38910 + 5 * 2 ** 17):
    sx = play(A, 27 * z - 10)[-1]
    cy = play(B, z)[-1]
    require(cy == 3 * sx - 1, 'orientation change')
wa, wc, wh = wm(W)
va, vc, vh = wm(V)
require(wh == vh and va == 9 * wa and (wc - wa == vc - va), 'equal head maps')
shift = wc - wa
require(shift == 11399970445, 'shared shifted carry')
r, mod = word_residue(W)
U_res = (r + 1) % mod
require(U_res == 5709692851 % 2 ** 33, 'weak original U guard')
for t in (0, 1, 5):
    U = 5709692851 + 2 ** 34 * (-5709692851 * pow(2 ** 34, -1, 9) % 9 + 9 * t)
    require(U % 9 == 0, 'quarter head integer')
    xs, ys = (play(W, U - 1), play(V, U // 9 - 1))
    require(xs[-1] == ys[-1] and xs[-1] & 1, 'strong odd-endpoint merger')
bits = 34
mod = 2 ** bits
target = 5709692851
k = 1
cur = 3
g = pow(3, 2, mod)
require(target % 8 == 3, 'odd exponent coset')
for i in range(bits - 3):
    if cur - target >> i + 3 & 1:
        k += 2 ** (i + 1)
        cur = cur * g % mod
    g = g * g % mod
require(cur == target and k == 8059355861 % 2 ** 32, 'exponent lift')
period = 2 ** 32
classes = sorted((k + period * t for t in range(9) if (k + period * t) % 18 in (5, 11)))
require(classes == [8059355861, 33829159637], 'ordinary original k guards')
rows = []
for t in range(1, len(W) + 1):
    aa, cc, hh = wm(W[:t])
    inc = cc - aa + hh
    odd = W[t] == 'O' if t < len(W) else True
    if odd:
        require(inc > 0, 'positive odd-checkpoint carry')
        v = v3(inc)
        alpha = F(aa, hh) * F(2, 3) ** v
        beta = F(inc, hh) * F(2, 3) ** v
        rows.append(dict(t=t, odd_count=W[:t].count('O'), increment=inc, valuation=v, alpha=str(alpha), beta=str(beta)))
alpha_min = min((F(row['alpha']) for row in rows))
i_min = 2
while alpha_min * F(3, 2) ** i_min <= 1:
    i_min += 1
require(i_min > max((row['valuation'] for row in rows)), 'valuation stability')
out = dict(A=A, B=B, W=W, V=V, known_upper_tail=V[22:], target_tail=W[22:], lengths=[17, 33], source_map=wm(W), companion_map=wm(V), shifted_carry=shift, weak_U_guard=[U_res, 2 ** 33], strong_U_guard=[target, 2 ** 34], k_classes=classes, k_modulus=9 * 2 ** 32, rank_rows=rows, min_alpha=str(alpha_min), canonical_i_threshold=i_min)
(HERE / 'swapped_splice.json').write_text(json.dumps(out, indent=2) + '\n')
print(f'Swapped splice: exact33-letter native merger, k classes {classes}, general canonical forward-rank threshold i>={i_min}.')
print(f'Known-upper tail {V[22:]}; target tail {W[22:]}; minimum rank coefficient {alpha_min}.')
