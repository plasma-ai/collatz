"""Author evidence from exact retained inputs; no open supplier is certified."""

import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def v2(n):
    if n <= 0:
        raise ValueError('valuation input must be positive')
    return (n & -n).bit_length() - 1


def rho(word):
    value, prefix = 0, 0
    for e in word:
        value = 3 * value + (1 << prefix)
        prefix += e
    return value


def primitive(word):
    return all(word != word[k:] + word[:k] for k in range(1, len(word)))


def rotate(seq, cut):
    return seq[cut:] + seq[:cut]


def compositions(total, length):
    for cuts in itertools.combinations(range(1, total), length - 1):
        points = (0,) + cuts + (total,)
        yield tuple(points[j + 1] - points[j] for j in range(length))


def cycle(word, d=1):
    den = (1 << sum(word)) - 3 ** len(word)
    need(den > 0 and min(word) >= 1, 'positive literal rational cycle domain')
    x = F(d * rho(word), den)
    values = []
    for e in word:
        values.append(x)
        x = (3 * x + d) / (1 << e)
    need(x == values[0], 'rational closure')
    need(all(x > 0 and x.numerator % 2 and x.denominator % 2 for x in values),
         'positive odd rational values')
    return values


def profile(word):
    t, a = len(word) // 2, sum(word) // 2
    need(len(word) == 2 * t and sum(word) == 2 * a, 'even-even word')
    ww = word + word
    h = [sum(ww[i:i + t]) - a for i in range(2 * t)]
    need(all(h[i + t] == -h[i] for i in range(t)), 'antiperiodic height')
    m = [min(x, 0) for x in h]
    alpha = [word[i] + m[(i + 1) % (2 * t)] - m[i] for i in range(t)]
    H = list(map(abs, h[:t]))
    beta = [alpha[i] + H[(i + 1) % t] - H[i] for i in range(t)]
    need(min(alpha + beta) >= 1 and sum(alpha) == sum(beta) == a,
         'positive normalized half words')
    return t, a, h, alpha, H


def coordinates(word, d=1):
    t, a, h, alpha, H = profile(word)
    x = cycle(word, d)
    R = [(1 << max(-h[i], 0)) * x[i] for i in range(t)]
    T = [(1 << max(h[i], 0)) * x[i + t] for i in range(t)]
    S, U = [r + z for r, z in zip(R, T)], [r - z for r, z in zip(R, T)]
    for i in range(t):
        need((1 << alpha[i]) * S[(i + 1) % t] == 3 * S[i] + d * (1 + (1 << H[i])),
             'normalized S recurrence')
    return t, a, alpha, H, S, U


def returns(alpha, H, S, d=1):
    edges = {}
    t = len(alpha)
    for start in range(1, S[0]):
        r = start
        for i, e in enumerate(alpha):
            if v2(r) > H[i]:
                break
            num = 3 * r + d * (r & -r)
            if num % (1 << e):
                break
            r = num >> e
            if not 0 < r < S[(i + 1) % t]:
                break
        else:
            if v2(r) <= H[0]:
                edges[start] = r
    return edges


def strip_lifts(alpha, H, word):
    need(len(alpha) == len(word) and sum(alpha) == sum(word), 'target cell')
    delta = [0]
    for e, f in zip(alpha, word):
        delta.append(delta[-1] + f - e)
    lo = max(-z for z in delta[:-1])
    hi = min(h - z for h, z in zip(H, delta[:-1]))
    return [[q + z for z in delta] for q in range(lo, hi + 1)]


