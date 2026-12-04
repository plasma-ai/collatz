"""Exact common-prefix division and its whole-source nonzero energy supplier.

No candidate is rounded, and the complete original conductor is retained.
"""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from pathlib import Path
from itertools import product
from random import Random
import json
out = []
records = []

def say(*args):
    s = ' '.join(map(str, args))
    print(s, flush=True)
    out.append(s)

def bezout_prefix(P):
    u = pow(P.Q, -1, P.T)
    if u > P.T // 2:
        u -= P.T
    v = (1 - u * P.Q) // P.T
    require(u * P.Q + v * P.T == 1, 'Bezout')
    require(2 * (abs(u) + abs(v)) <= P.T + P.Q + 1, 'coefficient bound')
    return (u, v)

def tail_span(k, a):
    return (2 ** (a - k + 1) - 2) * (3 ** (k - 1) - 2 ** (k - 1))

def supplier(P, tails, labels):
    W = [cat(P, V) for V in tails]
    require(len({(w.k, w.a) for w in W}) == 1, 'same full type')
    bmin = min((w.b for w in W))
    bmax = max((w.b for w in W))
    T, Q, D = (W[0].T, W[0].Q, W[0].D)
    require(D > 0 and bmax > bmin, 'contraction and nonconstant alphabet')
    require(bmax - bmin < 2 * P.T * (T + Q), 'energy overlap')
    require(len(set(labels)) > 1, 'actual mixed word')
    u, v = bezout_prefix(P)
    full = block(sum((W[j].word for j in labels), ()))
    rhos = [full.b]
    for e in full.word:
        n = 3 * rhos[-1] + full.D
        require(n % 2 ** e == 0, 'original numerator recurrence')
        rhos.append(n // 2 ** e)
    require(rhos[-1] == rhos[0], 'complete original closure')
    k = W[0].k
    m = len(labels)
    band = []
    zeros = 0
    sample = None
    for s in range(m):
        sn = (s + 1) % m
        a = s * k
        b = sn * k
        vec = {}
        for i, c in ((b + P.k, u), (a + P.k, -u), (b, v), (a, -v)):
            vec[i] = vec.get(i, 0) + c
        vec = {i: c for i, c in vec.items() if c}
        N = sum((c * rhos[i] for i, c in vec.items()))
        require(P.T * N == rhos[b] - rhos[a], 'literal division')
        require(sum(vec.values()) == 0, 'even coefficient sum')
        require(N % 2 == 0, 'native same-prefix numerator parity')
        if N == 0:
            zeros += 1
        if 0 < abs(N) < 2 * full.D:
            band.append(s)
            if sample is None:
                sample = dict(edge=s, vector=vec, N=str(N), D=str(full.D), mass=sum((abs(c) for c in vec.values())), height=max((abs(c) for c in vec.values())), support=len(vec))
    require(band, 'nonzero near-band mass')
    require(len(band) + zeros <= m, 'disjoint exact fibres')
    return dict(prefix=P.word, tail_type=(tails[0].k, tails[0].a), alphabet=len(tails), labels=labels, full_type=(full.k, full.a), bezout=(u, v), coefficient_bound=P.T + P.Q + 1, zero_count=zeros, near_nonzero_count=len(band), sample=sample)
for k in range(1, 9):
    for a in range(k, k + 6):
        bs = [block(w).b for w in compositions(a, k)]
        require(max(bs) - min(bs) == tail_span(k, a), 'symbolic tail span')
say('tail span: every composition at 48 types checked')
rng = Random(9628)
tested = 0
for kp, kt in ((1, 3), (3, 7), (5, 12), (9, 23), (15, 38), (31, 79), (41, 107)):
    K = kp + kt
    A = (3 ** K).bit_length()
    ap = (3 ** kp).bit_length()
    at = A - ap
    if at < kt:
        continue
    P = block(random_word(rng, kp))
    require(P.a == ap, 'prefix weight')

    def tail_random():
        cuts = sorted(rng.sample(range(1, at), kt - 1))
        pts = [0] + cuts + [at]
        return block(tuple((pts[j + 1] - pts[j] for j in range(kt))))
    tails = [block((1,) * (kt - 1) + (at - kt + 1,)), block((at - kt + 1,) + (1,) * (kt - 1))]
    tails += [tail_random() for _ in range(6)]
    tails = list(dict.fromkeys(tails))
    cond = tail_span(kt, at) < 2 * (2 ** A + 3 ** K)
    say('full alphabet bound', K, A, 'prefix type', kp, ap, 'tail type', kt, at, 'passes', cond)
    if not cond:
        continue
    for m in (2, 3, 5, 13, 29):
        labels = [0, 1] + [rng.randrange(len(tails)) for _ in range(m - 2)]
        r = supplier(P, tails, labels)
        records.append(r)
        tested += 1
        if m == 29:
            say('literal example', K, A, 'blocks', m, 'zeros', r['zero_count'], 'band', r['near_nonzero_count'], 'mass', r['sample']['mass'])
P = block((1, 2, 2))
tails = [block((1, 2)), block((2, 1))]
for m in (2, 5, 25):
    r = supplier(P, tails, [0] * (m - 1) + [1])
    records.append(r)
    tested += 1
say('whole-source literal constructions', tested, 'all passed')
pure = 0
for V in tails:
    W = cat(P, V)
    for m in (2, 5, 25):
        full = block(W.word * m)
        require(full.fixed == W.fixed, 'pure fixed point')
        x = full.fixed
        y = F(P.Q * x + P.b, P.T)
        u, v = bezout_prefix(P)
        require(u * (y - y) + v * (x - x) == 0, 'pure exact zero fibre')
        pure += 1
say('pure-repetition zero controls', pure)
controls = [(3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]), (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27]), (3, 1, [1])]
native = zero = 0
for q, c, base in controls:
    n = len(base)
    exps = []
    for i, x in enumerate(base):
        ratio = (q * x + c) // base[(i + 1) % n]
        require(ratio > 0 and ratio & ratio - 1 == 0, 'native exponent')
        exps.append(ratio.bit_length() - 1)
    for rep in (1, 2, 3, 5):
        xs = base * rep
        w = exps * rep
        L = len(xs)
        for k in range(1, min(2 * n, L) + 1):
            for i in range(L):
                P = tuple((w[(i + j) % L] for j in range(k)))
                T = 2 ** sum(P)
                Q = q ** k
                u = pow(Q, -1, T)
                if u > T // 2:
                    u -= T
                v = (1 - u * Q) // T
                for j in range(i + 1, L):
                    if tuple((w[(j + t) % L] for t in range(k))) != P:
                        continue
                    value = u * (xs[(j + k) % L] - xs[(i + k) % L]) + v * (xs[j] - xs[i])
                    require(T * value == xs[j] - xs[i], 'native common-prefix division')
                    require(value % 2 == 0 and (value == 0 or abs(value) >= 2), 'native strict band')
                    native += 1
                    zero += value == 0
say('native common-prefix candidates', native, 'zeros', zero, 'nonzero strict band 0')
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
output_stem.with_suffix('.json').write_text(json.dumps(records, indent=2) + '\n')
