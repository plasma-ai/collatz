"""First test of ternary tags and minimal vanishing-group separation.

Finiteness of the exponent diameter is an explicit external premise, not
inferred from this finite test. This checks the algebra needed to apply it.
"""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
from affine_responses import ASSETS, HERE, need

sys.set_int_max_str_digits(0)

UTIL = ASSETS.parent/'util'
sys.path.insert(0,str(UTIL))
import residual_arithmetic as ra
import adaptive_arithmetic as aa

def valuation(q, p):
    n,d = abs(q.numerator),q.denominator
    v = 0
    while n%p == 0:
        n //= p
        v += 1
    while d%p == 0:
        d //= p
        v -= 1
    return v

def minimal_decomposition(terms, tags):
    remain = list(range(len(terms)))
    groups = []
    while mask := ra.zero_mask([terms[j] for j in remain]):
        group = [remain[j] for j in range(len(remain)) if mask>>j&1]
        # Shrink to an inclusion-minimal zero group before recording it.
        changed = True
        while changed:
            changed = False
            for omitted in group:
                subset = [j for j in group if j!=omitted]
                mm = ra.zero_mask([terms[j] for j in subset])
                if mm:
                    group = [subset[j] for j in range(len(subset)) if mm>>j&1]
                    changed = True
                    break
        need(sum(terms[j] for j in group)==0,'minimal group sum')
        vv = [valuation(terms[j],3) for j in group]
        groups.append(dict(labels=[tags[j]['label'] for j in group],
                           ternary_diameter=max(vv)-min(vv),arity=len(group)))
        remain = [j for j in remain if j not in group]
    return groups,remain

def main():
    data = json.loads((ASSETS/'residual_inputs.json').read_text())
    selected=[]
    for src in data['low']:
        selected += [(src['word'],c) for c in src['comparisons']]
    selected += [(s['word'],s['detail']) for s in data['nonperiodic']]
    selected += [(data['adaptive_large']['word'],c) for c in data['adaptive_large']['comparisons']]
    rows=[]
    for word,c in selected:
        labels=c.get('labels')
        if labels is None:
            raise ArithmeticError('missing original presentation labels')
        maxlabel=max(max(x) for x in labels)
        xs,D = ra.prefix_states(word,maxlabel+1)
        f1,f2 = [ra.exact_form(xs,D,tuple(lab)) for lab in labels]
        h=ra.lg(min(xs))
        # Adaptive expanded form checks actual primitive data itself.
        e=aa.expand(f1,f2,xs,word,h)
        terms=list(map(F,e['terms']))
        tags=e['tags']
        a=min(min(f1['coeff']),min(f2['coeff']))
        owner=0
        for term,tag in zip(terms,tags):
            i=tag['label']
            # Every tag identifies its own signed unit coefficient; its
            # ternary valuation must equal minus one actual form content.
            ct=valuation(F(tag['coefficient']),3)
            need(ct in (-f1['t'],-f2['t']),'actual ternary normalizer retained')
            need(valuation(term,3)==i-a+ct,'exact label-content ternary tag')
        groups,remain=minimal_decomposition(terms,tags)
        # A cut with a ternary separation above each group's measured
        # diameter must leave every deleted group wholly on one side.
        cut_checks=0
        if remain:
            for cut in sorted({t['label'] for t in tags})[:-1]:
                low=[j for j,t in enumerate(tags) if t['label']<=cut]
                high=[j for j,t in enumerate(tags) if t['label']>cut]
                sep=min(valuation(terms[j],3) for j in high)-max(valuation(terms[j],3) for j in low)
                diameter=max((x['ternary_diameter'] for x in groups),default=0)
                if sep>diameter:
                    original=sum(terms[j] for j in low)
                    residue=sum(terms[j] for j in remain if j in low)
                    need(original==residue,'separated cluster slope preserved after deletion')
                    cut_checks+=1
        rows.append(dict(K=len(word),labels=labels,terms=len(terms),groups=groups,
                         separated_cuts=cut_checks,primitive_divisors=e['primitive_divisors']))
    report=dict(examples=len(rows),unit_tags=sum(r['terms'] for r in rows),
                separated_cuts=sum(r['separated_cuts'] for r in rows),
                groups=sum(len(r['groups']) for r in rows),rows=rows)
    (HERE/'tagged_expansion.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'}),flush=True)

if __name__=='__main__':
    main()
