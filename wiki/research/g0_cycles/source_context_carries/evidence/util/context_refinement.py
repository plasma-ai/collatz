"""Refine an exact affine relation through its actual cyclic contexts."""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from core import need, source, strip

HERE = Path(__file__).resolve().parent.parent


def quotient_data(w):
    c,xs,D,G=source(w)
    cuts=[i for i,e in enumerate(w) if e==1]
    q=len(cuts)
    ss=[(cuts[j]-cuts[j-1])%len(w) for j in range(q)]
    us=[(xs[i]-c)//(2*3**(s-1)) for i,s in zip(cuts,ss)]
    for j in range(q):
        need(xs[cuts[j]]==c+2*3**(ss[j]-1)*us[j],'paid quotient')
        need(3**ss[j]*us[j]+c==2**(2*ss[(j+1)%q]-1)*us[(j+1)%q],
             'quotient row')
    return c,xs,cuts,ss,us,D,G


def refine(w,phase_support,signs):
    c,xs,cuts,ss,us,D,G=quotient_data(w)
    q=len(us)
    supp=[cuts.index(i) for i in phase_support]
    need(sum(signs)==0,'initial affine count')
    need(sum(e*us[i] for e,i in zip(signs,supp))==0,'initial relation')
    need(len(set(ss[i] for i in supp))==1,'common initial depth')
    groups=[list(zip(supp,signs))]
    record=[]
    for t in range(q+1):
        layer=[]
        new=[]
        for group in groups:
            current=[((i+t)%q,e) for i,e in group]
            a=ss[current[0][0]]
            need(all(ss[i]==a for i,e in current),'current depth homogeneous')
            X=sum(e*us[i] for i,e in current)
            n=sum(e for i,e in current)
            by=defaultdict(list)
            for original,e in group:
                b=ss[(original+t+1)%q]
                by[b].append((original,e))
            ws={b:sum(e*us[(i+t+1)%q] for i,e in g) for b,g in by.items()}
            ns={b:sum(e for i,e in g) for b,g in by.items()}
            need(sum(4**b*x for b,x in ws.items())==2*(3**a*X+c*n),
                 'complete affine refinement identity')
            row=dict(depth=t,indices=[i for i,e in current],current_depth=a,
                     X=X,n=n,w=ws,counts=ns)
            if X==0 and n==0:
                h=0; carries={}
                for b in range(min(ws),max(ws)+1):
                    need((h+ws.get(b,0))%4==0,'integer carry')
                    h=(h+ws.get(b,0))//4
                    carries[b]=h
                need(h==0,'terminal carry')
                row['carries']=carries
                row['nonzero_cores']=[dict(value=strip(h)[0],ratio=str(Fraction(strip(h)[0],c)))
                                      for h in carries.values() if h]
            layer.append(row)
            if X==0 and n==0 and all(v==0 for v in ws.values()) and all(v==0 for v in ns.values()):
                new.extend(by.values())
        record.extend(layer)
        if not new:
            return dict(c=c,K=len(w),q=q,source_support=phase_support,
                        steps=record,terminal_depth=t)
        groups=new
    raise RuntimeError('primitive context refinement did not separate support')


def main():
    data=json.loads((HERE/'assets'/'words.json').read_text())
    print(list(data))
    candidates=[(k,w) for k,w in data.items() if len(w)==1224]
    need(len(candidates)==1,'unique 1224 input')
    key,w=candidates[0]
    result=refine(w,[3,309,615,921],[1,-1,1,-1])
    print('first split',key,'depth',result['terminal_depth'],'groups',len(result['steps']))
    for row in result['steps']:
        if any(row['w'].values()) or any(row['counts'].values()):
            print('defect',row['depth'],'n',row['n'],'counts',row['counts'],
                  'carry cores',row.get('nonzero_cores'))
    return result