def audit_order(case):
    w, cut, paths = case['word'], case['cut'], case['paths']
    need(primitive(w), 'primitive order-control word')
    t, a, al, H, sums, diffs = coordinates(w)
    need(3 ** t < 1 << a < 1 << (2 * t), 'order-control subcritical cell')
    need(all(s.denominator == 1 for s in sums), 'ordinary S in order control')
    need(any(u.denominator != 1 for u in diffs), 'nonordinary U in order control')
    al, H, S = rotate(al, cut), rotate(H, cut), rotate(list(map(int, sums)), cut)
    S.append(S[0])
    need(len(set(H)) > 1, 'nonconstant order-control height')
    for path in paths:
        need(len(path) == t + 1, 'complete order-control path')
        for i, r in enumerate(path):
            need(0 < r < S[i] and v2(r) <= H[i % t], 'integer strip vertex')
            need((r >> v2(r)) > 1, 'all odd parts nontrivial')
            if i < t:
                need((1 << al[i]) * path[i + 1] == 3 * r + (r & -r), 'literal strip edge')
                need(al[i] + v2(path[i + 1]) - v2(r) >= 1, 'positive target exponent')
    R, T = paths
    need(R[0] < T[0] and R[-1] > T[-1], 'complete return reversal')
    prefix, defect = 0, 3 ** t * (T[0] - R[0])
    for j, e in enumerate(al):
        defect += 3 ** (t - 1 - j) * (1 << prefix) * ((T[j] & -T[j]) - (R[j] & -R[j]))
        prefix += e
    need(defect == (1 << a) * (T[-1] - R[-1]) < 0, 'exact return defect')
    graph = returns(al, H, S[:-1])
    longest = 0
    for start in graph:
        r, seen = start, set()
        while r in graph:
            need(r not in seen, 'acyclic unit order-control graph')
            seen.add(r)
            r = graph[r]
        longest = max(longest, len(seen))
    need(len(graph) == case['return_edges'], 'complete graph edge count')
    need(longest == case['max_return_lifetime'], 'complete graph longest path')
    if case['label'] == 'reset_order':
        need(al[-1] > H[-1], 'reset-cut control')
    if case['label'] == 'initial_complement_order':
        need(R[0] + T[0] == S[0] and R[1] + T[1] != S[1], 'initial but not full complementarity')
    print(f"{case['label']}: {len(graph)} return edges, lifetime {longest}, defect {defect}")


def rebuild(alpha, H, signs):
    t = len(alpha)
    h = [s * z for s, z in zip(signs, H)]
    h += [-z for z in h]
    m = [min(z, 0) for z in h]
    word = [alpha[i % t] + m[i] - m[(i + 1) % (2 * t)] for i in range(2 * t)]
    return word if min(word) >= 1 else None


def legal_twins(word):
    t, a, h, alpha, H = profile(word)
    support = [i for i in range(t) if H[i]]
    out = []
    for ss in itertools.product((-1, 1), repeat=len(support)):
        s = [0] * t
        for i, sign in zip(support, ss):
            s[i] = sign
        twin = rebuild(alpha, H, s)
        if twin is not None:
            out.append(twin)
    return out


def sign_tests(inputs):
    need(all(rebuild([1, 2, 2], [1, 2, 2], s) is None
             for s in itertools.product((-1, 1), repeat=3)), 'inconsistent forced sign circle')
    w = inputs['twin59_word']
    need(primitive(w), 'primitive forcing-59 lower source')
    vals = cycle(w, 59)
    need(vals == [355, 281, 451, 353, 559, 217], 'forcing-59 exact lower cycle')
    twins = legal_twins(w)
    need(len(twins) == 4, 'all four forcing-59 legal sign assignments')
    proper = [z for z in twins if z not in (w, rotate(w, 3))]
    need(len(proper) == 2, 'all proper forcing-59 twins')
    need(all(all(x.denominator == 1 for x in cycle(z, 59)) and min(cycle(z, 59)) == 221
             for z in proper), 'every proper ordinary twin increases minimum')
    w = inputs['rotation_word']
    t, a, h, alpha, H = profile(w)
    need(primitive(w) and a < 2 * t, 'primitive subcritical rotation control')
    s = [-1, -1, -1, 1, 1, 1]
    need(rebuild(alpha, H, s) == rotate(w, 9), 'proper first-block flip is rotation nine')
    need(len(legal_twins(w)) == 4, 'two independent rotation-control blocks')
    need(all(x.denominator == 1 for x in cycle(w, 8765)), 'ordinary forcing-8765 cycle')
    for length, total, expected in ((6, 10, 126), (3, 5, 6)):
        words = list(compositions(total, length))
        need(len(words) == expected, 'complete empty-cell word count')
        den = (1 << total) - 3 ** length
        need(all(rho(z) % den for z in words), 'empty unit full or half cell')
    profiles = []
    for w in ([1, 1, 4, 2, 1, 1], [1, 2, 1, 1, 3, 2]):
        t, a, alpha, H, S, U = coordinates(w)
        need(S[0] * ((1 << a) - 3 ** t) == 77, 'same scalar F_D')
        profiles.append((alpha, H))
    need(profiles[0] != profiles[1], 'same scalar need not mean same profile')


