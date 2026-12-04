"""Exact first tests of cleared endpoint identity, content, and cluster amplitudes; finite scope only."""
import json
import math
import sys
from collections import Counter
from pathlib import Path
import gmpy2 as g

HERE = Path(__file__).resolve().parent
from inputs import OUTPUT, PS, records, has_records, src, analyze, extend_back, certify_minimum, unit
from forms import val, strip


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def content(s, cs):
    labs = sorted(cs)
    f, l = labs[0], labs[-1]
    A = {f: 0}
    for j in range(f, l):
        A[j+1] = A[j] + s['w'][j % s['K']]
    R = sum((c * (g.mpz(1) << (A[l]-A[t])) * g.mpz(3)**(t-f)
             for t, c in cs.items()), g.mpz(0))
    C2 = -sum((c * g.mpz(3)**(t-f) * sum(
        (g.mpz(3)**(l-1-k) * (g.mpz(1) << (A[k]-A[t]))
         for k in range(t, l)), g.mpz(0)) for t, c in cs.items()), g.mpz(0))
    C3 = sum((c * sum((g.mpz(3)**(t-1-k)
        * (g.mpz(1) << (A[l]-A[t]+A[k])) for k in range(f, t)), g.mpz(0))
        for t, c in cs.items()), g.mpz(0))
    z = sum((c*s['n'][t % s['K']] for t, c in cs.items()), g.mpz(0))
    need(g.mpz(3)**(l-f)*z == R*s['n'][l % s['K']]+C2*s['D'], 'cleared endpoint identity right')
    need((g.mpz(1) << A[l])*z == R*s['n'][f % s['K']]+C3*s['D'], 'cleared endpoint identity left')
    B = max(abs(c) for c in cs.values())
    L = l-f+1
    bound = 2*B*L*g.mpz(3)**L*(g.mpz(1) << A[l])
    need(max(abs(R), abs(C2), abs(C3)) <= bound, 'cleared endpoint identity content size')
    terms = [val(c, 2)+A[l]-A[t] for t, c in cs.items()]
    ties = terms.count(min(terms))
    if ties == 1:
        need(R and val(R, 2) == min(terms), 'unique ultrametric minimum')
    if not R:
        need(not z or val(z, 2) == val(C2, 2), 'formal constant content')
    return dict(ties=ties, kappa=None if not R else val(R, 2),
                s=None if not z else val(z, 2), cs=cs,
                R=str(R), C2=str(C2), C3=str(C3))


def quantiles(values):
    values = sorted(values)
    return [values[int((len(values)-1)*p)] for p in [0, .25, .5, .75, 1]] if values else []


out = []
for K, E, seed in [(15601,24727,1), (15601,24727,5), (15601,24727,29),
                   (190537,301994,1), (190537,301994,5)]:
    s = src(K, E, seed, 60)
    extend_back(s, 8)
    certify_minimum(s)
    data = records(s, seed)
    counts = Counter()
    excess = []
    margins = []
    deg_margins = []
    examples = {}
    A = [0]
    for a in s['w'][:60]:
        A.append(A[-1]+a)
    for ix, row in enumerate(data['examples']):
        cs = [{int(t):int(c) for t,c in row[name]} for name in ['first','second']]
        presentations = []
        for c in cs:
            labs = sorted(c)
            if len(labs) == 2:
                labs.append(next(t for t in range(60) if t not in c and s['h'][t] != s['h'][labs[0]]))
            presentations.append(labs)
        analysis = analyze(s, presentations)
        deg = bool(analysis['deleted_zero_groups'])
        counts['gaps'] += 1
        counts['leading_relation_gaps'] += deg
        us = []
        for k, c in enumerate(cs):
            result = content(s, c)
            counts['form_occurrences'] += 1
            counts['tied_minimum'] += result['ties'] > 1
            counts['formal_constant'] += result['kappa'] is None
            z = sum((v*s['n'][t] for t,v in c.items()), g.mpz(0))
            vv = val(z, 2), val(z, 3)
            need(list(vv) == row['branches'][k], 'actual branches replay')
            us.append((1 if z > 0 else -1)*unit(-vv[0],-vv[1]))
            if result['kappa'] is not None:
                excess.append(result['s']-result['kappa'])
            if result['ties'] > 1 and 'tie' not in examples:
                examples['tie'] = result
        labs = sorted(set(cs[0]) | set(cs[1]))
        for cut in range(1, len(labs)):
            ys = set(labs[cut:])
            r, l = min(ys), max(ys)
            Rs = [sum((c*unit(-(A[t]-A[r]),t-r) for t,c in v.items() if t in ys), g.mpq(0)) for v in cs]
            amp = abs(us[0]*Rs[0]-us[1]*Rs[1])
            counts['splits'] += 1
            counts['relation_splits'] += deg
            counts['zero_amplitude'] += not amp
            counts['both_cluster_leading_zero'] += not Rs[0] and not Rs[1]
            present = [bool(set(v)&ys) for v in cs]
            single = sum(present) == 1
            whole = single and all(set(v) <= ys for v,p in zip(cs,present) if p)
            counts['single_form_restriction'] += single
            counts['single_whole_original'] += whole
            counts['relation_single_restriction'] += deg and single
            counts['relation_single_whole'] += deg and whole
            rphase = 15 if K == 15601 else 18
            if whole:
                k = present.index(True)
                width = max(s['h'][t] for t in cs[k])-min(s['h'][t] for t in cs[k])
                counts['whole_original_wide'] += width > rphase+7
            if amp:
                smax = max(b[0] for b in row['branches'])
                tmax = max(b[1] for b in row['branches'])
                den = (g.mpz(1) << (A[l]-A[r]+smax))*g.mpz(3)**tmax
                need((amp*den).denominator == 1, 'cluster amplitude denominator')
                margin = float(g.log2(amp*den))
                margins.append(margin)
                if deg:
                    deg_margins.append(margin)
            elif 'zero_amplitude' not in examples:
                examples['zero_amplitude'] = dict(index=ix,first=cs[0],second=cs[1],Y=sorted(ys),branches=row['branches'],Rs=list(map(str,Rs)),gap=row['gap'])
    for cs in [{K-4:1,K-1:-3,K+3:2}, {K-6:7,K+2:-2,K+9:-5}]:
        content(s,cs)
        counts['wrap_identity_checks'] += 1
    result = dict(K=K,seed=seed,counts=dict(counts),excess_quantiles=quantiles(excess),
                  amplitude_margin_quantiles=quantiles(margins),
                  relation_amplitude_margin_quantiles=quantiles(deg_margins), examples=examples)
    out.append(result)
    print(json.dumps({k:v for k,v in result.items() if k!='examples'}), flush=True)
(OUTPUT/'identities.json').write_text(json.dumps(out,indent=2)+'\n')
