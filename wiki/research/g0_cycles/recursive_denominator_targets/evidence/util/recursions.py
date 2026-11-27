"""Literal unbounded-recursion identities and finite author checks."""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
from .core import V, prim, rank, comps, decode, ASSETS, require
HERE = ASSETS
def source(n):
    return (1, 1) + (2,) * n

def target(n):
    if n == 2:
        return (1, 1, 1, 3)
    if n == 3:
        return (1, 1, 3, 2, 1)
    return (1, 1, 4) + (2,) * (n - 4) + (1, 2, 1)

def short_target(n):
    if n == 1:
        return (2, 1, 1)
    if not n >= 4:
        raise AssertionError('exact obligation failed')
    return (1, 4, 1) + (2,) * (n - 4) + (1, 1, 2)

def check_long():
    for n in range(2, 201):
        w, t = (source(n), target(n))
        nw, d = V(w)
        nt, dt = V(t)
        if not (dt == d and len(t) == len(w) and (sum(t) == sum(w))):
            raise AssertionError('exact obligation failed')
        if not 16 * nt == 21 * nw + 29 * d:
            raise AssertionError('exact obligation failed')
        if not sum((c > 1 for c in t)) < n:
            raise AssertionError('exact obligation failed')
    checks = 0
    for k in range(1, 6):
        for ns in itertools.product(range(2, 8), repeat=k):
            w = sum(map(source, ns), ())
            t = sum(map(target, ns), ())
            nw, d = V(w)
            nt, dt = V(t)
            if not (d == dt and 16 * nt == 21 * nw + 29 * d):
                raise AssertionError('exact obligation failed')
            if d > 0:
                if not decode(F(21 * nw + 29 * d, 16), d, len(w), sum(w)) == t:
                    raise AssertionError('exact obligation failed')
                g = math.gcd(nw, d)
                if not math.gcd(nt, d) == g * math.gcd(7, d // g):
                    raise AssertionError('exact obligation failed')
                if prim(w)[1] == 1:
                    if not rank(t) < rank(w):
                        raise AssertionError('exact obligation failed')
            checks += 1
    ns = (3, 3) + (2,) * 12 + (14,)
    w = sum(map(source, ns), ())
    t = sum(map(target, ns), ())
    nw, d = V(w)
    nt, dt = V(t)
    g = math.gcd(nw, d)
    if not (d > 0 and d // g % 35 == 0):
        raise AssertionError('exact obligation failed')
    if not math.gcd(nt, d) == 7 * g:
        raise AssertionError('exact obligation failed')
    other = F(135 * nw + 335 * d, 64)
    if not (other.denominator == 1 and math.gcd(int(other), d) == 5 * g):
        raise AssertionError('exact obligation failed')
    witness = dict(runs=ns, K=len(w), A=sum(w), N=nw, D=d, g=g, target_gcd=math.gcd(nt, d), alternative_gcd=math.gcd(int(other), d))
    high = json.loads((HERE / 'bounded_word.json').read_text())
    ns = tuple(high['run_twos'])
    w = sum(map(source, ns), ())
    t = sum(map(target, ns), ())
    nw, d = V(w)
    nt, _ = V(t)
    if not (16 * nt == 21 * nw + 29 * d and sum((c > 1 for c in t)) < sum((c > 1 for c in w))):
        raise AssertionError('exact obligation failed')
    large_example = dict(K=len(w), A=sum(w), blocks_source=sum((c > 1 for c in w)), blocks_target=sum((c > 1 for c in t)))
    print('double-one seed lengths 2..200;', checks, 'complete concatenations; rational dictionary failure', witness, flush=True)
    print('large run-size obstruction repaired:', len(w), sum(w), 'blocks', sum((c > 1 for c in w)), '->', sum((c > 1 for c in t)), flush=True)
    short_checks = 0
    for n in (1, *range(4, 201)):
        w, t = (source(n), short_target(n))
        nw, d = V(w)
        nt, dt = V(t)
        if not (dt == d and 48 * nt == 97 * nw + 41 * d):
            raise AssertionError('exact obligation failed')
    for k in range(1, 6):
        for ns in itertools.product((1, 4, 5, 6), repeat=k):
            w = sum(map(source, ns), ())
            t = sum(map(short_target, ns), ())
            nw, d = V(w)
            nt, dt = V(t)
            if not (dt == d and 48 * nt == 97 * nw + 41 * d):
                raise AssertionError('exact obligation failed')
            if d > 0:
                if not decode(F(97 * nw + 41 * d, 48), d, len(w), sum(w)) == t:
                    raise AssertionError('exact obligation failed')
                g = math.gcd(nw, d)
                if not math.gcd(nt, d) == g * math.gcd(97, d // g):
                    raise AssertionError('exact obligation failed')
                if not sum((c > 1 for c in t)) < sum((c > 1 for c in w)):
                    raise AssertionError('exact obligation failed')
                if prim(w)[1] == 1:
                    if not rank(t) < rank(w):
                        raise AssertionError('exact obligation failed')
            short_checks += 1
    print('short-run repair complete concatenations', short_checks, flush=True)
def group37(a, n):
    if not (a >= 0 and n >= 3):
        raise AssertionError('exact obligation failed')
    if a == 0:
        return (1, 3, 1) + (2,) * (n - 3) + (1, 2)
    if a == 1:
        return (1, 1, 1, 4, 1, 1) + (2,) * (n - 3) + (1, 2)
    return (1, 1, 1, 3) + (1, 2, 1) * (a - 2) + (1, 2, 2, 1, 1) + (2,) * (n - 3) + (1, 2)

def group31(short):
    if not all((a in (1, 2) for a in short)):
        raise AssertionError('exact obligation failed')
    if not short:
        return (3, 1, 1, 2, 1)
    t = (4, 1, 1) if short[0] == 1 else (3, 1, 2, 2)
    for a in short[1:]:
        t += (2, 1, 1) if a == 1 else (1, 1, 2, 2)
    return t + (1, 1, 1, 2, 1)

def complete(ns, mode):
    marker = next((i for i, n in enumerate(ns) if n >= 3))
    ns = ns[marker + 1:] + ns[:marker + 1]
    w = sum((source(n) for n in ns), ())
    t = ()
    short = []
    for n in ns:
        if n < 3:
            short.append(n)
            continue
        if mode == 31:
            if not n == 3:
                raise AssertionError('exact obligation failed')
            t += group31(short)
        else:
            if not all((s == 1 for s in short)):
                raise AssertionError('exact obligation failed')
            t += group37(len(short), n)
        short = []
    if not not short:
        raise AssertionError('exact obligation failed')
    nw, d = V(w)
    nt, dt = V(t)
    if not (dt == d and len(t) == len(w) and (sum(t) == sum(w))):
        raise AssertionError('exact obligation failed')
    lp, mp, q = (31, -61, 12) if mode == 31 else (37, 5, 24)
    if not q * nt == lp * nw + mp * d:
        raise AssertionError('exact obligation failed')
    if not sum((c > 1 for c in t)) < sum((c > 1 for c in w)):
        raise AssertionError('exact obligation failed')
    if d > 0:
        g = math.gcd(nw, d)
        if not math.gcd(nt, d) == g * math.gcd(lp, d // g):
            raise AssertionError('exact obligation failed')
        if not rank(t) < rank(w):
            raise AssertionError((ns, rank(w), rank(t)))
    return (w, t)

def fixed_r(r, n):
    w = (1,) * r + (2,) * n
    t = w if n == 1 else (1,) * (r + 1) + (2,) * (n - 2) + (3,)
    c = 3 ** r
    b = 2 ** r
    q = c - b
    lp = 9 * c - 8 * b
    mp = -(3 * c - 2 * b)
    nw, d = V(w)
    nt, dt = V(t)
    if not (dt == d and 12 * q * nt == lp * nw + mp * d):
        raise AssertionError('exact obligation failed')
    return (w, t, lp, mp, 12 * q)

def check_groups():
    counts = {}
    for mode, alphabet, maxlen in ((31, (1, 2, 3), 8), (37, (1, 3, 4, 5), 6)):
        count = positive = repeat = 0
        for k in range(1, maxlen + 1):
            for ns in itertools.product(alphabet, repeat=k):
                if max(ns) < 3:
                    continue
                w, t = complete(ns, mode)
                count += 1
                positive += V(w)[1] > 0
                repeat += prim(w)[1] > 1
        counts[mode] = dict(complete=count, positive=positive, repeated=repeat)
        print('complete recursion', mode, counts[mode], flush=True)
    for a in range(101):
        for n in range(3, 101):
            w = source(1) * a + source(n)
            t = group37(a, n)
            nw, d = V(w)
            nt, dt = V(t)
            if not (dt == d and 24 * nt == 37 * nw + 5 * d):
                raise AssertionError('exact obligation failed')
            if not (len(w) == len(t) and sum(w) == sum(t)):
                raise AssertionError('exact obligation failed')
            if not a + n - sum((c > 1 for c in t)) == (2 if a == 1 else 1):
                raise AssertionError('exact obligation failed')
            if not nt == 7 * 16 ** a * 4 ** n + (729 * 27 ** a - 740 * 16 ** a) * 3 ** (n - 1) // 11:
                raise AssertionError('exact obligation failed')
    for r in range(1, 13):
        for n in range(1, 41):
            fixed_r(r, n)
        for ns in itertools.product((1, 2, 3, 5), repeat=3):
            parts = [fixed_r(r, n) for n in ns]
            w = sum((x[0] for x in parts), ())
            t = sum((x[1] for x in parts), ())
            lp, mp, q = parts[0][2:]
            nw, d = V(w)
            nt, dt = V(t)
            if not (dt == d and q * nt == lp * nw + mp * d):
                raise AssertionError('exact obligation failed')
            if d > 0 and math.gcd(q, d) == 1:
                g = math.gcd(nw, d)
                if not math.gcd(nt, d) == g * math.gcd(lp, d // g):
                    raise AssertionError('exact obligation failed')
                if not rank(t) < rank(w):
                    raise AssertionError('exact obligation failed')
    positive_short = []
    for length in range(1, 5):
        for short in itertools.product((1, 2), repeat=length):
            b = 1
            while V(sum((source(n) for n in short + (3,) * b), ()))[1] <= 0:
                b += 1
            ns = short + (3,) * b
            for repeat in (1, 2, 3):
                complete(ns * repeat, 31)
            w, t = complete(ns, 31)
            nw, d = V(w)
            nt, _ = V(t)
            positive_short.append(dict(short=short, anchors=b, K=len(w), A=sum(w), N=nw, D=d, N_target=nt, g=math.gcd(nw, d), g_target=math.gcd(nt, d), source_rank=rank(w), target_rank=rank(t)))
    print('positive short-alphabet contexts', len(positive_short), 'each with three presentations', flush=True)
    witnesses = []
    for ns in ((1,) + (3,) * 13, (1,) + (3,) * 17, (1, 2, 4, 5)):
        w = sum((source(n) for n in ns), ())
        nw, d = V(w)
        t = sum((fixed_r(2, n)[1] for n in ns), ())
        nt, dt = V(t)
        if not (dt == d and 60 * nt == 49 * nw - 19 * d):
            raise AssertionError('exact obligation failed')
        g = math.gcd(nw, d)
        delta = d // g
        row = dict(runs=ns, K=len(w), A=sum(w), N=nw, D=d, g=g, delta=delta, N_target=nt, g_target=math.gcd(nt, d))
        if math.gcd(delta, 35) == 1:
            row['reduced_source_mod35'] = nw // g * pow(delta, -1, 35) % 35
        witnesses.append(row)
        print('normalizer witness', row, flush=True)
    w = source(2) + source(3)
    nw, d = V(w)
    nt = F(37 * nw + 5 * d, 24)
    if not (nt == 54583 and decode(nt, d, len(w), sum(w)) is None):
        raise AssertionError('exact obligation failed')
    states = {'outer': (F(31, 12), F(-61, 12)), 'inner': (F(31, 48), F(-73, 48))}
    identities = [('outer', 'inner', source(1), (4, 1, 1)), ('outer', 'inner', source(2), (3, 1, 2, 2)), ('inner', 'inner', source(1), (2, 1, 1)), ('inner', 'inner', source(2), (1, 1, 2, 2)), ('inner', 'outer', source(3), (1, 1, 1, 2, 1)), ('outer', 'outer', source(3), (3, 1, 1, 2, 1))]
    for i, j, w, t in identities:
        li, mi = states[i]
        lj, mj = states[j]
        nw, _ = V(w)
        nt, _ = V(t)
        if not F(3 ** len(t), 2 ** sum(t)) * li == lj * F(3 ** len(w), 2 ** sum(w)):
            raise AssertionError('exact obligation failed')
        if not F(3 ** len(t), 2 ** sum(t)) * mi + F(nt, 2 ** sum(t)) == lj * F(nw, 2 ** sum(w)) + mj:
            raise AssertionError('exact obligation failed')
    print('group identities, gcd and primitive rank passed', flush=True)
