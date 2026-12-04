"""Native first-run folds, exact paired words and guarded pair transitions."""
import json
from fractions import Fraction as F
from pathlib import Path

from .blocks import block, prefix_data, require, v2
from .inverse_envelope import smaller_ancestor


def iterate(n, steps, c=1):
    vals = []
    for _ in range(steps):
        a = v2(3*n+c)
        n = (3*n+c) >> a
        vals.append(a)
    return n, vals


def fold(x, c=1):
    r = v2(x+c)
    u = (x+c) >> r
    b = v2(3**r*u-c)
    y = (3**r*u-c) >> b
    if r == 1:
        p, incoming = y, 0
    elif b >= 2:
        p, incoming = (3*x-c)//(8 if r == 2 else 4), r-1
    else:
        p, incoming = x, r
    require(p > 0 and p % 2 == 1, 'positive odd companion')
    yy, vals = iterate(x, r, c)
    require(yy == y and vals == [1]*(r-1)+[b+1], 'native first run')
    require(iterate(p, incoming, c)[0] == y, 'native source fold')
    if r == 1 or b >= 2:
        require(p < x, 'strict source fold')
        native = block(x, 3, c)
        require(native.t >= r, 'run contained in actual first block')
        require(iterate(p, incoming+native.t-r, c)[0] == native.end,
                'same actual first boundary')
    else:
        require(2**(r+1)*y+c*(2**r-3**r) == 3**r*x, 'plateau lower bound')
        if x < 128:
            require(smaller_ancestor(y, x, r, 3, c) is None, 'complete plateau query')
    return dict(r=r, b=b, strict=p < x, incoming=incoming)


def fold_checks(quick=False):
    limit = 1024 if quick else 8192
    panels = []
    for c in (1, -1):
        rows = [fold(x, c) for x in range(3, limit, 2)]
        require(sum(row['strict'] for row in rows) == ({1: 383, -1: 384}[c] if quick else 3071),
                'complete signed fold count')
        panels.append(dict(c=c, sources=len(rows), strict=sum(row['strict'] for row in rows)))
    large = 0
    for c in (1, -1):
        for r in (2, 3, 4, 5, 6, 17, 32, 63, 64, 127, 128, 511, 512, 1023, 1024):
            for u in (1, 3, 5, 7, 9, 11, 17, 31, 257):
                fold(2**r*u-c, c)
                large += 1
    originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799,
                 7219136416377236271195, 2**3000-1, 4934522710657]
    retained = []
    for x in originals:
        row = fold(x)
        native = block(x)
        require(native.end >= x, 'retained original does not descend at boundary one')
        row.update(source_bits=x.bit_length(), block_t=native.t)
        retained.append(row)
    require([row['strict'] for row in retained] == [False]*5+[True, True], 'seven first-run tests')
    require(retained[5]['incoming'] == 2999 and retained[5]['block_t'] == 3000,
            'unbounded-depth Mersenne example')
    controls = []
    for x in (5, 17):
        row = fold(x, -1)
        require(not row['strict'] and row['b'] == 1, '3x-1 cycle minimum survives')
        controls.append(dict(d=3, c=-1, x=x, row=row))
    for x in (5, 13, 17, 27):
        native = block(x, 5, 1)
        path = smaller_ancestor(native.end, x, native.t, 5, 1)
        require((path is not None) == (x in (13, 27)), 'native 5x+1 controls')
        controls.append(dict(d=5, c=1, x=x, endpoint=native.end, incoming=path))
    require(fold(27)['b'] == 1, 'target 27 lies on first-run plateau')
    return dict(panels=panels, large=large, originals=retained, controls=controls)


def inverse_path(y, word):
    path = [y]
    for a in word:
        numerator = (path[-1] << a)-1
        require(numerator > 0 and numerator % 3 == 0, 'positive integral inverse')
        path.append(numerator//3)
        require(path[-1] % 2 == 1, 'odd inverse')
    return path


def paired_checks():
    asset = Path(__file__).resolve().parents[1]/'assets'/'paired_inverse_words.json'
    data = json.loads(asset.read_text())
    w, v = data['reference_forward_word'], data['companion_forward_word']
    aa, bb = w[::-1], v[::-1]
    A, C = prefix_data(w, len(w))
    B, E = prefix_data(v, len(v))
    require((len(w), A, C) == (21, 32, 29867872355), 'reference affine coefficients')
    require((len(v), B, E) == (18, 27, 412774729), 'companion affine coefficients')
    x0, dx = 10294074479, 8589934592
    p0, dp = 8685625343, 7247757312
    y0, dy = 25071123377, 20920706406
    require((y0 << A) == 3**len(w)*x0+C and (dy << A) == 3**len(w)*dx,
            'reference progression identity')
    require((y0 << B) == 3**len(v)*p0+E and (dy << B) == 3**len(v)*dp,
            'companion progression identity')
    require(32*p0 == 27*x0+43 and 32*dp == 27*dx, 'exact source improvement')
    gs, ps = inverse_path(y0, aa), inverse_path(y0, bb)
    require(gs[-1] == x0 and ps[-1] == p0 and p0 < x0 and dp < dx, 'native pair')
    cumulative = 0
    slopes = [dy]
    for i, a in enumerate(aa, 1):
        require(a == (1 if gs[i-1] % 3 == 2 else 2), 'reference is greedy')
        cumulative += a
        slopes.append(2**(cumulative+1)*3**(len(w)-i))
    require(all(n > x0 and s > dx for n, s in zip(gs[:-1], slopes[:-1])),
            'proper greedy prefixes exceed original for every parameter')
    require(min(gs[:-1]) == 15441111719 and min(slopes[:-1]) == 12884901888,
            'all-parameter greedy minimum certificate')
    delta, debt = 0, F(0)
    shadows = []
    for i, (a, b) in enumerate(zip(aa, bb), 1):
        delta += b-a
        debt = (2**b*debt+F(2)**delta-1)/3
        require(ps[i] == F(2)**delta*gs[i]+debt, 'exact paired carry transition')
        shadows.append((delta, str(debt)))
    require(shadows[13:18] == [(0, '6'), (0, '4'), (-1, '5/2'),
                               (-1, '3/2'), (-2, '3/4')], 'unsafe zero-deficit pruning witness')
    samples = []
    for k in (0, 1, 2, 3, 7, 31, 255, 2**32, 2**128, 2**512):
        x, p, y = x0+k*dx, p0+k*dp, y0+k*dy
        g, q = inverse_path(y, aa), inverse_path(y, bb)
        require(g[-1] == x and q[-1] == p and p < x == min(g), 'lifted native words')
        require(x.bit_length() > A, 'meeting strictly inside first block')
        native = block(x)
        require(iterate(p, native.t-3)[0] == native.end, 'shorter companion to first boundary')
        samples.append(dict(parameter_bits=k.bit_length(), block_t=native.t,
                            boundary_descends=native.end < x))
    require(block(x0).t == 22 and block(x0).end == 18803342533, 'first finite counterexample')
    require(F(5**3, 2**5) > 1 > F(3**3, 2**5), 'multiplier-specific contraction')
    return dict(reference_word=w, companion_word=v, shadows=shadows, samples=samples)
