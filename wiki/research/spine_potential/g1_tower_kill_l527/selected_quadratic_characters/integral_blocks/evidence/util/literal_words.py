"""First tests: cheap complete deposit transport versus native cap repair.

The dense-middle family has a proof of infinite H1 in the owning mathematical proof. This script
checks finite prefixes, exact prices and valuations only. It does not assert
that their finite ordinary realizer follows the infinite formal extension.
"""
from .common import need, ASSETS, OUTPUT
import json
import math
from pathlib import Path
from .lattice import Source, RHO, I_value, conv, lg, lll, normal_basis, v2, wnorm

def translate(A, c, B):
    n = max((len(p) for p in A)) + 2 * B
    out = [[0] * n for _ in range(3)]
    for j, p in enumerate(A):
        for a, x in enumerate(p):
            out[j][a] += x
    for a, x in enumerate(A[1]):
        out[0][a + B] -= c * x
    for a, x in enumerate(A[2]):
        out[1][a + B] -= 2 * c * x
        out[0][a + 2 * B] += c * c * x
    return out

def cap_control():
    old = Source([1, 0, 6] + [0] * 12, None)
    new = Source([1, 0, 6, 8] + [0] * 11, None)
    A = [[-1, 0, -6], [1, 0, 0], [0, 0, 0]]
    S = translate(A, 8, 3)
    need(old.series(A, 10) == new.series(S, 10), 'old.series(A, 10) == new.series(S, 10)')
    need(wnorm(A) * 3 == 14, 'wnorm(A) * 3 == 14')
    need(wnorm(S) * 27 == 190, 'wnorm(S) * 27 == 190')
    for row in normal_basis(new, 3):
        need((row[1][0] + 2 * row[2][0]) % 3 == 0, '(row[1][0] + 2 * row[2][0]) % 3 == 0')
    scale = [[-3, 2, -18], [3, 0, 0], [0, -2, 0]]
    mix = [[-2, 2, -18], [1, 0, 0], [1, -2, 0]]
    fresh = [[0, 1, 0], [0, -2, 0], [0, 1, 0]]
    for p in [scale, mix, fresh]:
        need(not any(new.series(p, 4)), 'not any(new.series(p, 4))')
    need(wnorm(scale) * 3 == 50, 'wnorm(scale) * 3 == 50')
    need(wnorm(mix) * 3 == 44, 'wnorm(mix) * 3 == 44')
    need(wnorm(fresh) * 3 == 8, 'wnorm(fresh) * 3 == 8')
    print('cap control: transport 190/27; head (1,0) absent; scaled-head cost 50/3; mixed-head 44/3; fresh z(X-1)^2 cost 8/3')

def make_word(nodd, style):
    word = []
    odd = 0
    j = 1
    pair = 0
    while odd < nodd:
        word += [1] * (5 * j) + [0]
        for _ in range(j):
            bit = pair.bit_count() % 2
            rs = [2, 2] if style == 'periodic' else [1, 3] if not bit else [3, 1]
            for r in rs:
                word += [1] + [0] * r
            pair += 1
        odd += 7 * j
        j += 1
    return word

def literal(word):
    n = sum(word) + 1
    c = [0] * n
    E = O = 0
    for bit in word:
        if bit:
            O += 1
        else:
            c[O] += 2 ** E
            E += 1
    return c

def realize(word):
    b = O = 0
    for t, bit in enumerate(word):
        if bit:
            b = 3 * b + 2 ** t
            O += 1
    mod = 2 ** len(word)
    x = -b * pow(3 ** O, -1, mod) % mod
    x = x or mod
    y = x
    for bit in word:
        need(y % 2 == bit, 'y % 2 == bit')
        y = (3 * y + 1) // 2 if bit else y // 2
    return x

def main():
    cap_control()
    output = []
    for style in ['periodic', 'thue_morse']:
        word = make_word(110, style)
        c = literal(word)
        C = realize(word) + 1
        src = Source(c, C)
        print('dense H1 control', style, 'prefix letters', len(word), 'Cbits', C.bit_length(), flush=True)
        for m in [24, 32, 40, 48]:
            basis = lll(normal_basis(src, m), m)
            g = math.gcd(*(I_value(A, C, m) for A in basis))
            V = v2(g)
            need(V < len(word) - 3, 'V < len(word) - 3')
            selected = [A for A in basis if v2(I_value(A, C, m)) < len(word) - 3]
            row = dict(style=style, m=m, rank=len(basis), V=V, max_LLL_log2=lg(max((wnorm(A) for A in basis))), escape_upper_log2=lg(min((wnorm(A) for A in selected))))
            row['room_lower'] = V - (m - 1) * math.log2(3) - row['max_LLL_log2']
            output.append(row)
            print(json.dumps(row), flush=True)
    (OUTPUT / 'literal_words.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()
