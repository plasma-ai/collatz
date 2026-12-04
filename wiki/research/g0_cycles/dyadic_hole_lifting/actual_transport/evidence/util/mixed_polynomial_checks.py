"""First test of the full q-coefficient identity for genuine two-cluster H/L."""
from itertools import combinations
from collections import defaultdict
from math import gcd
from pathlib import Path
import json
from transport_checks import literals, Q, Z, form, height, need, intercept, tail, gi

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)


def polynomial(src,labels,lo,hi,W):
    inds=sorted(labels,key=lambda i:height(src,i))
    a,b,c=inds;hs=[height(src,i) for i in inds]
    if len(set(hs))!=3:return None
    f=form(src,tuple(labels))
    if not f:return None
    orient=1 if f['coeff'][c]>0 else -1
    f['coeff']={i:orient*v for i,v in f['coeff'].items()};f['u']*=orient
    m=hs[2]-hs[1];d=hs[1]-hs[0];g=(Z(1)<<gcd(m,d))-1
    U=f['u']/g
    ma,mb=(Q(2)**(m-W),Q(0)) if b in lo else (Q(0),Q(2)**m)
    ta=Q(2)**(m+d-W)
    A=dict(zip(inds,(U*ma,-U*ta,U*(ta-ma))))
    B=dict(zip(inds,(U*(mb-1),U,-U*mb)))
    for i in inds:need(Q(2)**W*A[i]+B[i]==f['u']*f['coeff'][i],'actual q-polynomial coefficients')
    f.update(polyA=A,polyB=B)
    return f


def main():
    out={}
    for name,src,windows in literals():
        lo,hi=list(windows[0]),list(windows[2]);t=min(hi)
        W=min(height(src,i) for i in hi)-min(height(src,i) for i in lo)
        groups=defaultdict(list)
        for a in lo:
            for b,c in combinations(hi,2):
                f=polynomial(src,(a,b,c),lo,hi,W)
                if f:
                    key=sum((f['polyA'].get(i,0)*src.mu(0,i)/src.mu(0,t) for i in hi),Q(0))
                    groups[key].append(f)
        count=zero=0;examples=[]
        for a,b in combinations(lo,2):
            for c in hi:
                g=polynomial(src,(a,b,c),lo,hi,W)
                if not g:continue
                key=sum((g['polyA'].get(i,0)*src.mu(0,i)/src.mu(0,t) for i in hi),Q(0))
                for f in groups.get(key,[]):
                    gam,w0=gi(src,f,g,lo)
                    AA={i:f['polyA'].get(i,0)-g['polyA'].get(i,0) for i in set(f['labels'])|set(g['labels'])}
                    BB={i:f['polyB'].get(i,0)-g['polyB'].get(i,0) for i in AA}
                    tilde=lambda i:tail(src,i)-src.mu(0,i)/src.mu(0,t)*tail(src,t)
                    kval=lambda V:sum((v*(intercept(src,i) if i in lo else -tilde(i)) for i,v in V.items()),Q(0))
                    K1,K0=kval(AA),kval(BB)
                    slope=sum((gam.get(i,0)*src.mu(0,i)/src.mu(0,t) for i in hi),Q(0))
                    need(f['value']-g['value']-src.F0*w0==Q(2)**W*K1+K0-tail(src,t)*slope,'complete grouped two-cluster identity')
                    need(slope==sum((BB.get(i,0)*src.mu(0,i)/src.mu(0,t) for i in hi),Q(0)),'leading high slope has vanished')
                    count+=1;zero+=not K1
                    if len(examples)<5:examples.append(dict(labels=[f['labels'],g['labels']],K1=str(K1),K0=str(K0),upper_slope=str(slope)))
        out[name]=dict(leading_matches=count,constant_leading_zero=zero,examples=examples)
        print(name,'leading matches',count,'leading constants zero',zero,flush=True)
    (HERE/'mixed_polynomial_checks_results.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