def strip_tests(inputs):
    source = inputs['forcing47_word']
    w = rotate(source, 4)
    t, a, alpha, H, S, U = coordinates(w, 47)
    need(all(x.denominator == 1 for x in cycle(w, 47)), 'ordinary forcing-47 source')
    den = (1 << a) - 3 ** t
    half = list(compositions(a, t))
    integral = {v for v in half if 47 * rho(v) % den == 0}
    candidates = {v for v in half if strip_lifts(alpha, H, v)}
    need(len(integral) == 20 and len(candidates) == 312 and len(candidates & integral) == 7,
         'complete forcing-47 target and cut-four strip census')
    target = (2, 2, 1, 2, 2, 2, 1, 2)
    q = [0, 0, 1, 0, 1, 0, 0, 0, 0]
    need(q in strip_lifts(alpha, H, target), 'forcing-47 explicit height lift')
    y = cycle(target, 47)
    need(y == [143, 119, 101, 175] * 2, 'forcing-47 target primitive values')
    need(all(0 < (1 << qi) * yi < si for qi, yi, si in zip(q, y, S)), 'forcing-47 strict strip bounds')
    all_hits, twin_hits = set(), set()
    for cut in range(2 * t):
        wc = rotate(source, cut)
        _, _, h, al, heights = profile(wc)
        all_hits.update(v for v in integral if strip_lifts(al, heights, v))
        if h[0] == 0:
            for twin in legal_twins(wc):
                for v in (tuple(twin[:t]), tuple(twin[t:])):
                    if v in integral:
                        twin_hits.add(v)
    need(all_hits == integral and not twin_hits, 'strip targets exceed zero-cut twin-half targets')
    graph = returns(alpha, H, list(map(int, S)), 47)
    need(sorted(x for x, y in graph.items() if x == y) == [143, 175, 179, 211, 223, 259, 331],
         'forcing-47 graph fixed points')
    need(graph[251] == 439 and graph[439] == 251, 'forcing-47 source two-cycle')
    padded = 0
    for u, z, B in itertools.product(range(1, 5), range(2, 6), ([], [1] * 6, [2, 1, 3])):
        P, Q = [u, 4, 1, z] + B + [7], [u + 1, 3, 1, z] + B + [1]
        v = [u, 3, 3, z - 1] + B + [4]
        _, _, al, heights, sums, _ = coordinates(P + Q)
        lifts = strip_lifts(al, heights, v)
        need([q[0] for q in lifts] == [1, 2], 'L1077 exact legal starting heights')
        yy = cycle(v)
        for q in lifts:
            need(all(0 < (1 << qi) * yi < si for qi, yi, si in zip(q, yy, sums)),
                 'L1077 positive strip bound')
        padded += 1
    need(padded == 48, 'complete declared padded-family sample')
    for j, control in enumerate(inputs['rational_controls']):
        wc = rotate(control['word'], control['cut'])
        _, _, _, al, heights = profile(wc)
        vv = control['target']
        if j == 0:
            v = rotate(vv, 2)
            q = [1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1]
            need(q in strip_lifts(al, heights, v), 'rational (10,16) explicit lift')
            need(cycle(v)[0] == F(294967, 6487), 'rational target remains nonintegral')
        else:
            for cut in range(len(control['word'])):
                _, _, _, al, heights = profile(rotate(control['word'], cut))
                need(all(not strip_lifts(al, heights, rotate(vv, k)) for k in range(len(vv))),
                     'no joint rotation lifts the supplied rational (23,37) target')
    counterfeit = [1, 2, 2, 2, 4, 1, 1, 1, 1, 1]
    _, _, al, heights, sums, diffs = coordinates(counterfeit)
    need(sums == [163, 249, 189, 143, 108], 'ordinary-S counterfeit sum')
    need(all(x.denominator == 499 for x in diffs), 'counterfeit missing ordinary U')
    graph = returns(al, heights, list(map(int, sums)))
    need(len(graph) == 13, 'counterfeit graph domain count')
    for start in graph:
        r, seen = start, set()
        while r in graph:
            need(r not in seen, 'counterfeit unit graph acyclic')
            seen.add(r)
            r = graph[r]


