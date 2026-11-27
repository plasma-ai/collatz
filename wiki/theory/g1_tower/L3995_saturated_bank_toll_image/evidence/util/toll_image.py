"""Exact toll image, rank-two l1 minimum, and finite-realizer first tests."""
from checks import require
from pathlib import Path
import sys, json, math
from fractions import Fraction as Q
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
from toll_kernel import anchors, cumulative, tm_blocks, random_blocks

def egcd(a, b):
    oa, ob = (a, b)
    x0, x1, y0, y1 = (1, 0, 0, 1)
    while b:
        q, a, b = (a // b, b, a % b)
        x0, x1, y0, y1 = (x1, x0 - q * x1, y1, y0 - q * y1)
    require(x0 * oa + y0 * ob == a, 'x0 * oa + y0 * ob == a')
    return (a, x0, y0)

def kernel(row):
    n = len(row)
    cols = [[int(i == j) for i in range(n)] for j in range(n)]
    g = row[0]
    for j in range(1, n):
        h, p, q = egcd(g, row[j])
        old, new = (cols[0], cols[j])
        cols[0] = [p * x + q * y for x, y in zip(old, new)]
        cols[j] = [-(row[j] // h) * x + g // h * y for x, y in zip(old, new)]
        g = h
    require(all((sum((x * y for x, y in zip(row, c))) == 0 for c in cols[1:])), 'all((sum((x * y for x, y in zip(row, c))) == 0 for c in cols[1:]))')
    return cols[1:]

def exact_min_3(C, a):
    K = fmpz_mat(kernel(C)).lll()
    x, y = ([int(K[i, j]) for j in range(3)] for i in range(2))
    dot = lambda u, v: sum((c * d for c, d in zip(u, v)))
    while True:
        if dot(y, y) < dot(x, x):
            x, y = (y, x)
        den = dot(x, x)
        num = dot(x, y)
        k = (2 * num + den) // (2 * den)
        if not k:
            break
        y = [v - k * u for u, v in zip(x, y)]
    g00, g01, g11 = (dot(x, x), dot(x, y), dot(y, y))
    disc = g00 * g11 - g01 * g01
    cand = [v for v in (x, y) if dot(v, a)]
    best = min(cand, key=lambda v: sum(map(abs, v)))
    H = sum(map(abs, best))
    maxk = math.isqrt(H * H * g00 // disc)
    for k in range(-maxk, maxk + 1):
        r = H * H * g00 - disc * k * k
        if r < 0:
            continue
        root = math.isqrt(r)
        lo = -((root + g01 * k) // g00)
        hi = (root - g01 * k) // g00
        options = {lo, hi, 0, 1, -1}
        for xi, yi in zip(x, y):
            if xi:
                m = -k * yi // xi
                options.update((m - 1, m, m + 1, m + 2))
        for m in list(options):
            options.update((m - 1, m + 1))
        for m in options:
            if not lo <= m <= hi:
                continue
            v = [m * xi + k * yi for xi, yi in zip(x, y)]
            if dot(v, a) and sum(map(abs, v)) < sum(map(abs, best)):
                best = v
    return dict(vector=best, l1=sum(map(abs, best)), n=dot(best, a), maxk=maxk)

def test_window(cum, t1, r):
    W = cum[t1:t1 + r]
    N1, S1 = (W[0]['N'], W[0]['S'])
    C = [w['C'] for w in W]
    a = [3 ** (w['S'] - S1) for w in W]
    B = [(c - C[0] * ai) // 2 ** N1 for c, ai in zip(C, a)]
    require(all((c == C[0] * ai + 2 ** N1 * bi for c, ai, bi in zip(C, a, B))), 'all((c == C[0] * ai + 2 ** N1 * bi for c, ai, bi in zip(C, a, B)))')
    gb = math.gcd(*B)
    gc = math.gcd(*C)
    image = 2 ** N1 * gb // gc
    K = kernel(C)
    found = math.gcd(*(sum((x * y for x, y in zip(k, a))) for k in K))
    require(image == found, 'image == found')
    dual = []
    for j, w in enumerate(W[:-1]):
        Cjr = (C[-1] - 3 ** (W[-1]['S'] - w['S']) * w['C']) // 2 ** w['N']
        dual.append(Q(2 ** (w['N'] - N1) * Cjr, 3 ** (W[-1]['S'] - w['S'])))
    lower = Q(image // 2 ** N1 * C[-1], a[-1]) / max(dual)
    out = dict(t1=t1, r=r, N1=N1, image_extra=gb // gc, lower_num=lower.numerator, lower_den=lower.denominator, lower_excludes_consumer=lower ** (r + 1) >= 2 ** N1)
    if r == 3:
        e = exact_min_3(C, a)
        require(Q(e['l1']) >= lower, "Q(e['l1']) >= lower")
        out.update(e)
        out['n_multiple'] = e['n'] // image
        out['min_excludes_consumer'] = e['l1'] ** (r + 1) >= 2 ** N1
    return out
out = {}
for name, blocks in [('tm', tm_blocks(60)), ('rand1', random_blocks(60, 1)), ('rand2', random_blocks(60, 7))]:
    cum = cumulative(anchors(blocks), 0)
    rows = [test_window(cum, t1, r) for t1 in (5, 15, 30) for r in (3, 5, 8, 12)]
    out[name] = rows
    for z in rows:
        print(name, z['t1'], z['r'], 'image_extra', z['image_extra'], 'lower_reject', z['lower_excludes_consumer'], 'exact_log2', math.log2(z['l1']) if 'l1' in z else None, 'n/image', z.get('n_multiple'), flush=True)
rows = [dict(D=2, K=5, A=3), dict(D=3, K=5, A=3)]
cum = cumulative(rows, 0)
C = [w['C'] for w in cum[1:]]
a = [1, 27]
img = math.gcd(*(sum((x * y for x, y in zip(k, a))) for k in kernel(C)))
require(C == [3, 177] and img == 32, 'C == [3, 177] and img == 32')
rows = [dict(D=2, K=4, A=1), dict(D=3, K=5, A=3)]
cum = cumulative(rows, 0)
C = [w['C'] for w in cum[1:]]
a = [1, 27]
img = math.gcd(*(sum((x * y for x, y in zip(k, a))) for k in kernel(C)))
require(C == [1, 75] and img == 48, 'C == [1, 75] and img == 48')
out['image_counterexample'] = dict(C=C, a=a, N1=4, image=img)
m0 = next((m for m in range(1, 128, 2) if (81 * m + 1) % 128 == 64))
realizers = []
for z in (0, 1, 100, 10 ** 10):
    m = m0 + 128 * z
    mp = (81 * m + 1) // 64
    x = 16 * m - 1
    cur = x
    word = []
    for _ in range(4):
        word.append(cur % 2)
        cur = (3 * cur + 1) // 2
    word.append(cur % 2)
    cur //= 2
    require(word == [1, 1, 1, 1, 0] and cur == 32 * mp - 1 and (math.gcd(m, mp) == 1), 'word == [1, 1, 1, 1, 0] and cur == 32 * mp - 1 and (math.gcd(m, mp) == 1)')
    realizers.append(dict(m=m, next_m=mp, x=x, gcd=math.gcd(m, mp)))
out['finite_realizers'] = realizers
(OUTPUT / 'toll_audit.json').write_text(json.dumps(out, indent=2))
