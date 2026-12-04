"""Full-zero sparse exchange tests and a native factor certificate."""
from .word_arithmetic import *
from .word_geometry import adjacent
from pathlib import Path
import sys, json
sys.dont_write_bytecode = True
from ..cofactor_tests import embedding
from .. import core

def sparse_checks():
    tests = 0
    for p in range(3, 10):
        for k in range(1, p):
            Q, A = (2 ** p, 3 ** k)
            if Q - A <= 1:
                continue
            for ones in combinations(range(p), k):
                w = [0] * p
                for i in ones:
                    w[i] = 1
                if s_(w) != canon(w):
                    continue
                for r in (2, 3, 4):
                    src = tuple(w * r)
                    S = data(src)[1]
                    D = Q ** r - A ** r
                    modulus = gcd(S, D)
                    bound = Q ** ((r + 1) // 2) + A ** ((r + 1) // 2)
                    if modulus <= max(5, bound):
                        continue
                    changes = [i for i in range(len(src)) if src[i] != src[(i + 1) % len(src)]]
                    for j in changes:
                        mid = adjacent(src, j)
                        for l in range(len(src)):
                            if mid[l] == mid[(l + 1) % len(src)]:
                                continue
                            out = adjacent(mid, l)
                            if out == src:
                                continue
                            tests += 1
                            if not data(out)[1] % modulus != 0:
                                raise RuntimeError((src, j, l, r, modulus))
    return tests

def example_certificate():
    source = '0000111111101'
    target = '00001110011111001111011011'
    d = 233
    xs = core.orbit(source, d)
    ys = core.orbit(target, d)
    if not all((x.denominator == 1 for x in xs + ys)):
        raise RuntimeError('all((x.denominator == 1 for x in xs + ys))')
    if not max(ys) == 16624 < 19450 == max(xs):
        raise RuntimeError('max(ys) == 16624 < 19450 == max(xs)')
    if not embedding(source, target) is None:
        raise RuntimeError('embedding(source, target) is None')
    second = '00011110111011101101011001'
    if not embedding(source, second) is not None:
        raise RuntimeError('embedding(source, second) is not None')
    A, S, Q = core.affine(target)
    D = Q - A
    if not D == 24062143:
        raise RuntimeError('D == 24062143')
    if not S == 1716777104:
        raise RuntimeError('S == 1716777104')
    if not (gcd(S, D) == 103271 and D // gcd(S, D) == 233):
        raise RuntimeError('gcd(S, D) == 103271 and D // gcd(S, D) == 233')
    cost = core.splice_cost(source, d, [int(x) for x in ys])
    return {'source': source, 'target': target, 'd': d, 'D_prime': D, 'S': S, 'conductor': 233, 'phases': list(map(int, ys)), 'JK_embedding': None, 'cost': cost}

def five_exception():
    u = w_('01')
    v = w_('11')
    au, su, qu = data(u)
    av, sv, qv = data(v)
    X = (qv - av) * su - (qu - au) * sv
    if not (X == -15 and X % 5 == 0):
        raise RuntimeError('X == -15 and X % 5 == 0')
    Dj, Sj = (1, 2)
    if not ((2 * Dj - Sj) % 5 == 0 and 5 * (Dj + Sj) % 5 == 0):
        raise RuntimeError('(2 * Dj - Sj) % 5 == 0 and 5 * (Dj + Sj) % 5 == 0')
    if not (Dj % 5 != 0 and Sj % 5 != 0):
        raise RuntimeError('Dj % 5 != 0 and Sj % 5 != 0')
    return {'D': 5, 'crossed': '01', 'D_v': Dj, 'S_v': Sj, 'X_JK': X}

def native_swap_controls():
    result = []
    for name, m, d, w in (('minus5', 3, -1, '110'), ('minus17', 3, -1, '11110111000'), ('five13', 5, 1, '1110000'), ('five17', 5, 1, '1100100')):
        src = tuple(w_(w) * 2)
        A, S, Q = core.affine(s_(src), m)
        D = Q - A
        if not core.native(w, m, d):
            raise RuntimeError('core.native(w, m, d)')
        hits = set()
        for j in range(len(src)):
            if src[j] == src[(j + 1) % len(src)]:
                continue
            mid = adjacent(src, j)
            for l in range(len(src)):
                if mid[l] == mid[(l + 1) % len(src)]:
                    continue
                out = adjacent(mid, l)
                if out == src:
                    continue
                if d * core.affine(s_(out), m)[1] % D == 0:
                    if not core.native(s_(out), m, d):
                        raise RuntimeError('core.native(s_(out), m, d)')
                    hits.add(canon(list(out)))
        if name != 'minus5':
            if not not hits:
                raise RuntimeError('not hits')
        elif not hits == {canon(w_(w) * 2)}:
            raise RuntimeError('hits == {canon(w_(w) * 2)}')
        result.append({'name': name, 'multiplier': m, 'offset': d, 'source': w, 'native_output_necklaces': sorted(hits)})
    return result