def arc_tests(inputs):
    count = 0
    for control in inputs['arc_controls']:
        w, d = control['word'], control['d']
        t, a, h, _, _ = profile(w)
        for cut in range(2 * t):
            if h[cut] != 0:
                continue
            wc = rotate(w, cut)
            _, _, hh, al, H = profile(wc)
            x = cycle(wc, d)
            for j in range(1, t):
                if hh[j] != 0:
                    continue
                P1, P2, Q1, Q2 = wc[:j], wc[j:t], wc[t:t + j], wc[t + j:]
                s1, s2 = sum(P1), sum(P2)
                need(sum(Q1) == s1 and sum(Q2) == s2, 'zero-cut matching arc totals')
                new = P1 + Q2 + Q1 + P2
                M = (1 << a) + 3 ** t
                expected = x[0] - F(1 << s1, M) * ((1 << s2) * (x[0] - x[t])
                                                                   + 3 ** (t - j) * (x[j] - x[t + j]))
                need(cycle(new, d)[0] == expected, 'exact arc exchange initial value')
                _, _, _, newal, newH = profile(new)
                need((newal, newH) == (al, H), 'arc exchange preserves full profile')
                count += 1
    need(count == 60, 'complete declared zero-cut arc comparison set')


def trajectory(start, t):
    x, path, word = start, [start], []
    for _ in range(t):
        e = v2(3 * x + 1)
        x = (3 * x + 1) >> e
        path.append(x)
        word.append(e)
    return path, word


def boundary_example(inputs):
    t, a, H0 = inputs['boundary_t'], inputs['boundary_a'], inputs['boundary_h0']
    P, p = trajectory(inputs['boundary_starts'][0], t)
    Q, q = trajectory(inputs['boundary_starts'][1], t)
    need(sum(p) == a + H0 and sum(q) == a - H0, 'boundary example exponent totals')
    h = [H0]
    for e, f in zip(p, q):
        h.append(h[-1] + f - e)
    R = [(1 << max(-z, 0)) * x for z, x in zip(h, P)]
    T = [(1 << max(z, 0)) * y for z, y in zip(h, Q)]
    S, U = [r + s for r, s in zip(R, T)], [r - s for r, s in zip(R, T)]
    need(h[-1] == -H0 and len(set(map(abs, h))) > 1, 'twisted nonconstant boundary height')
    need(S[0] == S[-1] == 979 and [U[0], U[-1]] == [483, 477], 'boundary example endpoints')
    need(min(P + Q) == 31 and all(x != y for x, y in zip(P, Q)), 'minimum and no same-phase meeting')
    delta, M = Q[0] - P[-1], (1 << a) + 3 ** t
    need(delta == -60 and M == 263357891, 'exact missing boundary conductor')
    xx = cycle(p + q)
    need(xx[0] == P[0] + F((1 << (a + H0)) * delta, M), 'first reconstructed half value')
    need(xx[t] == Q[0] - F((1 << a) * delta, M), 'second reconstructed half value')
    need((xx[0].denominator == 1) == (delta % M == 0), 'exact ordinary closure criterion')
    path, word = trajectory(165, 17)
    need(path[-1] == 167 and sum(word) == 27 and 3 ** 17 < 1 << 27,
         'ordinary subcritical endpoint increase')


