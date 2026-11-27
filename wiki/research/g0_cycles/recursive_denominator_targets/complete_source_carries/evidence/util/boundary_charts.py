"""Exact boundary-dependent dictionaries on the residual double-one language."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/util'))
from exact import data, compositions, smooth, require, root, rank, rotations


def solve(words, smooth_only=False):
    ds = [data(w) for w in words]
    xs = [F(t[2], t[3]) for t in ds]
    cells = [{data(w)[2]: w for w in compositions(t[0], t[1])} for t in ds]
    ys = [[F(n, t[3]) for n in cell] for cell, t in zip(cells, ds)]
    candidates = 0
    found = []
    for y0, y1, n01 in product(ys[0], ys[1], cells[0]):
        k0, a0, _, _ = ds[0]
        alpha = (F(n01, 2**a0) - y1 + F(3**k0, 2**a0)*y0)/(xs[0]-xs[1])
        if alpha <= 0 or (smooth_only and not smooth(alpha.denominator)):
            continue
        b0, b1 = y0-alpha*xs[0], y1-alpha*xs[1]
        if smooth_only and (not smooth(b0.denominator) or not smooth(b1.denominator)):
            continue
        k1, a1, _, _ = ds[1]
        n10 = 2**a1*(alpha*(xs[1]-xs[0])+y0)-3**k1*y1
        if n10.denominator != 1 or int(n10) not in cells[1]:
            continue
        for tail in product(*ys[2:]):
            y = (y0, y1)+tail
            beta = [y[i]-alpha*xs[i] for i in range(len(words))]
            if smooth_only and any(not smooth(b.denominator) for b in beta):
                continue
            candidates += 1
            edges = {}
            for i, j in product(range(len(words)), repeat=2):
                kt, at = ds[i][:2]
                nt = 2**at*(alpha*(xs[i]-xs[j])+y[j])-3**kt*y[i]
                if nt.denominator != 1 or int(nt) not in cells[i]:
                    break
                edges[f'{i}{j}'] = cells[i][int(nt)]
            else:
                nonbinary = [ij for ij, w in edges.items() if max(w) > 2]
                positive_at_nine = all(9*alpha+b > 0 for b in beta)
                found.append({'alpha': str(alpha), 'beta': list(map(str, beta)),
                              'edges': edges, 'strict_edges': nonbinary,
                              'smooth': smooth(alpha.denominator) and all(smooth(b.denominator) for b in beta),
                              'positive_at_nine': positive_at_nine})
    return {'words': words, 'candidates_after_pair': candidates, 'solutions': found}


def solve_charged(words):
    """Join the short negative pair first; no coefficient search cutoff."""
    ds = [data(w) for w in words]
    xs = [F(t[2], t[3]) for t in ds]
    cache = {}

    def cell(k, a):
        key = (k, a)
        if key not in cache:
            cache[key] = {data(w)[2]: w for w in compositions(k, a)}
        return cache[key]

    def counts(i, j, dk, de):
        k = ds[i][0]+dk[j]-dk[i]
        a = ds[i][1]+dk[j]+de[j]-dk[i]-de[i]
        return (k, a) if k >= 0 and a >= k and (k or a == 0) else None

    def potentials(j):
        return product(range(-ds[0][0], ds[j][0]+1),
                       range(-(ds[0][1]-ds[0][0]), ds[j][1]-ds[j][0]+1))

    def edge(i, j, dk, de, alpha, y):
        ca = counts(i, j, dk, de)
        if ca is None:
            return None
        k, a = ca
        scale = F(3)**dk[j]/F(2)**(dk[j]+de[j])
        nt = 2**a*(alpha*scale*(xs[i]-xs[j])+y[j])-3**k*y[i]
        return cell(k, a).get(int(nt)) if nt.denominator == 1 else None

    ys = [[F(n, t[3]) for n in cell(t[0], t[1])] for t in ds]
    pairrows = {}
    for kj, ej in potentials(2):
        dk, de = (0, 0, kj), (0, 0, ej)
        ca02, ca20 = counts(0, 2, dk, de), counts(2, 0, dk, de)
        if ca02 is None or ca20 is None:
            continue
        kt, at = ca02
        scale = F(3)**kj/F(2)**(kj+ej)
        for y0, y2, n02 in product(ys[0], ys[2], cell(kt, at)):
            alpha = (F(n02, 2**at)-y2+F(3**kt, 2**at)*y0)/(scale*(xs[0]-xs[2]))
            if alpha <= 0:
                continue
            y = (y0, F(0), y2)
            if edge(2, 0, dk, de, alpha, y) is None:
                continue
            beta0 = y0-alpha*xs[0]
            pairrows.setdefault((alpha, beta0, y0), []).append((kj, ej, y2))
    print('charged pair base charts', len(pairrows), 'variants', sum(map(len, pairrows.values())), flush=True)
    found = []
    for (alpha, beta0, y0), variants in pairrows.items():
        for k1, e1 in potentials(1):
            dk, de = (0, k1, 0), (0, e1, 0)
            if counts(0, 1, dk, de) is None or counts(1, 0, dk, de) is None:
                continue
            for y1 in ys[1]:
                y = (y0, y1, F(0))
                if edge(0, 1, dk, de, alpha, y) is None or edge(1, 0, dk, de, alpha, y) is None:
                    continue
                for k2, e2, y2 in variants:
                    dk, de, y = (0, k1, k2), (0, e1, e2), (y0, y1, y2)
                    edges = {}
                    for i, j in product(range(3), repeat=2):
                        w = edge(i, j, dk, de, alpha, y)
                        if w is None:
                            break
                        edges[f'{i}{j}'] = w
                    else:
                        slopes = [alpha*F(3)**dk[i]/F(2)**(dk[i]+de[i]) for i in range(3)]
                        beta = [y[i]-slopes[i]*xs[i] for i in range(3)]
                        smooth_charts = all(smooth(q.denominator) for q in slopes+beta)
                        nonbinary = [ij for ij,w in edges.items() if w and max(w)>2]
                        found.append({'dk':dk, 'de':de, 'alpha':str(alpha), 'slopes':list(map(str,slopes)),
                                      'beta':list(map(str,beta)), 'edges':edges, 'strict_edges':nonbinary,
                                      'smooth':smooth_charts,'positive_at_nine':all(9*s+b>0 for s,b in zip(slopes,beta))})
    return {'words':words, 'pair_base_charts':len(pairrows), 'pair_variants':sum(map(len,pairrows.values())),
            'solutions':found}


def classify_charged(model):
    words=[tuple(w) for w in model['words']]
    smooth_count=conditional_count=0
    for row in model['solutions']:
        if row['smooth']:
            smooth_count+=1
            offsets=[]
            for i,w in enumerate(words):
                cuts={(F(4,3),F(-1,3)):-1}
                for j in range(len(w)+4):
                    k,a,n,_=data((w+(1,1,2))[:j])
                    cuts[F(3**k,2**a),F(n,2**a)]=j
                chart=F(row['slopes'][i]),F(row['beta'][i])
                require(chart in cuts,'every smooth chart is an actual source cut')
                offsets.append(cuts[chart])
            for i,j in product(range(3),repeat=2):
                ctx=(2,)+words[i]+words[j]+(1,1,2)
                expected=ctx[1+offsets[i]:1+len(words[i])+offsets[j]]
                require(tuple(row['edges'][f'{i}{j}'])==expected,'every smooth edge is the intervening source segment')
            row['cut_offsets']=offsets
        else:
            conditional_count+=1
            for i in range(3):
                al,be=F(row['slopes'][i]),F(row['beta'][i])
                for cc in (al,be):
                    d=cc.denominator
                    for q in (2,3):
                        while d%q==0:
                            d//=q
                    require(d in (1,5),'only remaining denominator prime is five')
                admitted=[x for x in range(5) if (al*x+be).denominator%5!=0]
                require(admitted==[1],'ordinary admission requires exactly boundary residue one mod five')
    require((len(model['solutions']),smooth_count,conditional_count)==(1308,412,896),'complete charged-model classification counts')
    model['classification']={'source_cut_dictionaries':smooth_count,'conditional_mod_five_dictionaries':conditional_count,
                             'strict_conditional_dictionaries':sum(bool(r['strict_edges']) for r in model['solutions'])}


def main():
    # Type order makes the anchoring pair a negative/positive pair.
    words = [(1,1,2), (1,1,2,2,2,2), (1,1,2,2)]
    model = solve_charged(words) if '--charged' in sys.argv else solve(words)
    if '--charged' in sys.argv:
        classify_charged(model)
    dest = HERE/('context_charged.json' if '--charged' in sys.argv else 'boundary_charts.json')
    dest.write_text(json.dumps(model, indent=2)+'\n')
    print(json.dumps({'counts': {k:v for k,v in model.items() if k!='solutions'},
                      'solutions': len(model['solutions']),
                      'smooth_solutions': sum(r['smooth'] for r in model['solutions']),
                      'strict_solutions': sum(bool(r['strict_edges']) for r in model['solutions']),
                      'smooth_strict_solutions': sum(r['smooth'] and bool(r['strict_edges']) for r in model['solutions'])}, indent=2))


if __name__ == '__main__':
    main()
