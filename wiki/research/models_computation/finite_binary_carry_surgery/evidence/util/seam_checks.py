"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from util.arithmetic import require
from util.balanced_words import compare, returns
from util.pair_graph import evaluate, seam_graph, step
from util.seam_words import cycles


def coboundary(maximum, m=3, s=1, ell=2, kt=1, orientation=1):
    """Solve F(x)-F(Tx)=orientation*(ell*parity(x)-kt) below maximum.

    Raises on any nonzero-weight internal cycle. Escape vertices get F=0;
    each zero-weight cycle gets F=0 at its first discovered vertex.
    """
    f = {}
    weight = lambda x: orientation * (ell * (x % 2) - kt)
    for root in range(1, maximum):
        if root in f:
            continue
        walk = []
        seen = {}
        x = root
        while 0 < x < maximum and x not in f and (x not in seen):
            seen[x] = len(walk)
            walk.append(x)
            x = step(x, s, m)
        if x in seen:
            first = seen[x]
            cycle = walk[first:]
            require(sum(map(weight, cycle)) == 0, 'Nonzero-weight bounded cycle')
            f[x] = 0
            for a in cycle[:-1]:
                f[step(a, s, m)] = f[a] - weight(a)
            walk = walk[:first]
        elif not 0 < x < maximum:
            f[walk.pop()] = 0
        for a in reversed(walk):
            f[a] = weight(a) + f[step(a, s, m)]
    for x in range(1, maximum):
        y = step(x, s, m)
        if 0 < y < maximum:
            require(f[x] - f[y] == weight(x), 'Coboundary edge equality')
    return f


def rank_control(source, m, s, terminal):
    p = len(source)
    ell, kt = (len(terminal), sum(terminal))
    unscaled = ell * sum((n % 2 for n in source)) - kt * p
    orientation = 1 if unscaled > 0 else -1
    e = abs(unscaled)
    w = [orientation * (ell * (n % 2) - kt) for n in source]
    h = [0]
    for bit in w:
        h.append(h[-1] + bit)
    f = coboundary(max(source), m, s, ell, kt, orientation)
    vertices, g = seam_graph(source, s, True, m, terminal)
    r = [p * f[x] + p * h[i] - e * i for i, x in vertices]
    checks = 0
    for u, edges in enumerate(g):
        for v, label in edges:
            advance = 0 if label == 'I' else 1 if label == 'M' else ell
            require(r[u] - r[v] == e * advance, 'Explicit rank equality')
            checks += 1


def return_checks():
    checked = 0
    for p in range(1, 10):
        for word in product((0, 1), repeat=p):
            for i in range(p):
                exact = dict(returns(word, i))
                brute = {}
                h = 0
                for length in range(1, p * p + 2 * p + 1):
                    h += 2 * word[(i + length - 1) % p] - 1
                    if not h:
                        brute.setdefault((i + length) % p, length)
                require(exact == brute, 'All-repetition balanced endpoint formula')
                checked += 1

    require(checked == 8194, 'Complete word-phase coverage through length nine')


def decode_witness(source, target, hit, s):
    out = []
    source_count = 0
    i, j = hit['walk'][0][:2]
    start = (i, j)
    for ii, jj, kind, length in hit['walk']:
        require((ii, jj) == (i, j), 'Adjacent seam endpoints')
        require(target[j] < source[i], 'Strict seam height')
        if kind == 'M':
            require(length == 1 and source[i] % 2 == target[j] % 2, 'Matching parity')
        elif kind == 'I':
            require(
                sum(
                    (2 * (target[(j + a) % len(target)] % 2) - 1 for a in range(length))
                )
                == 0,
                'Balanced output block',
            )
        else:
            require(
                sum(
                    (2 * (source[(i + a) % len(source)] % 2) - 1 for a in range(length))
                )
                == 0,
                'Balanced source block',
            )
        if kind != 'D':
            out.extend((target[(j + a) % len(target)] for a in range(length)))
            j = (j + length) % len(target)
        if kind != 'I':
            i = (i + length) % len(source)
            source_count += length
    require((i, j) == start, 'Closed seam walk')
    require(source_count == hit['q'] * len(source), 'Source winding')
    require(len(out) == hit['r'] * len(target), 'Output winding')
    require(max(out) < max(source), 'Full output maximum')
    require(
        all((step(x, s) == out[(j + 1) % len(out)] for j, x in enumerate(out))),
        'Literal integer closure',
    )
    return out


def balanced_repair():
    s = 13
    cs = cycles(2786, 3, s)
    source = next((c for c in cs if min(c) == 131))
    target = next((c for c in cs if min(c) == 211))
    old = evaluate(source, s, True)
    require(not old['positive_winding'], 'Full integer pair graph has no descent')
    require((old['states'], old['edges']) == (24633, 35285), 'Complete pair graph size')
    hit = compare(source, target, True)
    require(hit is not None, 'Balanced repair')
    out = decode_witness(source, target, hit, s)
    require(len(out) == 24, 'Three complete target copies')
    require(
        (len(source), sum((n % 2 for n in source)), hit['q'], hit['r'])
        == (24, 15, 1, 3),
        'Repair types',
    )
    cs = cycles(2128, 3, 59)
    source = next((c for c in cs if min(c) == 133))
    target = next((c for c in cs if min(c) == 221))
    require(compare(source, target) is None, 'Pair exclusion for short witness')
    hit = compare(source, target, True)
    require(hit is not None, 'Short balanced witness')
    decode_witness(source, target, hit, 59)


