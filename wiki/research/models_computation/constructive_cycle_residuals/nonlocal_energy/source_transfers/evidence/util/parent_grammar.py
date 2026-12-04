"""Wronskian-based grammar lift, tested independently of interval enumeration."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from itertools import product
from random import Random
from pathlib import Path
out = []

def say(*s):
    line = ' '.join(map(str, s))
    out.append(line)
    print(line, flush=True)

def check_pair(u, v):
    X = u.b * v.D - v.b * u.D
    require(X == 2 ** (v.a - 1) * 3 ** (u.k - 1), ('Wronskian', u.word, v.word))
    if min(u.D, v.D) < 0:
        return False
    delta = F(X, cat(u, v).D)
    require(0 < delta < 2 ** (v.a - 1), ('gap V', u.word, v.word))
    require(delta < F(2 ** u.a, 6), ('gap U', u.word, v.word))
    pu, pv = (u.fixed, v.fixed)
    au, av = (F(u.T + u.Q, u.D), F(v.T + v.Q, v.D))
    t = (av * pu + au * pv) / (au + av)
    require(2 * (pu - t) / au == delta and 2 * (pv - t) / av == -delta, 'balanced center')
    for b, bn in product((u, v), repeat=2):
        e = edge(b, bn)
        require(e['lo'] < t < e['hi'], ('grammar center', u.word, v.word, b.word, bn.word))
    return True
stack = [(block((1,)), block((2,)), 0)]
valid = []
pairs = 0
while stack:
    u, v, d = stack.pop()
    pairs += 1
    if check_pair(u, v):
        valid.append((u, v))
    if d < 12:
        uv = cat(u, v)
        stack.extend(((u, uv, d + 1), (uv, v, d + 1)))
say('exact Wronskian identities', pairs, 'contracting grammar certificates', len(valid))
rng = Random(963303)
cases = 0
for u, v in rng.sample(valid, 40):
    for _ in range(4):
        n = rng.randrange(2, 10)
        labels = [rng.randrange(2) for _ in range(n)]
        labels[0] = 0
        labels[1] = 1
        word = tuple((e for z in labels for e in (u.word if z == 0 else v.word)))
        B = block(word)
        K = B.k
        D = B.D
        x0 = F(B.b, D)
        require(x0.denominator > 1, 'claimed exclusion')
        r = 2 * (x0 // 2) + 1
        j = word.index(1)
        xj = block(word[j:] + word[:j]).fixed
        jn = (j + 1) % K
        xjn = block(word[jn:] + word[:jn]).fixed
        require(-3 * xj + 2 * xjn == 1, 'literal unit')
        vector = {0: 1}
        vector[j] = vector.get(j, 0) + 3 * r
        vector[jn] = vector.get(jn, 0) - 2 * r
        vector = {i: c for i, c in vector.items() if c}
        N = sum((c * block(word[i:] + word[:i]).b for i, c in vector.items()))
        require(N % 2 == 0 and 0 < abs(N) < D, 'strict original-conductor residual')
        require(sum(vector.values()) % 2 == 0, 'coefficient parity')
        require(len(vector) <= 3 and sum((abs(c) for c in vector.values())) <= 5 * u.fixed + 6, 'mass and support')
        require(max((abs(c) for c in vector.values())) <= 3 * u.fixed + 4, 'height')
        cases += 1
say('complete mixed source / literal-vector checks', cases)
from relative_core import certificate, rational_cycle
control_count = 0
controls = [(3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)), (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3)), (3, 1, (2,))]
for q, c, w0 in controls:
    ntest = 0
    for rep in (1, 2, 3, 5):
        w = list(w0) * rep
        K = len(w)
        vals = rational_cycle(w, q, c)
        require(all((x.denominator == 1 and x.numerator % 2 for x in vals)), 'native source')
        for cut in range(1, K):
            for h, hn in product((1, 3, 5, 7, 9), repeat=2):
                res = certificate(w, [0, cut], [h, hn], 1, q, c)
                require(not (res['contract'] and res['sharp']), ('native false success', q, c, w, cut, h, hn))
                ntest += 1
    control_count += ntest
    say('native', q, c, w0, 'weight-and-cut tests', ntest, 'successes 0')
say('controls total', control_count)
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
