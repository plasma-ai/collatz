"""Paid degree lowering by both endpoint eliminations of an original pair."""
import json
from math import gcd,log2
from pathlib import Path
from flint import fmpz_poly
import native_contact as nc
from nonlinear_contact import guarded

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def primitive(cs):
    while cs and cs[-1]==0:cs.pop()
    g=gcd(*cs)
    if not g:return []
    out=[x//g for x in cs]
    if out[-1]<0:out=[-x for x in out]
    return out


def price(pp):
    norm=sum(map(abs,pp));prec=max(norm.bit_length()+256,256)
    xi,terms=nc.p.fast_source('thue',prec)
    value=int(fmpz_poly(pp)(xi)%(1<<prec))
    nc.check(value!=0,'endpoint source value decided')
    v=nc.valuation(value,2);guard,roots=guarded(pp)
    return dict(polynomial=list(map(str,pp)),degree=len(pp)-1,V=v,
                norm_bits=norm.bit_length(),gain=(v-log2(norm))/(len(pp)-1),
                guard=guard,source_precision=prec)


def run(row):
    pair=[list(map(int,r['polynomial'])) for r in row['outputs']]
    levels=[]
    while max(map(len,pair))>2:
        d=max(map(len,pair))-1
        a,b=[r+[0]*(d+1-len(r)) for r in pair]
        determinant=a[-1]*b[0]-b[-1]*a[0]
        if not determinant:
            levels.append(dict(degree=d,endpoint_rank_zero=True));break
        top=primitive([b[-1]*x-a[-1]*y for x,y in zip(a,b)])
        bot=[b[0]*x-a[0]*y for x,y in zip(a,b)]
        nc.check(bot[0]==0,'exact removable original X factor')
        bot=primitive(bot[1:])
        nc.check(top and bot and len(top)<=d and len(bot)<=d,'degree decreases')
        if min(len(top),len(bot))<2:
            levels.append(dict(degree=d,constant_output=True));break
        nc.check(fmpz_poly(top).resultant(fmpz_poly(bot))!=0,
                 'lower-degree pair has no common root')
        pair=[top,bot];prices=[price(x) for x in pair]
        levels.append(dict(degree=d-1,outputs=prices,
                           paired_gain=min(r['gain'] for r in prices)))
    result=dict(start=row['start'],n=row.get('n'),degrees=row.get('degrees'),
                input_degree=max(r['degree'] for r in row['outputs']),levels=levels)
    print(json.dumps({**{k:v for k,v in result.items() if k!='levels'},
                     'levels':[{**{k:v for k,v in lev.items() if k!='outputs'},
                                'outputs':[{k:v for k,v in x.items() if k!='polynomial'}
                                           for x in lev.get('outputs',[])]}
                               for lev in levels]}),flush=True)
    return result


if __name__=='__main__':
    rows=[]
    for stem in ('nonlinear_contact','graded_contact'):
        for row in json.loads((HERE/(stem+'.json')).read_text())['rows']:
            rows.append(run(row))
            (HERE/'endpoint_elimination.json').write_text(json.dumps(
                dict(checks=nc.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',nc.CHECKS,flush=True)