def balanced_scope_failure():
    cs = cycles(35078, 3, 283)
    source = next((c for c in cs if min(c) == 821))
    target = next((c for c in cs if min(c) == 53))
    require(min(source) > 2 * 283 and max(target) < max(source), 'Scope-failure bounds')
    require(2 * sum((n % 2 for n in target)) > len(target), 'Positive target excess')
    require(
        compare(source, target, True) is None,
        'Strict-seam class is not all lower cycles',
    )


def last_visit(word, height):
    p = len(word)
    excess = 2 * sum(word) - p
    require(excess > 0, 'Positive excess normal form')
    h = 0
    candidates = []
    for i, bit in enumerate(word):
        if (height - h) % excess == 0:
            candidates.append(i + p * ((height - h) // excess))
        h += 2 * bit - 1
    return max(candidates)


def normal_form_checks():
    words = [
        w for p in range(1, 7) for w in product((0, 1), repeat=p) if 2 * sum(w) > p
    ]
    checked = 0
    for a in words:
        ea = 2 * sum(a) - len(a)
        for b in words:
            eb = 2 * sum(b) - len(b)
            n = ea * eb // gcd(ea, eb)
            sa = sb = 0
            for h in range(n):
                i, j = (last_visit(a, h), last_visit(b, h))
                ii, jj = (last_visit(a, h + 1), last_visit(b, h + 1))
                require(a[i % len(a)] == b[j % len(b)] == 1, 'Last exits match ones')
                require(ii > i and jj > j, 'Ordered last exits')
                for word, start, end in ((a, i + 1, ii), (b, j + 1, jj)):
                    value = 0
                    for t in range(start, end):
                        value += 2 * word[t % len(word)] - 1
                        require(value >= 0, 'Dyck gap')
                    require(value == 0, 'Balanced last-exit gap')
                sa += ii - i
                sb += jj - j
            require(
                sa == len(a) * (n // ea) and sb == len(b) * (n // eb),
                'Normal-form windings',
            )
            checked += 1

    require(checked == 2401, 'Complete positive-excess word pairs through length six')


def unit_boundary_tests():
    f = coboundary(10000)
    require(
        [f[n] for n in (6, 7, 8)] == [-2, -1, -3], 'Unit nonmonotone coboundary fixture'
    )
    for n in (6, 7, 8, 26, 27, 28):
        x = n
        total = 0
        while x != 1:
            require(0 < x < 10000, 'Unit fixture remains bounded')
            total += 2 * (x % 2) - 1
            x = step(x, 1)
        require(total == f[n], 'Terminal-normalized signed height')
    balanced = {}
    final_height = {}
    for start in (27, 28):
        x = start
        h = 0
        balanced[start] = []
        while x != 1:
            h += 2 * (x % 2) - 1
            x = step(x, 1)
            if h == 0:
                balanced[start].append(x)
        final_height[start] = h
        require(h not in (0, -1), 'No later return during the terminal 10 word')
    require(balanced == {27: [], 28: [17, 13, 10, 8]}, 'All-length dead boundary state')
    sw = [1, 1, 1, 0, 0]
    p = len(sw)
    e = 2 * sum(sw) - p
    h = [0]
    for bit in sw:
        h.append(h[-1] + 2 * bit - 1)
    r = lambda i, x: p * f[x] + p * h[i] - e * i
    checked = 0
    for i, bit in enumerate(sw):
        for x in range(1, 10000):
            y = step(x, 1)
            if 0 < y < 10000 and x % 2 == bit:
                require(r(i, x) - r((i + 1) % p, y) == e, 'Unit test-word match rank')
                checked += 1
            for j, length in returns(sw, i):
                require(
                    r(i, x) - r(j, x) == e * length, 'Arbitrary balanced deletion rank'
                )
                checked += 1
    for m, s, minimum, terminal in ((3, -1, 5, (1,)), (5, 1, 17, (1, 1, 0, 0, 0))):
        source = next((c for c in cycles(200, m, s) if min(c) == minimum))
        rank_control(source, m, s, terminal)


def contraction_controls():
    for n in range(1, 10001):
        require(
            step(n, 1) <= n * (2 if n % 2 else Fraction(1, 2)),
            'Unit signed-height bound',
        )
    require(step(step(83, 1, 5), 1, 5) == 104 > 83, 'Native 5x+1 balanced expansion')
    from util.seam_words import trace

    large = trace([1, 1, 1, 0, 0])
    small = trace([1, 1, 0, 0])
    require(large[0] == Fraction(19, 5) and min(large) > 1, '19/5 rational control')
    require(
        small[0] == Fraction(5, 7) and small[1] / small[0] > 2, '5/7 rational control'
    )
