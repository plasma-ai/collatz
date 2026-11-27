"""Convention and one paid first tests for the two additionally directed languages."""
from shared import OUTPUT, need
import json
import sys
from itertools import product
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, block, form, record

def affine(word):
    a, c = (1, 0)
    for j, ch in enumerate(word):
        if ch == '1':
            a, c = (3 * a, 3 * c + 2 ** j)
    return (a, c)

def first_test(words, K):
    L = len(words[0])
    P = 3 ** words[0].count('1')
    Q = 2 ** L
    deposits = [affine(w)[1] for w in words]
    need(all((affine(w)[0] == P and len(w) == L for w in words)), 'all((affine(w)[0] == P and len(w) == L for w in words))')
    best = None
    for code in product((0, 1), repeat=K):
        C = sum((deposits[e] * P ** (K - 1 - i) * Q ** i for i, e in enumerate(code)))
        n = -C * pow(P ** K, -1, Q ** K) % Q ** K
        if n > 0 and (best is None or n < best[0]):
            best = (n, code)
    n, code = best
    z = n + 1
    x = n
    for symbol in code:
        got = ''
        for _ in range(L):
            got += str(x % 2)
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        need(got == words[symbol], 'got == words[symbol]')
    chosen = None
    for i in range(K - 1, -1, -1):
        T = L * i
        pref = pairs(z, T + 20)
        a, Et, y = pref[T]
        e, b, t, k1, k, w = block(y)
        if e >= 2 and k1 == 1:
            chosen = (T, pref, e, b, t, a, y)
            break
    need(chosen is not None, 'chosen is not None')
    T, pref, e, b, t, a, y = chosen
    seed = [0] * (e + 2)
    seed[0] = 1 + b * t
    seed[e + 1] = -t
    circuit = [0] * len(seed)
    circuit[e - 2] = 3
    circuit[e - 1] = -1
    pp = pref[T:]
    need(form(seed, pp, 0) == (a, -a * z), 'form(seed, pp, 0) == (a, -a * z)')
    need(form(seed, pp, 1) == (3 * a, -3 * a * z), 'form(seed, pp, 1) == (3 * a, -3 * a * z)')
    need(form(circuit, pp, 0) == form(circuit, pp, 1) == (0, 0), 'form(circuit, pp, 0) == form(circuit, pp, 1) == (0, 0)')
    R, delta = (form(seed, pp, 2), form(circuit, pp, 2))
    floor = T + e
    h = (R[0] * z + R[1]) // 2 ** floor
    M = (delta[0] * z + delta[1]) // 2 ** floor
    need((R[0] * z + R[1]) % 2 ** floor == 0 and M % 2, '(R[0] * z + R[1]) % 2 ** floor == 0 and M % 2')
    determinant = R[0] * M - delta[0] * h
    need(determinant % 2, 'determinant % 2')
    N = max(floor + 8, z.bit_length() + 8)
    near = 2 ** N // z
    p = min((j for j in range(max(1, near - 3), near + 5) if j % 2), key=lambda j: abs(j) + abs(2 ** N - z * j))
    target = (p, 2 ** N - z * p)
    outvalue = 2 ** (N - floor)
    s = M * p - delta[0] * outvalue
    v = R[0] * outvalue - h * p
    c = [s * x + v * y for x, y in zip(seed, circuit)]
    fs = [form(c, pp, j) for j in range(3)]
    need(s % 2 and all((A % 2 for A, B in fs)), 's % 2 and all((A % 2 for A, B in fs))')
    need(all((A * z + B == 0 for A, B in fs[:2])), 'all((A * z + B == 0 for A, B in fs[:2]))')
    need(fs[2] == tuple((determinant * x for x in target)), 'fs[2] == tuple((determinant * x for x in target))')
    rec = record(z, *fs[2])
    gg = gcd(*c)
    need(gg % 2 and rec['precision'] == N, "gg % 2 and rec['precision'] == N")
    result = dict(words=words, P=P, Q=Q, deposits=deposits, K=K, n=n, z=z, code=''.join(map(str, code)), T=T, e=e, y=y, N=N, target=target, seed=seed, circuit=circuit, row=c, row_gcd=gg, scalar=determinant, full_price=sum(map(abs, c)), reduced_price=sum((abs(x // gg) for x in c)), record=rec)
    print('blocks', words, 'macro', P, Q, 'deposits', deposits, 'finite source', n, 'code', result['code'], 'paid anchor', T, 'precision', N, 'Q', rec['Q'])
    return result

def main():
    result = [first_test(('110', '101'), 10), first_test(('11110111000', '11110110100'), 10)]
    (HERE / 'extra_blocks.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    print('PASS literal deposits and finite native histories; genuine paid two-zero first failures on one fixed source per test; both infinite exclusions OPEN')
if __name__ == '__main__':
    main()
