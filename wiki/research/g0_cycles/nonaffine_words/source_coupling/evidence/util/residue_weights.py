import json, sys, math, collections
from fractions import Fraction as F
from pathlib import Path
P = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E / 'util'))
from arithmetic import literal, follow, step, conductor, beta
ss = json.loads((P / 'small_native_sources.json').read_text())
for n, d, m in [(5, -1, 3), (17, -1, 3), (-5, 1, 3), (-17, 1, 3), (13, 1, 5), (17, 1, 5)]:
    v = follow(n, d, m)
    ss.append({'d': d, 'm': m, 'word': v['word'], 'xs': literal(v['word'], d, m)})
for w in [[1, 1, 2] + [1, 1, 3] * 5, [int(c) for c in '21121312122121113211222111312122113121212']]:
    d = conductor(w)
    ss.append({'d': d, 'word': w, 'xs': literal(w, d)})
counts = collections.Counter()
passes = []
for s in ss:
    w, xs, d, m = (s['word'], s['xs'], s['d'], s.get('m', 3))
    K = len(w)
    if K < 2 or math.gcd(K, sum(w)) > 1:
        continue
    counts['sources'] += 1
    for t in range(1, K):
        if K % t:
            continue
        groups = [xs[i::t] for i in range(t)]
        for h in (2, 3):
            for j in (1, 2):
                mod = 2 ** h * 3 ** j
                residues = sorted({x % mod for x in xs} | {-1})
                for res in residues:
                    ys = []
                    for group in groups:
                        ws = [1 + int(x % mod == res) for x in group]
                        ys.append(F(sum((b * x for b, x in zip(ws, group))), sum(ws)))
                    counts['candidates'] += 1
                    ok = True
                    f = []
                    for a, b in zip(ys, ys[1:] + ys[:1]):
                        if a.denominator != 1 or a.numerator % 2 != 1:
                            ok = False
                            break
                        z, e = step(int(a), d, m)
                        if z != b or e < 1:
                            ok = False
                            break
                        f.append(e)
                    if ok:
                        trivial = m == 3 and len(set(ys)) == 1 and (ys[0] == d)
                        counts['literal_trivial' if trivial else 'literal_nontrivial'] += 1
                        passes.append({'d': d, 'm': m, 'word': w, 't': t, 'h': h, 'j': j, 'residue': res, 'ys': list(map(str, ys)), 'target': f, 'trivial': trivial})
result = {'counts': dict(counts), 'passes': passes, 'beta_upto_9': [beta(k) for k in range(1, 10)]}
(P / 'residue_weights.json').write_text(json.dumps(result, indent=2) + '\n')
print(result['counts'])
print('integer upper bounds beta(k)', result['beta_upto_9'])
