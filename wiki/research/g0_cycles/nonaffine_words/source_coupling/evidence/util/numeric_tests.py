import collections
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
OUT = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E))
sys.path.insert(0, str(E / 'util'))
from arithmetic import step, literal, follow, oddpart, conductor, carry
from trace_folds import weights, traces

def discover():
    out = []
    for d in range(1, 102, 2):
        if d % 3 == 0:
            continue
        known = {}
        cycles = {}
        for n in range(1, 4000, 2):
            if n in known:
                continue
            seen = {}
            xs = []
            w = []
            x = n
            while x not in seen and x not in known and (len(xs) < 3000) and (x.bit_length() < 200):
                seen[x] = len(xs)
                xs.append(x)
                x, e = step(x, d)
                w.append(e)
            if x in seen:
                i = seen[x]
                cyc = xs[i:]
                ww = w[i:]
                phase = cyc.index(min(cyc))
                cyc = cyc[phase:] + cyc[:phase]
                ww = ww[phase:] + ww[:phase]
                if math.gcd(cyc[0], d) == 1:
                    cycles[tuple(ww)] = {'d': d, 'word': ww, 'xs': cyc}
            for z in xs:
                known[z] = True
        out.extend(cycles.values())
    return out

def cycle_rows(ys, d, m=3):
    if not ys:
        return None
    word = []
    for a, b in zip(ys, ys[1:] + ys[:1]):
        if a.denominator != 1 or a.numerator % 2 != 1:
            return None
        nxt, e = step(a.numerator, d, m)
        if nxt != b or e < 1:
            return None
        word.append(e)
    return word

def n2(sources):
    rows = []
    for source in sources:
        d, w, xs = (source['d'], source['word'], source['xs'])
        k = len(w)
        a = sum(w)
        if k % 3 or a % 3 or k < 6 or (min(xs) < 3 * d):
            continue
        _, _, mass = weights(w, 3)
        if len({z[2] for z in mass}) == 1:
            continue
        _, _, seeds = traces(w, 3, d)
        result = []
        for z in sorted(set(seeds)):
            try:
                v = follow(z, d)
            except ValueError as e:
                v = {'unresolved': str(e)}
            result.append({'seed': z, **v})
        good = [v for v in result if 'K' in v and (v['K'], v['M']) < (k, max(xs)) and (not (v['K'] == 1 and v['anchor'] == d))]
        rows.append({'d': d, 'word': w, 'minimum': min(xs), 'M': max(xs), 'odd_masses': [z[2] for z in mass], 'success': bool(good), 'results': result})
    return {'n': len(rows), 'success': sum((r['success'] for r in rows)), 'unresolved': sum(('unresolved' in v for r in rows for v in r['results'])), 'rows': rows}