def local_order():
    count = 0
    for H in range(9):
        for al in range(max(H, 1), H + 4):
            pairs = []
            for r in range(1, 32 * (1 << H) + 1):
                if v2(r) <= H and (3 * r + (r & -r)) % (1 << al) == 0:
                    pairs.append((r, (3 * r + (r & -r)) >> al))
            need(all(y <= yy for (_, y), (_, yy) in zip(pairs, pairs[1:])), 'unit local order sample')
            count += len(pairs)
    need(count == 2540, 'local order sample edge count')
    R, T = [347, 550, 442, 361], [361, 571, 443, 347]
    al, H, S = [1, 2, 2], [0, 1, 1], [708, 1121, 885]
    for path in (R, T):
        for i in range(3):
            need((1 << al[i]) * path[i + 1] == 3 * path[i] + 59 * (path[i] & -path[i]),
                 'forcing-59 literal boundary edge')
    need(all(r + s == z for r, s, z in zip(R, T, S + S[:1])), 'forcing-59 complementary paths')
    need(al[2] > H[2] and R[2] < T[2] and R[3] > T[3], 'forcing-59 reset reversal')
    graph = returns(al, H, S, 59)
    need(len(graph) == 44 and all(x != y for x, y in graph.items()), 'forcing-59 no strip fixed point')
    need(graph[347] == 361 and graph[361] == 347 and graph[353] == 355 and graph[355] == 353,
         'forcing-59 source two-cycles')
    need(not returns(al, H, [12, 19, 15]), 'forcing-59 normalized unit graph has no return edge')


def boundary_scan():
    max_t, max_start = 80, 40001
    cells = {t: tuple(a for a in range((3 ** t).bit_length(), (3 ** t).bit_length() + 2) if a < 2 * t)
             for t in range(2, max_t + 1)}
    negative = {}
    for start in range(3, max_start + 1, 2):
        x, total = start, 0
        for t in range(1, max_t + 1):
            e = v2(3 * x + 1)
            x = (3 * x + 1) >> e
            total += e
            for a in cells.get(t, ()):
                H = a - total
                if 0 < H <= a - t:
                    negative.setdefault((t, a, H, x - (1 << H) * start), []).append((start, x))
    matches, nonconstant = 0, 0
    for start in range(3, max_start + 1, 2):
        x, total = start, 0
        for t in range(1, max_t + 1):
            e = v2(3 * x + 1)
            x = (3 * x + 1) >> e
            total += e
            for a in cells.get(t, ()):
                H = total - a
                if not 0 < H <= a - t:
                    continue
                for y0, yt in negative.get((t, a, H, start - (1 << H) * x), ()):
                    P, p = trajectory(start, t)
                    Q, q = trajectory(y0, t)
                    h = [H]
                    for ep, eq in zip(p, q):
                        h.append(h[-1] + eq - ep)
                    need(sum(p) == a + H and sum(q) == a - H and h[-1] == -H,
                         'matched ordinary boundary totals')
                    need(start + (1 << H) * y0 == (1 << H) * x + yt, 'matched S closure')
                    need((start - (1 << H) * y0) * ((1 << H) * x - yt) >= 0,
                         'finite-domain boundary orientation')
                    matches += 1
                    nonconstant += len(set(map(abs, h))) > 1
    need(matches == 342, 'complete declared boundary matching count')
    need(nonconstant == matches, 'every retained boundary match has nonconstant height')
    print(f'Boundary finite test: {matches} matches, {nonconstant} nonconstant; no reversal')


def run_checks():
    inputs = json.loads((Path(__file__).resolve().parents[1] / 'assets/witnesses.json').read_text())
    for case in inputs['order_cases']:
        audit_order(case)
    sign_tests(inputs)
    strip_tests(inputs)
    arc_tests(inputs)
    boundary_example(inputs)
    local_order()
    boundary_scan()
    helper = Path(__file__).resolve().with_name('selector_checks.py')
    run_path(str(helper))['run_checks'](globals(), inputs)
    return CHECKER.finish()
