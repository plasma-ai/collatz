"""Reconstruct native charts, explicit cone costs and finite saturation bounds.

Freshly generated JSON supplies exact input words and selected weights. All identities,
costs and candidate exclusions below are recomputed, not read as verdicts.
"""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from fractions import Fraction as F
from math import ceil, floor, lcm, prod
from pathlib import Path
import json

def affine(word, q=3, c=1):
    B = A = 0
    for e in word:
        B = q * B + c * 2 ** A
        A += e
    T, Q = (2 ** A, q ** len(word))
    return (T, Q, B, T - Q)

def chart(word, q=3, c=1):
    T, Q, B, D = affine(word, q, c)
    sign = 1 if D < 0 else -1
    return (F(abs(D), T), F(sign * B, T), sign)

def source(word, q=3, c=1):
    T, Q, B, D = affine(word, q, c)
    rhos = [B]
    for e in word:
        raw = q * rhos[-1] + c * D
        require(raw % 2 ** e == 0, 'raw % 2 ** e == 0')
        rhos.append(raw // 2 ** e)
    require(rhos.pop() == B, 'rhos.pop() == B')
    return (D, rhos)

def edges(word, prefix, cut, q=3, c=1):
    n = len(prefix)
    cuts = (0, n, cut)
    arcs = (word[:n], word[n:cut], word[cut:])
    prefixes = (prefix, prefix, (word[cut],))
    charts = [chart(P, q, c) for P in prefixes]
    E = []
    for s, W in enumerate(arcs):
        T, Q, B, _ = affine(W, q, c)
        a, b, _ = charts[s]
        an, bn, _ = charts[(s + 1) % 3]
        ell = F(Q, T) * an / a
        beta = an * F(B, T) + bn - ell * b
        E.append((ell, beta))
    require(E[0][1] == 0, 'E[0][1] == 0')
    return (cuts, arcs, prefixes, charts, E)
rows = json.loads(output_stem.with_name('native_charts.json').read_text())
checked = []
for row in rows:
    if row['kind'] != 'certificate':
        continue
    w, P, cut = (tuple(row['word']), tuple(row['prefix']), row['cut'])
    cuts, arcs, prefixes, charts, E = edges(w, P, cut)
    D, rhos = source(w)
    ell = [e[0] for e in E]
    Lam = prod(ell)
    require(Lam == F(3 ** len(w), 2 ** sum(w)) < 1, 'Lam == F(3 ** len(w), 2 ** sum(w)) < 1')
    v = [1 + ell[s] + ell[s] * ell[(s + 1) % 3] for s in range(3)]
    B = lcm(Lam.denominator, *(x.denominator for x in v))
    delta = B * (1 - Lam)
    require(delta.denominator == 1 and delta > 0, 'delta.denominator == 1 and delta > 0')
    M = max(1, ceil(max(ell)))
    h = [int(2 * M * B * x + 1) for x in v]
    require(all((x > 0 and x % 2 for x in h)), 'all((x > 0 and x % 2 for x in h))')
    for s in range(3):
        require(v[s] - ell[s] * v[(s + 1) % 3] == 1 - Lam, 'v[s] - ell[s] * v[(s + 1) % 3] == 1 - Lam')
        gap = h[s] - ell[s] * h[(s + 1) % 3]
        require(gap == 2 * M * delta + 1 - ell[s] > 0, 'gap == 2 * M * delta + 1 - ell[s] > 0')
    z = [h[s] * (a * F(rhos[cuts[s]], D) + b) for s, (a, b, _) in enumerate(charts)]
    require(z[1] - z[0] < 0, 'z[1] - z[0] < 0')
    for s in range(3):
        sn = (s + 1) % 3
        vec = {}
        for k, coefficient in ((sn, h[sn]), (s, -h[s])):
            start = cuts[k]
            end = (start + len(prefixes[k])) % len(w)
            sign = charts[k][2]
            vec[end] = vec.get(end, 0) + coefficient * sign
            vec[start] = vec.get(start, 0) - coefficient * sign
        vec = {i: a for i, a in vec.items() if a}
        require(sum(vec.values()) == 0 and len(vec) <= 4, 'sum(vec.values()) == 0 and len(vec) <= 4')
        require(sum((abs(a) for a in vec.values())) <= 2 * (h[s] + h[sn]), 'sum((abs(a) for a in vec.values())) <= 2 * (h[s] + h[sn])')
        require(max((abs(a) for a in vec.values())) <= 2 * max(h[s], h[sn]), 'max((abs(a) for a in vec.values())) <= 2 * max(h[s], h[sn])')
        require(F(sum((a * rhos[i] for i, a in vec.items())), D) == z[sn] - z[s], 'F(sum((a * rhos[i] for i, a in vec.items())), D) == z[sn] - z[s]')
    literal = {int(i): a for i, a in row['literal']['vector'].items()}
    N = sum((a * rhos[i] for i, a in literal.items()))
    require(N == int(row['literal']['N']) and D == int(row['literal']['D']), "N == int(row['literal']['N']) and D == int(row['literal']['D'])")
    require(sum(literal.values()) % 2 == 0 and 0 < abs(N) < D, 'sum(literal.values()) % 2 == 0 and 0 < abs(N) < D')
    result = dict(type=(len(w), sum(w)), cone_height_bits=max(h).bit_length())
    if len(w) == 3:
        hs = row['weights']
        saturation = []
        actual_cs = [a * F(rhos[cuts[s]], D) + b for s, (a, b, _) in enumerate(charts)]
        for s, (ll, bb) in enumerate(E):
            sn = (s + 1) % 3
            mu = ll * F(hs[sn], hs[s])
            p = hs[sn] * bb / (1 - mu)
            alpha = (1 + mu) / (1 - mu)
            bound = 2 * p / alpha
            lo, hi = (ceil(min(0, bound)), floor(max(0, bound)))
            bad = []
            for d in range(lo, hi + 1):
                if d == 0:
                    continue
                cs = (hs[sn] * bb - d) / (hs[s] - ll * hs[sn])
                cn = ll * cs + bb
                if cs.denominator == cn.denominator == 1 and cs % 2 == cn % 2 == 0:
                    bad.append(d)
            actual = hs[sn] * actual_cs[sn] - hs[s] * actual_cs[s]
            require(all((F(d) != actual for d in bad)), 'all((F(d) != actual for d in bad))')
            for look in range(1, 17):
                lookword = sum((arcs[(s + j) % 3] for j in range(1, look + 1)), ())
                if len(lookword) < len(prefixes[sn]):
                    continue
                whole = arcs[s] + lookword
                depth = min(sum(whole) + 1 - sum(prefixes[s]), sum(lookword) + 1 - sum(prefixes[sn]))
                residues = []
                for word, which in ((whole, s), (lookword, sn)):
                    T, Q, BB, DD = affine(word)
                    source_mod = 2 ** (sum(word) + 1)
                    x = BB * pow(DD, -1, source_mod) % source_mod
                    a, b, _ = charts[which]
                    cc = a * x + b
                    require(cc.denominator == 1 and cc % 2 == 0, 'cc.denominator == 1 and cc % 2 == 0')
                    residues.append(int(cc))
                mod = 2 ** depth
                cl = (hs[sn] * residues[1] - hs[s] * residues[0]) % mod
                require((actual.numerator * pow(actual.denominator, -1, mod) - cl) % mod == 0, '(actual.numerator * pow(actual.denominator, -1, mod) - cl) % mod == 0')
                if all(((d - cl) % mod for d in bad)):
                    saturation.append(dict(edge=s, bad_pairs=len(bad), lookahead=look, relative_depth=depth))
                    break
            else:
                raise AssertionError('finite saturation test exceeded its stated horizon')
        result['finite_saturation'] = saturation
    checked.append(result)
native = []
for word, P, hs, target in (((1, 1, 5) * 2, (1,), (23, 9, 23), (460, 450, 460)), ((3, 3, 1) * 2, (3,), (7, 11, 7), (112, 110, 112))):
    cuts, arcs, prefixes, charts, E = edges(word, P, 3, 5, 1)
    D, rhos = source(word, 5, 1)
    zs = tuple((hs[s] * (a * F(rhos[cuts[s]], D) + b) for s, (a, b, _) in enumerate(charts)))
    require(zs == target, 'zs == target')
    require(all((0 < E[s][0] * F(hs[(s + 1) % 3], hs[s]) < 1 for s in range(3))), 'all((0 < E[s][0] * F(hs[(s + 1) % 3], hs[s]) < 1 for s in range(3)))')
    native.append(dict(word=word, scaled_coordinates=target))
out = dict(reconstructed_certificates=checked, native_coordinates=native)
output_stem.with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
