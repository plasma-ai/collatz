"""Literal coefficients, dilute words, and complete native coordinate lists."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from relative_core import rational_cycle
from pathlib import Path
from math import prod
out = []

def say(*args):
    s = ' '.join(map(str, args))
    out.append(s)
    print(s, flush=True)
for w in ((1, 2, 2), (1, 1, 3)):
    D = block(w).D
    xs = rational_cycle(list(w))
    if w == (1, 2, 2):
        N = block(w[2:] + w[:2]).b - block(w).b
        require(N == 6 and 0 < abs(N) < 2 * D, 'first literal calibration')
        v = (-1, 0, 1)
    else:
        q = (xs[0] + 1) / 8
        v = (3, -2, 0, 1)
        N = D * (3 * xs[0] - 2 * xs[1] + q)
        require(N == -2 and 0 < abs(N) < 2 * D, 'quotient calibration')
    require(sum(v) % 2 == 0, 'calibration coefficient parity')
    say('literal calibration', w, 'N', N, 'D', D, 'vector', v, 'mass', sum(map(abs, v)))
checked = 0
above = 0
for k in range(2, 101):
    a = (3 ** k).bit_length()
    w = (1,) * (k - 1) + (a - k + 1,)
    B = block(w)
    N0 = B.b
    N1 = block(w[1:] + w[:1]).b
    bs = [block(w[:1]), block(w[1:])]
    hs = [N1, N0]
    es = [absolute_edge(bs[0], h=hs[0], hn=hs[1]), absolute_edge(bs[1], h=hs[1], hn=hs[0])]
    require(all((e is not None for e in es)), 'dilute contraction')
    p = F(N0 * N1, B.D)
    require(all((e['lo'] < p < e['hi'] for e in es)) and any((e['c'] for e in es)), 'dilute absolute certificate')
    x = F(N0, B.D)
    r = 2 * (x // 2) + 1
    coeff = (1 + 3 * r, -2 * r)
    N = coeff[0] * N0 + coeff[1] * N1
    require(0 < abs(N) < B.D and N % 2 == 0, 'literal dilute residual')
    require(sum(map(abs, coeff)) <= 5 * x + 6 and sum(coeff) % 2 == 0, 'literal cost/parity')
    checked += 1
    above += x > 1
say('dilute finite calibration', checked, 'lengths 2..100; all rotations >1 cases', above)
controls = [(3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)), (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3)), (3, 1, (2,))]
count = 0
for q, c, w0 in controls:
    for rep in (1, 2, 3, 5):
        w = w0 * rep
        K = len(w)
        xs = rational_cycle(list(w), q, c)
        values = list(xs)
        for s in range(K):
            if w[(s - 1) % K] <= 1:
                continue
            k = 1
            while w[(s + k - 1) % K] == 1:
                k += 1
            z = ((q - 2) * xs[s] + c) / 2 ** k
            values.append(z)
        require(all((x.denominator == 1 and x.numerator > 0 and x.numerator % 2 for x in values)), 'complete native odd list')
        v0, v1 = (values[1].numerator, -values[0].numerator)
        require((v0 + v1) % 2 == 0 and v0 * values[0] + v1 * values[1] == 0, 'native exact-zero fibre')
        count += 1
    say('complete native lists and zero fibre', q, c, w0, 'repetitions 1,2,3,5')
say('complete native list count', count)
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
