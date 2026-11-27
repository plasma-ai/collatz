from local_checks import OUT, require
"""Exact fixed-source word tests; finite controls only. Writes beside itself."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import math
import sys
HERE = OUT
from common import H, lg, price, realizer
from common import build, convergents, check_candidate

def val(n, p):
    require(n, 'phase_tests:15: n')
    r = 0
    while n % p == 0:
        r += 1
        n //= p
    return r

def orbit(x, cap=20000):
    xs, bits = ([x], [])
    while x != 1 and len(bits) < cap:
        b = x % 2
        bits.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
        xs.append(x)
    require(x == 1, 'phase_tests:30: x == 1')
    return (xs, bits)

def anchors(xs, bits, floor):
    out = []
    i = 0
    while i < len(bits):
        if not bits[i]:
            i += 1
            continue
        j = i
        while j < len(bits) and bits[j]:
            j += 1
        d = j - i
        if d >= floor and j < len(bits):
            w = val(xs[i] + 1, 3)
            m = (xs[i] + 1) // ((1 << d) * 3 ** w)
            out.append(dict(pos=i, d=d, w=w, m=m, z=d + w))
        i = j
    return out

def edge(bits, a0, a1):
    seg = bits[a0['pos'] + a0['d']:a1['pos']]
    require(seg[0] == seg[-1] == 0, 'phase_tests:55: seg[0] == seg[-1] == 0')
    A = 0
    for i, b in enumerate(seg):
        A = 3 * A if b else A + (1 << i)
    G, o = (len(seg), sum(seg))
    D = a0['z'] + o - a1['w']
    K = G + a1['d']
    if D <= 0:
        return None
    require(val(A, 3) == a1['w'], "phase_tests:64: val(A, 3) == a1['w']")
    C = A // 3 ** a1['w']
    require(a1['m'] << K == 3 ** D * a0['m'] + C, "phase_tests:66: a1['m'] << K == 3 ** D * a0['m'] + C")
    require(math.gcd(6, C * a0['m'] * a1['m']) == 1, "phase_tests:67: math.gcd(6, C * a0['m'] * a1['m']) == 1")
    require(1 << G - 1 <= A <= 3 ** (G - 1), 'phase_tests:68: 1 << G - 1 <= A <= 3 ** (G - 1)')
    require(A >= 3 ** o and A * 2 ** o < (1 << G) * 3 ** o, 'phase_tests:69: A >= 3 ** o and A * 2 ** o < (1 << G) * 3 ** o')
    require(3 ** D <= 3 ** a0['z'] * C, "phase_tests:71: 3 ** D <= 3 ** a0['z'] * C")
    require(3 ** D * (1 << G - o) > 3 ** a0['z'] * C, "phase_tests:72: 3 ** D * (1 << G - o) > 3 ** a0['z'] * C")
    require(D == K + a0['z'] - a1['z'] - (G - o), "phase_tests:73: D == K + a0['z'] - a1['z'] - (G - o)")
    return dict(D=D, K=K, C=C, G=G, o=o, A=A, z=a0['z'], zp=a1['z'], m=a0['m'], mp=a1['m'])

def coupled(prev, cur):
    require(prev['zp'] == cur['z'], "phase_tests:79: prev['zp'] == cur['z']")
    require(prev['C'] <= 3 ** (prev['K'] - cur['z'] - 1), "phase_tests:80: prev['C'] <= 3 ** (prev['K'] - cur['z'] - 1)")
    require(cur['D'] <= prev['K'] + cur['K'] - 3, "phase_tests:81: cur['D'] <= prev['K'] + cur['K'] - 3")

def replay():
    counts = dict(integer_sources=0, edges=0, grouped_pairs=0)
    models = []
    for d0 in range(3, 97):
        x0 = (1 << d0) - 1
        xs, bits = orbit(x0)
        counts['integer_sources'] += 1
        for floor in (2, 4):
            aa = anchors(xs, bits, floor)
            es = []
            for a0, a1 in zip(aa, aa[1:]):
                t = edge(bits, a0, a1)
                if t is None:
                    break
                if es:
                    coupled(es[-1], t)
                es.append(t)
            counts['edges'] += len(es)
            for l, r, u in combinations(range(min(len(aa), 9)), 3):
                p, q = (edge(bits, aa[l], aa[r]), edge(bits, aa[r], aa[u]))
                if p and q:
                    coupled(p, q)
                    counts['grouped_pairs'] += 1
            floor_es = []
            for t in es:
                if t['D'] < 2 or t['K'] < 2 or t['C'] ** 1000 > 1 << 951 * t['K']:
                    break
                floor_es.append(t)
            if len(floor_es) >= 4:
                spikes = [i for i in range(1, len(floor_es)) if floor_es[i]['D'] > floor_es[i]['K']]
                if spikes:
                    best = max(spikes, key=lambda i: F(floor_es[i]['D'], floor_es[i]['K']))
                    models.append(dict(x0=str(x0), d0=d0, floor=floor, edges=floor_es, spike=best))
    models.sort(key=lambda r: (-F(r['edges'][r['spike']]['D'], r['edges'][r['spike']]['K']), -len(r['edges'])))
    chosen, seen = ([], set())
    for r in models:
        if r['d0'] in seen:
            continue
        chosen.append(r)
        seen.add(r['d0'])
        if len(chosen) == 3:
            break
    return (counts, chosen)

def divisors(n):
    if n.bit_length() > 30:
        return (sorted({1, n, math.gcd(n, 5), math.gcd(n, 7), math.gcd(n, 19)}), False)
    ds = []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            ds.extend([d, n // d])
    return (sorted(set(ds)), True)

def scan(model):
    es = [(r['D'], r['K'], r['C']) for r in model['edges']]
    M = model['edges'][0]['m']
    hist = build(M, es)
    ms, ns, ss, us = hist
    e = model['spike']
    endpoints = sorted({e + 1, min(e + 2, len(es)), len(es)})
    rows = []
    gs, full = divisors(ms[e])
    for j in endpoints:
        N, S, L, T = (ns[j], ss[j], ns[j] - ns[e], ss[j] - ss[e])
        P0 = (M + 1) * H(us[e] - M)
        upper = 1 << (99 * N + 99) // 100
        cap = (upper - 1) // P0
        count = cells = cheap = checked = 0
        best = None
        saturated_binary_excluded = P0 * (1 << L) >= upper
        saturated_ternary_excluded = F(3 ** S * (M + 1), ms[j] + 1) >= upper
        if cap:
            for g in gs:
                h = ms[e] // g
                for s in range(L):
                    if 1 << s > cap:
                        break
                    params = [(0, w) for w in range(T)]
                    z = 1
                    while (1 << s) * 3 ** z <= cap:
                        params.append((z, 0))
                        z += 1
                    for z, w in params:
                        scale = (1 << s) * 3 ** z
                        cells += 1
                        for b, r, Q, an in convergents(h * 3 ** (T + z - w), 1 << L - s):
                            if r > cap // scale:
                                break
                            if b < 1 or math.gcd(r, 6 * g) != 1 or math.gcd(b, 3 * h) != 1 or (s and (not b % 2)):
                                continue
                            u, d = (g * 3 ** w * b - ms[j] * scale * r, scale * r)
                            if max(abs(u), d) > cap:
                                continue
                            got = check_candidate(M, hist, es, e, j, g, s, z, w, b, r, Q, an)
                            require(got, 'phase_tests:184: got')
                            count += 1
                            W = int(got['W'])
                            cheap += W ** 100 < 1 << 99 * N
                            if best is None or W < int(best['W']):
                                gl = price(M, ms[j], N, S, us[e] - M, F(u, d))
                                require(gl and gl[0] == W and (gl[1] == Q), 'phase_tests:190: gl and gl[0] == W and (gl[1] == Q)')
                                checked += 1
                                best = got
        rows.append(dict(e=e, j=j, N=N, S=S, source=M, original_z=model['d0'], original_w=0, cut_bank=str(ms[e]), all_divisors=full, source_cost_bits=lg(P0), height_cap=str(cap), cells=cells, candidates=count, cheap=cheap, best=best, global_checks=checked, saturated_binary_excluded=saturated_binary_excluded, saturated_ternary_excluded=saturated_ternary_excluded))
    return rows

def crt_control():
    depths = [4, 6, 10, 16, 24, 6, 8, 12]
    word = []
    for i, d in enumerate(depths):
        word += [1] * d
        word += [0, 1, 0] if i + 1 < len(depths) else [0]
    seed = realizer(word)
    while (seed + 1) // (1 << depths[0]) % 3 == 0:
        seed += 1 << len(word)
    x, xs = (seed, [seed])
    for b in word:
        require(x % 2 == b, 'phase_tests:213: x % 2 == b')
        x = (3 * x + 1) // 2 if b else x // 2
        xs.append(x)
    aa = anchors(xs, word, 3)
    require([t['d'] for t in aa] == depths, "phase_tests:217: [t['d'] for t in aa] == depths")
    es = [edge(word, a, b) for a, b in zip(aa, aa[1:])]
    require(all((t and t['C'] == 7 for t in es)), "phase_tests:219: all((t and t['C'] == 7 for t in es))")
    require(aa[0]['w'] == 0, "phase_tests:220: aa[0]['w'] == 0")
    B = [3 * t['d'] - 2 * t['pos'] for t in aa]
    require(all((x > y for x, y in zip(B, B[1:]))), 'phase_tests:223: all((x > y for x, y in zip(B, B[1:])))')
    for p, q in zip(es, es[1:]):
        coupled(p, q)
    return dict(x0=str(seed), d0=4, depths=depths, finite_scores=B, edges=es, spike=4, finite_only=True)

def main():
    sys.set_int_max_str_digits(1000000)
    counts, models = replay()
    print(counts, flush=True)
    controls = models + [crt_control()]
    rows = []
    for m in controls:
        sc = scan(m)
        rows.append(dict(model=m, scans=sc))
        print('fixed source', m['x0'], 'd0', m['d0'], 'edges', len(m['edges']), 'spike', m['spike'], [(r['j'], r['N'], r['cells'], r['cheap']) for r in sc], flush=True)
    (HERE / 'phase_tests.json').write_text(json.dumps(dict(replay=counts, controls=rows), indent=2) + '\n')
if __name__ == '__main__':
    main()
