"""Universal short-square zero-fibre removal; interval-supplier first tests."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from random import Random
from math import gcd, lcm
import json
from source_core import require, random_word

@lru_cache(maxsize=30000)
def affine(w, q=3, c=1):
    B = A = 0
    for e in w:
        B = q * B + c * 2 ** A
        A += e
    T = 2 ** A
    Q = q ** len(w)
    return dict(word=w, T=T, Q=Q, B=B, A=A, D=T - Q)

def chart(P, q=3, c=1):
    r = affine(P, q, c)
    sign = 1 if r['D'] < 0 else -1
    return dict(word=P, a=F(abs(r['D']), r['T']), b=F(sign * r['B'], r['T']), sign=sign, T=r['T'], A=r['A'], B=r['B'], D=r['D'])

def squares(w):
    ans = []
    K = len(w)
    for P in ((1,), (2,), (1, 2), (2, 1)):
        if 2 * len(P) >= K:
            continue
        for j in range(K):
            if tuple((w[(j + i) % K] for i in range(2 * len(P)))) == P + P:
                ans.append((j, P))
    return ans

def primitive(w):
    return all((w != w[:j] * (len(w) // j) for j in range(1, len(w)) if len(w) % j == 0))

def data(w, P, j, q=3, c=1, minlookahead=1):
    n = len(P)
    cuts = (0, n, j)
    K = len(w)
    U = [w[:n], w[n:j], w[j:]]
    C = [chart(P, q, c), chart(P, q, c), chart((w[j],), q, c)]
    es = []
    for s in range(3):
        z = affine(U[s], q, c)
        cn = C[(s + 1) % 3]
        ci = C[s]
        lam = F(z['Q'], z['T']) * cn['a'] / ci['a']
        beta = cn['a'] * F(z['B'], z['T']) + cn['b'] - lam * ci['b']
        W = U[(s + 1) % 3]
        r = 1
        while r < minlookahead or len(W) < len(cn['word']):
            r += 1
            W += U[(s + r) % 3]
        V = affine(W, q, c)
        UV = affine(U[s] + W, q, c)
        d0 = UV['A'] + 1
        d1 = V['A'] + 1
        dep = min(d0 - ci['A'], d1 - cn['A'])
        require(dep >= 1, 'native chart cylinder depth')
        x0 = UV['B'] * pow(UV['D'], -1, 2 ** d0) % 2 ** d0
        x1 = V['B'] * pow(V['D'], -1, 2 ** d1) % 2 ** d1
        z0 = ci['a'] * x0 + ci['b']
        z1 = cn['a'] * x1 + cn['b']
        require(z0.denominator == z1.denominator == 1, 'integer chart cylinder')
        require(z0.numerator % 2 == z1.numerator % 2 == 0, 'native chart parity')
        den = lcm(lam.denominator, beta.denominator)
        mm = int(lam * den)
        ll = int(beta * den)
        gg = gcd(den, mm)
        require(ll % (2 * gg) == 0, 'actual native even chart pair has an integral solution')
        nn = den // gg
        mm //= gg
        ll //= gg
        t0 = -ll // 2 * pow(mm, -1, nn) % nn
        t1 = (mm * t0 + ll // 2) // nn
        require(nn * t1 - mm * t0 == ll // 2, 'even-chart Diophantine base')
        es.append(dict(lam=lam, beta=beta, z0=int(z0), z1=int(z1), mod=2 ** dep, lookahead=r, N=nn, M=mm, L=ll, t0=t0, t1=t1))
    require(es[0]['beta'] == 0, 'homogeneous edge exactly zero offset')
    return (C, es, cuts)

def candidate_weights(es, H):
    a0, b0 = (es[0]['lam'].numerator, es[0]['lam'].denominator)
    a1, b1 = (es[1]['lam'].numerator, es[1]['lam'].denominator)
    a2, b2 = (es[2]['lam'].numerator, es[2]['lam'].denominator)
    for h0, h1 in product(range(1, H + 1, 2), repeat=2):
        if b0 * h0 <= a0 * h1:
            continue
        low = a2 * h0 // b2 + 1
        if low % 2 == 0:
            low += 1
        high = min(H, (b1 * h1 - 1) // a1)
        for h2 in range(low, high + 1, 2):
            yield (h0, h1, h2)

def windows(es, hs, joint=False):
    out = []
    for s, e in enumerate(es):
        h, hn = (hs[s], hs[(s + 1) % 3])
        mu = e['lam'] * F(hn, h)
        require(0 < mu < 1, 'scaled contraction')
        p = e['beta'] * hn / (1 - mu)
        al = (1 + mu) / (1 - mu)
        cl = (hn * e['z1'] - h * e['z0']) % e['mod']
        mod = e['mod']
        if joint:
            absmod = 2 * (e['N'] * h - e['M'] * hn)
            ca = 2 * (hn * e['t1'] - h * e['t0']) % absmod
            gg = gcd(absmod, mod)
            require((cl - ca) % gg == 0, 'relative and actual integer-pair compatibility')
            cl = ca + absmod * ((cl - ca) // gg * pow(absmod // gg, -1, mod // gg) % (mod // gg))
            mod = absmod * (mod // gg)
            cl %= mod
        pos = cl or mod
        neg = cl - mod if cl else -mod
        out.append(dict(p=p, lo=p - al * pos / 2, hi=p - al * neg / 2, c=cl))
    return out

def test(w, H=127, q=3, c=1, all_cuts=False, minlookahead=1, joint=False):
    ss = squares(w)
    if not ss:
        return dict(kind='no_proper_short_square', word=w)
    full = affine(w, q, c)
    if full['D'] <= 0:
        return dict(kind='no_contraction_cone', word=w)
    count = 0
    for anchor, P in ss[:4]:
        v = w[anchor:] + w[:anchor]
        n = len(P)
        options = list(range(n + 1, len(v)))
        options.sort(key=lambda j: abs(j - len(v) // 2))
        for j in options if all_cuts else options[:4]:
            C, es, cuts = data(v, P, j, q, c, minlookahead)
            for hs in candidate_weights(es, H):
                count += 1
                ws = windows(es, hs, joint)
                lo = max((e['lo'] for e in ws))
                hi = min((e['hi'] for e in ws))
                if lo >= hi:
                    continue
                Fw = affine(v, q, c)
                nums = [Fw['B']]
                for e in v:
                    raw = q * nums[-1] + c * Fw['D']
                    require(raw % 2 ** e == 0, 'original chart numerator recurrence')
                    nums.append(raw // 2 ** e)
                zs = []
                for s, k in enumerate(cuts):
                    end = (k + len(C[s]['word'])) % len(v)
                    zs.append(F(C[s]['sign'] * (nums[end] - nums[k]) * hs[s], Fw['D']))
                diffs = [zs[(s + 1) % 3] - zs[s] for s in range(3)]
                if diffs[0] == 0:
                    continue
                require(q == 3 and c == 1, 'native control false certificate')
                require(Fw['B'] % Fw['D'] != 0, 'proved nonintegrality')
                x = F(Fw['B'], Fw['D'])
                r = 2 * (x // 2) + 1
                k = v.index(1)
                vec = {0: 1}
                vec[k] = vec.get(k, 0) + 3 * r
                kn = (k + 1) % len(v)
                vec[kn] = vec.get(kn, 0) - 2 * r
                vec = {i: a for i, a in vec.items() if a}
                N = sum((a * nums[i] for i, a in vec.items()))
                require(sum(vec.values()) % 2 == 0 and 0 < abs(N) < Fw['D'], 'literal original residual')
                return dict(kind='certificate', word=v, prefix=P, cut=j, weights=hs, interval=(str(lo), str(hi)), charts=[z['word'] for z in C], lookahead=[e['lookahead'] for e in es], differences=list(map(str, diffs)), joint=joint, literal=dict(vector=vec, N=str(N), D=str(Fw['D']), mass=sum((abs(a) for a in vec.values()))), contracting_tuples=count)
    return dict(kind='box_failure', word=w, contracting_tuples=count, H=H)
census = 0
for K in range(2, 9):
    for w in product(range(1, 5), repeat=K):
        A = sum(w)
        if 4 * A >= 7 * K or 2 ** A <= 3 ** K or (not primitive(w)):
            continue
        require(squares(w), 'universal square selector')
        census += 1
print('proper short-square census', census, 'all passed', flush=True)
rng = Random(9631)
words = [(1, 2, 2), (1, 1, 3)]
K = 41
ss = [(3 ** j).bit_length() - 1 for j in range(K)] + [(3 ** K).bit_length()]
words.append(tuple((ss[j + 1] - ss[j] for j in range(K))))
for K in (17, 29, 41, 53, 80, 120):
    words.append(random_word(rng, K))
results = [test(w) for w in words]
for r in results:
    print('chart test', (len(r['word']), sum(r['word'])), r['kind'], r.get('prefix'), r.get('weights'), 'cone tuples', r['contracting_tuples'] if 'contracting_tuples' in r else 0, flush=True)
repairs = []
for r in results:
    if r['kind'] == 'box_failure':
        if r['contracting_tuples']:
            rr = test(r['word'], minlookahead=2)
        else:
            rr = test(r['word'], H=255, all_cuts=True)
        repairs.append(rr)
        print('chart repair', (len(rr['word']), sum(rr['word'])), rr['kind'], rr.get('prefix'), rr.get('weights'), rr.get('lookahead'), flush=True)
results += repairs
joint_repairs = []
for r in repairs:
    if r['kind'] == 'box_failure':
        rr = test(r['word'], joint=True)
        joint_repairs.append(rr)
        print('native even-pair repair', (len(rr['word']), sum(rr['word'])), rr['kind'], rr.get('prefix'), rr.get('weights'), rr.get('lookahead'), flush=True)
results += joint_repairs
deep_repairs = []
for r in joint_repairs:
    if r['kind'] == 'box_failure':
        rr = test(r['word'], joint=True, minlookahead=4)
        deep_repairs.append(rr)
        print('four-block joint repair', (len(rr['word']), sum(rr['word'])), rr['kind'], rr.get('prefix'), rr.get('weights'), rr.get('lookahead'), flush=True)
results += deep_repairs
w = (1, 1, 5) * 2
P = (1,)
j = 3
C, es, cuts = data(w, P, j, 5, 1)
hs = (23, 9, 23)
ws = windows(es, hs)
require(es[0]['beta'] == 0, 'native zero offset')
require(max((e['lo'] for e in ws)) >= min((e['hi'] for e in ws)), 'native interval rejection')
control = dict(q=5, c=1, word=w, charts=[z['word'] for z in C], weights=hs, interval=(str(max((e['lo'] for e in ws))), str(min((e['hi'] for e in ws)))), actual_scaled_coordinates=(460, 450, 460), actual_differences=(-10, 10, 0))
print('native zero-offset rejection', control, flush=True)
w2 = (3, 3, 1) * 2
C2, es2, cuts2 = data(w2, (3,), 3, 5, 1)
hs2 = (7, 11, 7)
ws2 = windows(es2, hs2)
require(es2[0]['beta'] == 0, 'second native zero offset')
require(max((e['lo'] for e in ws2)) >= min((e['hi'] for e in ws2)), 'second native interval rejection')
control2 = dict(q=5, c=1, word=w2, weights=hs2, interval=(str(max((e['lo'] for e in ws2))), str(min((e['hi'] for e in ws2)))), actual_scaled_coordinates=(112, 110, 112), actual_differences=(-2, 2, 0))
print('second native zero-offset rejection', control2, flush=True)
for ww in ((1, 2), (1, 1, 1, 2, 1, 1, 4)):
    require(affine(ww, 3, -1)['D'] < 0, '3x-1 native product forbids all contractions')
for rep in (3, 5):
    CT, eT, kT = data((2,) * rep, (2,), 2)
    require(all((z['a'] + z['b'] == 0 for z in CT)), 'terminal chart coordinates vanish')
    require(eT[0]['beta'] == 0, 'terminal zero offset retains zero')
print('both 3x-1 native cycles: contraction product obstruction; terminal repetitions: exact zero retained', flush=True)
results.append(dict(kind='universal_square_census', count=census))
results.append(dict(kind='native_zero_offset', **control))
results.append(dict(kind='native_zero_offset_second', **control2))
output_stem.with_suffix('.json').write_text(json.dumps(results, indent=2) + '\n')
output_stem.with_suffix('.out.txt').write_text('\n'.join((str(r) for r in results)) + '\n')
