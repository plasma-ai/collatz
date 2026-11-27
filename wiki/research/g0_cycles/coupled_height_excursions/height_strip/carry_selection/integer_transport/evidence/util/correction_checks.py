"""Fixed-witness checks of the corridor, projection and saturation failures.

Source phases are replayed from physical integers. Cartesian legal heights are
compared with independent positive-composition enumeration and literal replay.
The invariant-family proof checks all pairs and both neighboring multiples.
No discovery output or private path is read.
"""

import json
from itertools import product
from math import gcd
from pathlib import Path
from . import carry_envelope
from .carry_envelope import envelope, nearest, project, saturate
from .model import profile, numerator, targets_by_words, valuation2


def need(ok, label):
    if not ok:
        raise ValueError(label)


def check(row, invariant):
    f,w,x=row['f'],row['word'],row['minimum']
    physical=[]
    for e in w:
        physical.append(x)
        need(x>0 and x%2 and gcd(x,f)==1,'positive primitive forcing phase')
        z=3*x+f
        need(valuation2(z)==e,'exact physical valuation')
        x=z>>e
    need(x==physical[0] and min(physical)==row['minimum'],'literal source closure and minimum')
    need(len(set(physical))==len(w),'primitive source odd period')
    p=profile(w); t=p['t'];G=p['D']//f
    need(p['D']%f==0 and G>1,'nontrivial D conductor quotient')
    need([f*y for y in p['x']]==physical,'independent rational profile')
    need(all(u.denominator==1 for u in p['U']),'full unit U, every inverse phase included by closure')
    need(all(s.denominator==f for s in p['S']),'nonordinary unit S at every phase')
    need(min(p['x'])>1 and len(set(p['H']))>1,'normalized size and changing height')

    allq=[q for q in product(*(range(h+1) for h in p['H'][:t]))
          if all(p['alpha'][i]+q[(i+1)%t]-q[i]>=1 for i in range(t))]
    by_n={numerator(p['c'],q):q for q in allq}
    need(len(by_n)==len(allq),'legal numerator injectivity')
    vals=sorted(by_n)
    accepted={q for q in allq if numerator(p['c'],q)%G==0}
    independently=targets_by_words(w,f)
    need(accepted=={v['q'] for v in independently.values()},'independent complete half-target enumeration')

    projections=[]
    for maximum in (False,True):
        e=envelope(p,maximum=maximum)
        corridor=[q for q in allq if all(lo<=qi<=hi for qi,lo,hi in zip(q,e['down'],e['up']))]
        start=p['D']*e['B'][0]
        run=project(vals,G,start)
        for step in run['trace']:
            step['q']=by_n[step['legal']]
        projections.append(dict(start=str(start),forcing=list(map(str,e['forcing'])),
            down=e['down'],up=e['up'],corridor=corridor,
            targets=[q for q in corridor if q in accepted],nearest_projection=run))
    if row['name']=='corridor233':
        need(len(allq)==84 and len(accepted)==12,'first 233 complete counts')
        need([len(z['corridor']) for z in projections]==[4,2],'both corridor sizes')
        need(not any(z['targets'] for z in projections),'both corridors miss every target')
    if row['name']=='projection233':
        need(len(allq)==191 and len(accepted)==26,'second 233 complete counts')
        need(not any(z['nearest_projection']['accepted'] for z in projections),'both nearest projections fail')
        need([z['nearest_projection']['trap'] for z in projections]==[81354,86527],'explicit projection traps')
        qa,qb=[z['nearest_projection']['trace'][-1]['q'] for z in projections]
        meet=tuple(map(min,qa,qb))
        need(numerator(p['c'],meet)==72604 and meet in accepted,'meet repairs this witness')
    closure=None
    if row['name']=='closure2617':
        need(len(allq)==275 and len(accepted)==46,'2617 complete counts')
        family=set(map(tuple, invariant))
        need(len(family)==18 and all(q in allq for q in family),'eighteen legal invariant words')
        need(not family&accepted,'invariant family misses all targets')
        for q in family:
            n=numerator(p['c'],q);lo=(n//G)*G
            for m in (lo,lo+G):
                need(by_n[nearest(vals,m)] in family,'both conductor roundings stay in the invariant family')
            for r in family:
                need(tuple(map(min,q,r)) in family,'meet closure')
                need(tuple(map(max,q,r)) in family,'join closure')
        closure=saturate(p,G,by_n)
        need(closure['accepted'] is None and closure['closed'],'exact saturation failure')
        need({tuple(z['q']) for z in closure['generated_words']}==family,'fixed witness equals generated closure')
        closure['invariant_residues']=sorted({numerator(p['c'],q)%G for q in family})
        sample=(0,0,0,0,0,0,0,0,1)
        need(sample in accepted and numerator(p['c'],sample)==24835,'explicit omitted target')
        closure['omitted_target']=next(v for v in independently.values() if v['q']==sample)
    return dict(name=row['name'],f=f,word=w,physical=physical,
                t=t,a=p['a'],D=p['D'],M=p['M'],G=G,alpha=p['alpha'],H=p['H'][:t],
                h=p['h'][:t],U=list(map(str,p['U'][:t])),S=list(map(str,p['S'][:t])),
                minimum_unit=str(min(p['x'])),legal_count=len(allq),target_count=len(accepted),
                projections=projections,closure=closure)


def check_corrections(checker):
    global need
    need = checker
    carry_envelope.need = checker
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets/periodic_correction.json').read_text())
    rows = [check(row, data['invariant']) for row in data['sources']]
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / 'periodic_correction.json').write_text(json.dumps(rows, indent=2) + '\n')
    return rows
