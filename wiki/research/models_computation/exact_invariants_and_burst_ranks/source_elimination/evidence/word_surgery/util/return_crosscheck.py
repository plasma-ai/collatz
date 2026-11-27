"""Second implementation of exact seed/return/exit induction checks; no occurrence assertion."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
from pathlib import Path
ROOT = OUT
P, PQ = ('EOEEEO', 'EOEOOE')
H = ['EEOOOOOOOOOOEEEOOOEOEE', 'EEOOOOOOOOOEEOOEOOEOEE']
D = ['OOOOOOOOOOOOEOEEEEEEEO', 'OOOOOOOOOOOEOOEEEEEEEO']
F, G = ('OEEOEEEEOEO', 'EOEEOEOOOEE')
B = [6867833, 6886265]
GUARD = [2469887, 4007935]
N, a = (2 ** 22, 3 ** 14)

def affine(word, sign=1):
    aa, bb = (1, 0)
    for j, ch in enumerate(word):
        if ch == 'O':
            aa *= 3
            bb = 3 * bb + sign * 2 ** j
    return (aa, bb, 2 ** len(word))

def replay(n, word, sign=1):
    states = [n]
    for ch in word:
        if not (n % 2 == 0) == (ch == 'E'):
            raise AssertionError((n, ch, word, sign))
        n = n // 2 if ch == 'E' else (3 * n + sign) // 2
        if not n > 0:
            raise AssertionError
        states.append(n)
    return states
if not affine(P) == (9, 38, 64):
    raise AssertionError
if not affine(PQ) == (27, 58, 64):
    raise AssertionError
for e in (0, 1):
    ad, bd, nd = affine(D[e])
    ah, bh, nh = affine(H[e])
    if not (ad == ah == a and nd == nh == N):
        raise AssertionError
    if not (bd == B[e] and bh - a == 3 * bd - N):
        raise AssertionError
    if not -bd * pow(ad, -1, N) % N == GUARD[e]:
        raise AssertionError
if not affine(F) == (81, 1891, 2048):
    raise AssertionError
if not affine(G) == (243, 1810, 2048):
    raise AssertionError
if not -1810 * pow(243, -1, 2048) % 2048 == 1754:
    raise AssertionError
codes = [(), (0,), (1,), (0, 1), (1, 0), (0, 0, 1, 1, 0, 1)]
checks = []
for code in codes:
    W = P + ''.join((H[e] for e in code)) + F
    V = PQ + ''.join((D[e] for e in code)) + G
    aw, bw, nn = affine(W)
    av, bv, nv = affine(V)
    if not (nv == nn and av == 9 * aw and (bw - aw == bv - av)):
        raise AssertionError
    guard = -(bw - aw) * pow(aw, -1, nn) % nn
    if not code:
        if not (guard, nn) == (81099, 2 ** 17):
            raise AssertionError
    fixtures = []
    for i in (3, 40):
        w = guard * pow(3 ** i, -1, nn) % nn
        if w % 3 == 0:
            w += nn
        U, R = (3 ** i * w, 2 ** i * w)
        up, low = (replay(U - 1, W), replay(U // 9 - 1, V))
        if not up[-1] == low[-1]:
            raise AssertionError
        if not replay(R // 4 - 1, 'O' * (i - 2) + V)[-1] == up[-1]:
            raise AssertionError
        m = (3 * U + 31) // 64
        if not 3 * U + 31 == 64 * m:
            raise AssertionError
        if not (up[6] == 3 * m - 1 and low[6] == m):
            raise AssertionError
        for j, e in enumerate(code, 1):
            if not m % N == GUARD[e]:
                raise AssertionError
            m = (a * m + B[e]) // N
            if not (up[6 + 22 * j] == 3 * m - 1 and low[6 + 22 * j] == m):
                raise AssertionError
        if not m % 2048 == 1754:
            raise AssertionError
        if not up[-1] == (243 * m + 1810) // 2048:
            raise AssertionError
        fixtures.append({'i': i, 'w': w, 'R': R, 'Q': R // 4, 'meeting': up[-1], 'exit_driver': m})
    i = 14
    nw = -guard * pow(3 ** i, -1, nn) % nn
    if nw % 3 == 0:
        nw += nn
    nu, nr = (3 ** i * nw, 2 ** i * nw)
    up, low = (replay(nu + 1, W, -1), replay(nu // 9 + 1, V, -1))
    if not up[-1] == low[-1]:
        raise AssertionError
    m = (3 * nu - 31) // 64
    if not (up[6] == 3 * m + 1 and low[6] == m):
        raise AssertionError
    for j, e in enumerate(code, 1):
        if not m % N == -GUARD[e] % N:
            raise AssertionError
        m = (a * m - B[e]) // N
        if not (up[6 + 22 * j] == 3 * m + 1 and low[6 + 22 * j] == m):
            raise AssertionError
    if not m % 2048 == 294:
        raise AssertionError
    if not up[-1] == (243 * m - 1810) // 2048:
        raise AssertionError
    checks.append({'code': list(code), 'length': len(W), 'original': W, 'incoming': V, 'U_guard': guard, 'modulus': nn, 'D_shift': bw - aw, 'fixtures': fixtures, 'minus_control': {'i': i, 'w': nw, 'R': nr, 'Q': nr // 4, 'meeting': up[-1]}})
result = {'seed': [P, PQ], 'return_upper': H, 'return_driver': D, 'exit': [F, G], 'exit_guard_plus': [1754, 2048], 'exit_guard_minus': [294, 2048], 'code_checks': checks, 'scope': 'Conditional finite-code payment; no universal exit occurrence.'}
(ROOT / 'return_crosscheck.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
