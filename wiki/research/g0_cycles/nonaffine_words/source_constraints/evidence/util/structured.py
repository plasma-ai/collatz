"""Finite part and constants of the balanced-state spacing exclusion.

The infinite tail uses the written proof: K >= 4096, spread < 2^56,
p(n) <= 7.5*n+630, and the held Simons--de Weger minimum bound.
All executable acceptance tests below use exact integers/Fractions.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
from windows import cf, ms, data, forward_cut, complexity

def prime(r):
    return r >= 2 and all((r % d for d in range(2, isqrt(r) + 1)))

def check(name, w):
    xs, D = data(w)
    H = max(xs) - min(xs)
    K = len(w)
    if not len(set(xs)) == K:
        raise ValueError('len(set(xs)) == K')
    n = forward_cut(w, H, D)
    p = complexity(w, n)
    if not p < K:
        raise ValueError((name, K, n, p))
    return dict(name=name, K=K, n=n, complexity=p)

def constants(P, N):
    sp = Q(3 ** len(P['f']), 2 ** sum(P['f']))
    sn = Q(3 ** len(N['f']), 2 ** sum(N['f']))
    eta = sp / sn
    if not (0 < sp < 1 < sn < 2 and eta ** 4 > Q(1, 16)):
        raise ValueError('0 < sp < 1 < sn < 2 and eta ** 4 > Q(1, 16)')
    if not (sn < sp ** (-2) and sp ** (-1) < sn ** 2):
        raise ValueError('sn < sp ** (-2) and sp ** (-1) < sn ** 2')
    kappas = []
    for B in (P, N):
        c = 0
        b = 1
        for e in B['f']:
            c = 3 * c + b
            b <<= e
        kappas.append(Q(c, b))
        if not 8 <= len(B['u']) <= 15:
            raise ValueError("8 <= len(B['u']) <= 15")
        if not (sum(B['u']) <= 24 and sum(B['v']) <= 24):
            raise ValueError("sum(B['u']) <= 24 and sum(B['v']) <= 24")
    if not max(kappas) / min(kappas) < 8:
        raise ValueError('max(kappas) / min(kappas) < 8')
    if not kappas[0] / (1 - sp) > 1:
        raise ValueError('kappas[0] / (1 - sp) > 1')
    return dict(sp=str(sp), sn=str(sn), eta=str(eta), kappas=list(map(str, kappas)))

def main():
    rows = []
    for r in range(3, 256, 2):
        if not prime(r):
            continue
        u, v, f = cf.build(cf.balanced(r))
        if len(u + v) < 4096:
            rows.append(check(f'L2818_r{r}', u + v))
        u, v, f = ms.build(ms.balanced(r))
        if len(u + v) < 4096:
            rows.append(check(f'L2820_r{r}', u + v))
    for r in (8, 16, 32, 64, 128, 256):
        u, v, f = cf.build(cf.coprime_balanced(r))
        for tag, w in (('U', u), ('V', v)):
            if len(w) < 4096:
                rows.append(check(f'L2819_{tag}_r{r}', w))
    tail_max = 0
    complexity_checks = 0
    for kind in ('chain', 'even', 'equal'):
        sizes = (8, 16, 32, 64, 128, 256, 512, 1024) if kind == 'even' else (3, 5, 7, 11, 31, 101, 251, 503)
        for r in sizes:
            if kind == 'equal':
                seq = ms.balanced(r)
                pos, neg = ('+', '-')
                u, v, _ = ms.build(seq)
            else:
                seq = cf.coprime_balanced(r) if kind == 'even' else cf.balanced(r)
                pos, neg = ('P', 'N')
                u, v, _ = cf.build(seq)
            left = {pos: seq.count(pos), neg: seq.count(neg)}
            tail = 0
            for i, ch in enumerate(seq):
                if not all(left.values()):
                    tail = r - i
                    if not len(set(seq[i:])) == 1:
                        raise ValueError('len(set(seq[i:])) == 1')
                    break
                left[ch] -= 1
            if not tail < 14:
                raise ValueError((kind, r, tail))
            tail_max = max(tail_max, tail)
            labelled = bytes((int(ch == pos) + 2 * (i % 2) for i, ch in enumerate(seq if kind == 'even' else seq * 2)))
            for m in (1, 2, 4, 8, 16, 32, 64):
                if m > len(labelled):
                    continue
                if not complexity(labelled, m) <= 4 * m + 30:
                    raise ValueError('complexity(labelled, m) <= 4 * m + 30')
                complexity_checks += 1
            w = u if kind == 'even' else u + v
            for n in (16, 64, 128, 256):
                if n > len(w):
                    continue
                if not 2 * complexity(w, n) <= 15 * n + 1260:
                    raise ValueError('2 * complexity(w, n) <= 15 * n + 1260')
                complexity_checks += 1
    for n in range(1, 33001, 2):
        x = n
        for t in range(100000):
            if x == 1:
                break
            y = 3 * x + 1
            x = y // (y & -y)
        else:
            raise ValueError(('unclosed floor orbit', n))
    out = dict(constants=[constants(cf.P, cf.N), constants(ms.PLUS_MARKED, ms.MINUS)], finite_rows=rows, finite_count=len(rows), ordinary_floor=33000, K0=4096, sampled_tail_max=tail_max, complexity_checks=complexity_checks)
    pass
    pass
    if len(rows) != 91 or max(r['K'] for r in rows) != 4020:
        raise ValueError('finite family domain')
    return out
