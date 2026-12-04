"""The source-integrality repair: add the odd contraction-denominator class."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from itertools import product
from pathlib import Path
from random import Random
import json
out = []
data = []

def say(*args):
    s = ' '.join(map(str, args))
    out.append(s)
    print(s, flush=True)
total = 0
for x in range(1, 300, 2):
    for k in range(1, 13):
        w, xs = orbit(x, k)
        u = block(w)
        for h, hn in product((1, 3, 5, 7), repeat=2):
            e = absolute_edge(u, h=h, hn=hn)
            if e is None:
                continue
            d = hn * xs[-1] - h * x
            require(d % e['mod'] == e['c'], 'absolute class on integer edge')
            total += 1
say('absolute class finite integer edge checks', total)
for k, a in ((3, 5), (4, 7), (5, 8), (6, 10), (7, 12), (8, 13), (9, 15), (10, 16)):
    es = [absolute_edge(block(w)) for w in compositions(a, k)]
    lo = max((e['lo'] for e in es))
    hi = min((e['hi'] for e in es))
    zeros = sum((e['c'] == 0 for e in es))
    require(lo < 0 < hi and zeros == 0, ('uniform alphabet', k, a))
    say('absolute alphabet', k, a, 'n', len(es), 'interval', str(lo), str(hi), 'zero classes', zeros)
    data.append(dict(kind='alphabet', k=k, a=a, n=len(es), lo=str(lo), hi=str(hi), zeros=zeros))

def general_absolute(w, h, hn, q, c):
    B = A = 0
    for e in w:
        B = q * B + c * 2 ** A
        A += e
    T = 2 ** A
    Q = q ** len(w)
    H = T * h - Q * hn
    if H <= 0:
        return None
    cl = hn * B * pow(T, -1, H) % H
    if cl % 2:
        cl += H
    p = F(B * h * hn, H)
    al = F(T * h + Q * hn, H)
    M = 2 * H
    np = cl if cl else M
    nn = cl - M if cl else -M
    return (p - al * np / 2, p - al * nn / 2, cl, p)
controls = [(3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)), (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3)), (3, 1, (2,))]
cnt = 0
for q, c, w0 in controls:
    for rep in (1, 2, 3, 5):
        w = w0 * rep
        for j in range(1, len(w)):
            for h, hn in product((1, 3, 5, 7, 9), repeat=2):
                e = general_absolute(w[:j], h, hn, q, c)
                f = general_absolute(w[j:], hn, h, q, c)
                if e is None or f is None:
                    continue
                ok = max(e[0], f[0]) < min(e[1], f[1]) and (e[2] != 0 or f[2] != 0 or e[3] != f[3])
                require(not ok, ('false absolute control', q, c, w, j, h, hn))
                cnt += 1
say('absolute native contracting checks', cnt, 'successes 0')
for n in (165, 235, 257):
    w, xs = orbit(n, 17)
    u = block(w)
    e = absolute_edge(u)
    require(u.a == 27, 'thin witness')
    d = xs[-1] - n
    require(e['c'] == d % e['mod'], 'witness class')
    endpoint = F(n + xs[-1], 2)
    if d > 0:
        require(e['lo'] == endpoint, 'rising endpoint')
    else:
        require(e['hi'] == endpoint, 'falling endpoint')
    say('absolute center obstruction', n, xs[-1], 'word', w, 'window', e['lo'], e['hi'])
    data.append(dict(kind='center_failure', start=n, end=xs[-1], word=w, lo=str(e['lo']), hi=str(e['hi'])))
u = block((1, 1, 2, 1, 1, 3, 3))
v = block((4, 1, 2, 1, 1, 1, 2))
for look in (False, True):
    es = [absolute_edge(b, bn if look else None) for b, bn in product((u, v), repeat=2)]
    lo = max((e['lo'] for e in es))
    hi = min((e['hi'] for e in es))
    require(lo < hi, 'collision repaired')
    say('integer-difference collision unit-weight absolute repair, lookahead', look, 'window', lo, hi)
u, v = (block((1,)), block((2,)))
for dep in range(11):
    C, E = (v, u) if u.D < 0 else (u, v)
    if dep >= 9:
        hit = None
        for hn in range(1, 10001, 2):
            h = C.Q * hn // C.T + 1
            if h % 2 == 0:
                h += 1
            if h * E.Q >= hn * E.T:
                continue
            es = [absolute_edge(C, C, h, h), absolute_edge(C, E, h, hn), absolute_edge(E, C, hn, h)]
            lo = max((e['lo'] for e in es))
            hi = min((e['hi'] for e in es))
            if lo < hi:
                hit = (h, hn, str(lo), str(hi))
                break
        require(hit is not None, ('growing weight straddle', dep))
        say('growing weight straddle', dep, hit)
        data.append(dict(kind='straddle_growth', depth=dep, C=C.word, E=E.word, hit=hit))
    uv = cat(u, v)
    if uv.D < 0:
        u = uv
    else:
        v = uv
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
output_stem.with_suffix('.json').write_text(json.dumps(data, indent=2) + '\n')
