"""Deterministic height checks; see the evidence index for scope."""
from checks import require
import itertools
import json
import math
from pathlib import Path
import random
import flint
from recurrences import bm
from rigidity import binary_prefix, source_replay, X
BASE = Path(__file__).resolve().parents[1] / 'output'

def primitive_forward(C):
    den = math.lcm(*(v.denominator for v in C))
    c = [int(den * v) for v in C[::-1]]
    g = math.gcd(*c)
    return [v // g for v in c]

def check(bits, determinants=False):
    B = len(bits)
    h, C = bm(bits)
    if not h or B < 2 * h:
        return None
    c = primitive_forward(C)
    H = sum(map(abs, c))
    M = B - h + 1
    m = M - h
    V = flint.fmpz_mat([bits[i:i + M] for i in range(h)])
    require(V.rank() == h, 'height: V.rank() == h')
    require(H ** (2 * m) <= 2 ** (2 * h * m) * M ** h, 'height: H ** (2 * m) <= 2 ** (2 * h * m) * M ** h')
    ans = dict(B=B, h=h, H=H, M=M, m=m)
    if determinants:
        T = flint.fmpz_mat([[c[k - j] if j <= k <= j + h else 0 for k in range(M)] for j in range(m)])
        require(T * V.transpose() == flint.fmpz_mat(m, h), 'height: T * V.transpose() == flint.fmpz_mat(m, h)')
        dt = int((T * T.transpose()).det())
        dv = int((V * V.transpose()).det())
        require(dv >= dt > 0 and dv % dt == 0, 'height: dv >= dt > 0 and dv % dt == 0')
        sq = math.isqrt(dv // dt)
        require(sq * sq == dv // dt, 'height: sq * sq == dv // dt')
        ans.update(toeplitz_gram=dt, shift_gram=dv, index=sq)
    return ans

def exhaustive():
    out = []
    for B in range(2, 13):
        tested = 0
        mx = None
        for bits in itertools.product((0, 1), repeat=B):
            a = check(bits, determinants=B <= 8)
            if a is None:
                continue
            tested += 1
            gap = a['h'] + a['h'] * math.log2(a['M']) / (2 * a['m']) - math.log2(a['H'])
            if mx is None or gap < mx[0]:
                mx = (gap, a)
        row = dict(B=B, tested=tested, smallest_margin=mx)
        out.append(row)
        print('EXHAUSTIVE', row, flush=True)
    return out

def structured():
    rng = random.Random(10902)
    out = []
    for B in (24, 48, 96, 192):
        for _ in range(4):
            s = [rng.randrange(2) for n in range(B)]
            a = check(s, True)
            if a:
                out.append(dict(kind='random', **a))
        s = [n.bit_count() % 2 for n in range(B)]
        a = check(s, True)
        if a:
            out.append(dict(kind='thue', **a))
    for a, b in ((8, 9), (31, 37)):
        bits, _, _, _ = binary_prefix(flint.fmpz_poly([1]), (1 - X ** a) * (1 - X ** b), a * b)
        out.append(dict(kind='semigroup', **check(bits, False)))
    out.append(dict(kind='noncyclotomic', **check([int(v) for v in '010001001010110'], True)))
    print('STRUCTURED', out, flush=True)
    return out

def source_branch():
    out = []
    for word in ('1', '01', '001', '0001011', '0010110110011'):
        bits = [int(word[i % len(word)]) for i in range(10 * len(word))]
        h, C = bm(bits)
        c = primitive_forward(C)
        H = sum(map(abs, c))
        B = len(bits)
        J = B - h
        require(B >= 10 * h, 'height: B >= 10 * h')
        require(243 ** J > H * 128 ** (h + J), 'height: 243 ** J > H * 128 ** (h + J)')
        a = source_replay(bits, c)
        out.append(dict(word=word, **a))
    require(243 ** 144 > 128 ** 144 * 256 ** 16 * 10, 'height: 243 ** 144 > 128 ** 144 * 256 ** 16 * 10')
    for h in range(1, 1001):
        require(9 * h + 1 <= 10 ** h, 'height: 9 * h + 1 <= 10 ** h')
    print('SOURCES', [{k: v for k, v in a.items() if k not in ('t0', 'root', 'N', 'content')} for a in out], flush=True)
    return out

def frozen_gates():
    words = ('001', '111100000010110001', ''.join((str(i.bit_count() % 2) for i in range(40))))
    orders = [bm([int(c) for c in s])[0] for s in words]
    require(orders == [3, 9, 20], 'height: orders == [3, 9, 20]')
    require(all((len(s) < 10 * h for s, h in zip(words, orders))), 'height: all((len(s) < 10 * h for s, h in zip(words, orders)))')
    return [dict(bits=s, B=len(s), h=h, MH_source_hypothesis=False) for s, h in zip(words, orders)]
