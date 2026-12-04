"""Adjacent and factor exchanges, with exact balanced-height checks."""
from .word_arithmetic import *
import json
from pathlib import Path
from collections import Counter

def adjacent(w, j):
    v = list(w)
    j1 = (j + 1) % len(v)
    v[j], v[j1] = (v[j1], v[j])
    return tuple(v)

def block_neighbors(w):
    """Every linear adjacent nonempty factor exchange, with one certificate."""
    w = tuple(w)
    ans = {}
    for a in range(len(w) - 1):
        for b in range(a + 1, len(w)):
            for c in range(b + 1, len(w) + 1):
                v = w[:a] + w[b:c] + w[a:b] + w[c:]
                if v != w:
                    ans.setdefault(v, (a, b, c))
    return ans

def bit_tests(w, d):
    ww = tuple(w * 2)
    A, S, Q = data(ww)
    D = Q - A
    reached = {}
    for j in range(len(ww)):
        if ww[j] == ww[(j + 1) % len(ww)]:
            continue
        first = adjacent(ww, j)
        for l in range(len(ww)):
            if first[l] == first[(l + 1) % len(ww)]:
                continue
            out = adjacent(first, l)
            if out == ww:
                continue
            if d * data(out)[1] % D == 0:
                if not native(list(out), d):
                    raise RuntimeError('native(list(out), d)')
                reached.setdefault(canon(list(out)), (j, l))
    return {'word': s_(w), 'd': d, 'modulus': D // gcd(D, d), 'source_D': data(w)[2] - data(w)[0], 'two_adjacent_hits': reached}

def exchange_increment(w, abc):
    a, b, c = abc
    u, v = (w[a:b], w[b:c])
    au, su, qu = data(u)
    av, sv, qv = data(v)
    X = (qv - av) * su - (qu - au) * sv
    return (2 ** a * 3 ** sum(w[c:]) * X, X)

def factor_tests(source, target, d):
    ww = tuple(source * 2)
    A, S, Q = data(ww)
    D = Q - A
    sn = block_neighbors(ww)
    rows = []
    for vt in rotations(target):
        v = tuple(vt)
        if v == ww:
            continue
        if v in sn:
            steps = [(ww, sn[v])]
        else:
            tn = block_neighbors(v)
            common = sn.keys() & tn.keys()
            if not common:
                continue
            mid = min(common)
            a, b, c = tn[mid]
            reverse = (a, a + c - b, c)
            steps = [(ww, sn[mid]), (mid, reverse)]
        inc = [exchange_increment(w, abc) for w, abc in steps]
        if not sum((x for x, _ in inc)) == data(v)[1] - S:
            raise RuntimeError('sum((x for x, _ in inc)) == data(v)[1] - S')
        if not d * data(v)[1] % D == 0:
            raise RuntimeError('d * data(v)[1] % D == 0')
        rows.append({'target': s_(v), 'moves': [abc for _, abc in steps], 'increments': inc, 'delta': data(v)[1] - S, 'max': str(max(phases(v, d))), 'midmax': str(max(phases(steps[-1][0], d)))})
        break
    return rows

def balance_tests():
    count = 0
    gaps = []
    for p in range(3, 15):
        for k in range(2, p):
            A, Q = (3 ** k, 2 ** p)
            if A >= Q:
                continue
            D = Q - A
            upper = [(j * p + k - 1) // k for j in range(k)]
            lower = [j * p // k for j in range(k)]
            rup = sum((3 ** (k - 1 - j) * 2 ** upper[j] for j in range(k)))
            rlo = sum((3 ** (k - 1 - j) * 2 ** lower[j] for j in range(k)))
            gap = min((3 ** (k - 1 - j) * 2 ** upper[j] for j in range(1, k)))
            bal = canon(christoffel(p, k))
            best = None
            for ones in combinations(range(p), k):
                w = [0] * p
                for i in ones:
                    w[i] = 1
                if s_(w) != canon(w):
                    continue
                count += 1
                e = [ones[j + 1] - ones[j] for j in range(k - 1)] + [p + ones[0] - ones[-1]]
                pref = [0]
                for x in e:
                    pref.append(pref[-1] + x)
                disc = [k * pref[j] - p * j for j in range(k)]
                lo = min(range(k), key=lambda j: disc[j])
                hi = max(range(k), key=lambda j: disc[j])
                er = e[lo:] + e[:lo]
                es = e[hi:] + e[:hi]
                P = [0]
                R = [0]
                for x in er:
                    P.append(P[-1] + x)
                for x in es:
                    R.append(R[-1] + x)
                if not all((P[j] >= upper[j] for j in range(k))):
                    raise RuntimeError('all((P[j] >= upper[j] for j in range(k)))')
                if not all((R[j] <= lower[j] for j in range(k))):
                    raise RuntimeError('all((R[j] <= lower[j] for j in range(k)))')
                rho = sum((3 ** (k - 1 - j) * 2 ** P[j] for j in range(k)))
                slack = sum((3 ** (k - 1 - j) * 2 ** upper[j] * (2 ** (P[j] - upper[j]) - 1) for j in range(k)))
                if not rho == rup + slack:
                    raise RuntimeError('rho == rup + slack')
                xs = phases(w)
                if not max(xs) >= (3 * rup + D) / F(2 * D):
                    raise RuntimeError('max(xs) >= (3 * rup + D) / F(2 * D)')
                if not min(xs) <= F(rlo, D):
                    raise RuntimeError('min(xs) <= F(rlo, D)')
                if canon(w) == bal:
                    if not max(xs) == (3 * rup + D) / F(2 * D):
                        raise RuntimeError('max(xs) == (3 * rup + D) / F(2 * D)')
                    if not min(xs) == F(rlo, D):
                        raise RuntimeError('min(xs) == F(rlo, D)')
                    if not slack == 0:
                        raise RuntimeError('slack == 0')
                else:
                    if not slack >= gap:
                        raise RuntimeError('slack >= gap')
                    if not max(xs) >= (3 * (rup + gap) + D) / F(2 * D):
                        raise RuntimeError('max(xs) >= (3 * (rup + gap) + D) / F(2 * D)')
                    best = slack if best is None else min(best, slack)
            gaps.append((p, k, gap, best))
    return {'necklaces': count, 'types': len(gaps), 'gaps': gaps}