def n3(sources):
    counts = collections.Counter()
    witnesses = {}
    passes = []
    for source in sources:
        d, w, xs = (source['d'], source['word'], source['xs'])
        m = source.get('m', 3)
        k = len(w)
        if k < 2 or math.gcd(k, sum(w)) != 1:
            continue
        counts['sources'] += 1
        for t in range(1, k):
            if k % t:
                continue
            groups = [[xs[i + j * t] for j in range(k // t)] for i in range(t)]
            for bits in range(1, 9):
                mod = 2 ** bits
                if not all((len({x % mod for x in g}) == 1 for g in groups)):
                    continue
                counts['synchronised_' + str(bits)] += 1
                ys = [F(sum(g), len(g)) for g in groups]
                f = cycle_rows(ys, d, m)
                if f is not None:
                    passes.append({'d': d, 'm': m, 'word': w, 't': t, 'bits': bits, 'target': f, 'ys': list(map(str, ys))})
                elif 'sync_failure' not in witnesses and bits >= 2:
                    witnesses['sync_failure'] = {'d': d, 'm': m, 'word': w, 't': t, 'bits': bits, 'ys': list(map(str, ys))}
            for bits in (2, 3, 4):
                for residue in range(1, 2 ** bits, 2):
                    ys = []
                    for g in groups:
                        ww = [1 + int(x % 2 ** bits == residue) for x in g]
                        ys.append(F(sum((a * x for a, x in zip(ww, g))), sum(ww)))
                    counts['weighted_candidates'] += 1
                    f = cycle_rows(ys, d, m)
                    if f is not None:
                        passes.append({'d': d, 'm': m, 'word': w, 't': t, 'bits': bits, 'residue': residue, 'target': f, 'ys': list(map(str, ys))})
    return {'counts': dict(counts), 'passes': passes, 'witnesses': witnesses}

def n4(sources):
    rows = []
    for source in sources:
        d, w, xs = (source['d'], source['word'], source['xs'])
        k = len(w)
        a = sum(w)
        if k < 2 or math.gcd(k, a) != 1 or min(xs) < 3 * d:
            continue
        s = 0
        hh = []
        for i, e in enumerate(w):
            hh.append(k * s - a * i)
            s += e
        parents = [(t, (a * t - sig) // k) for t in range(1, k) for sig in (-1, 1) if (a * t - sig) % k == 0 and (a * t - sig) // k > 0]
        results = []
        for t, r in parents:
            positive = 2 ** r > 3 ** t
            if not positive:
                results.append({'t': t, 'R': r, 'positive': False})
                continue
            hits = []
            example = None
            for phase in range(k):
                xx = xs[phase:] + xs[:phase]
                groups = [[] for _ in range(t)]
                for i, x in enumerate(xx):
                    groups[i * t // k].append(x)
                ys = [F(sum(g), len(g)) for g in groups]
                f = cycle_rows(ys, d)
                if f is not None and sum(f) == r:
                    hits.append({'phase': phase, 'f': f})
                elif example is None:
                    example = {'ys0': str(ys[0]), 'ys1': str(ys[1 % t]), 'first_ratio': str((3 * ys[0] + d) / ys[1 % t])}
            results.append({'t': t, 'R': r, 'positive': True, 'hits': hits, 'example': example})
        rows.append({'d': d, 'word': w, 'min_over_d': str(F(min(xs), d)), 'spread': str(F(max(xs), min(xs))), 'discrepancy': str(F(max(hh) - min(hh), k)), 'parents': results})
    concentrated = []
    for k, a in ((5, 8), (41, 65), (306, 485)):
        w = [1] * (k - 1) + [a - k + 1]
        q = conductor(w)
        xs = literal(w, q)
        s = 0
        hh = []
        for i, e in enumerate(w):
            hh.append(k * s - a * i)
            s += e
        concentrated.append({'K': k, 'A': a, 'd': q, 'min_over_d': str(F(min(xs), q)), 'spread': str(F(max(xs), min(xs))), 'discrepancy': str(F(max(hh) - min(hh), k))})
    return {'n': len(rows), 'rows': rows, 'concentrated': concentrated}
sources = discover()
(OUT / 'small_native_sources.json').write_text(json.dumps(sources, indent=2) + '\n')
print('native sources', len(sources), flush=True)
extra = [{'d': 2428309, 'word': [1] * 12 + [2, 3, 7]}, {'d': 2428309, 'word': [1, 1, 2, 1, 2, 1, 3, 1, 2, 1, 2, 1, 1, 4, 1]}]
for r in extra:
    r['xs'] = literal(r['word'], r['d'])
controls = []
for x, d, m in [(5, -1, 3), (17, -1, 3), (-5, 1, 3), (-17, 1, 3), (13, 1, 5), (17, 1, 5)]:
    v = follow(x, d, m)
    w = v['word']
    controls.append({'d': d, 'm': m, 'word': w, 'xs': literal(w, d, m)})
for name, value in [('n2', n2(sources + extra)), ('n3', n3(sources + controls)), ('n4', n4(sources))]:
    (OUT / (name + '.json')).write_text(json.dumps(value, indent=2) + '\n')
    print(name, {k: v for k, v in value.items() if k not in ('rows', 'concentrated', 'passes')}, 'passes', len(value.get('passes', [])), flush=True)
print('done', flush=True)
