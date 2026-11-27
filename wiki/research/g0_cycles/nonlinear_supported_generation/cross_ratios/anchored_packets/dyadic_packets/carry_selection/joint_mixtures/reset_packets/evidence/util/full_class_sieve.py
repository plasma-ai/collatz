"""N1 first test in two explicit finite domains, at dyadic/triadic denominators <= 8.
Find all positive <=3-donor whole-clock mixtures targeting a balanced word or
one-prefix perturbation. Record the minimum largest literal block; no peak claim.
"""
import json,sys
from math import gcd
from itertools import combinations,product
from pathlib import Path
from arithmetic import carry,disc,canon,primitive
from compositions import compositions

def pre(w):
    s=0;c=0;ss=[0];cc=[0]
    for a in w:c=3*c+2**s;s+=a;ss.append(s);cc.append(c)
    return ss,cc

def targets(l,A):
    b=tuple((i+1)*A//l-i*A//l for i in range(l));d={}
    for i in range(l):
        u=b[i:]+b[:i]
        for j in range(l):
            for delta in (-1,0,1):
                v=list(u);v[j]+=delta;v[(j+1)%l]-=delta
                if min(v)<1:continue
                v=tuple(v);d[carry(v)]=v
    return d

def weights(r):
    seen=set()
    for N in (2,3,4,6,8):
        for a in compositions(N,r):
            g=gcd(*a)
            aa=tuple(x//g for x in a)
            if aa not in seen:seen.add(aa);yield aa

def test(w):
    l=len(w);A=sum(w);D=disc(w);g=gcd(carry(w),D);tgt=targets(l,A)
    # A full-class target can only be reached from full-class source.
    tgt={c:v for c,v in tgt.items() if gcd(c,D)==1}
    if g!=1:return dict(g=g,reach=False,skip='class obstruction')
    allp=[pre(w[p:]+w[:p]) for p in range(l)]
    Cs=[v[1][-1] for v in allp]
    full=None;mm=l+1;ex=None;nconf=0
    for r in (2,3):
        if r>l:continue
        for phases in combinations(range(l),r):
            for a in weights(r):
                N=sum(a);nconf+=1;num=sum(x*Cs[p] for p,x in zip(phases,a))
                if num%N:continue
                c=num//N
                if c not in tgt:continue
                v=tgt[c]
                if canon(v)==canon(w):continue
                vs,vc=pre(v);bounds=[0]
                for i in range(1,l+1):
                    if sum(x*2**allp[p][0][i] for p,x in zip(phases,a))!=N*2**vs[i]:continue
                    if sum(x*allp[p][1][i] for p,x in zip(phases,a))!=N*vc[i]:continue
                    bounds.append(i)
                if bounds[-1]!=l:raise ValueError('whole boundary mismatch')
                gap=max(b-a for a,b in zip(bounds,bounds[1:]));full=True
                if gap<mm:mm=gap;ex=dict(w=w,v=v,phases=phases,a=a,boundaries=bounds)
    return dict(g=g,reach=bool(full),mm=mm if full else None,ex=ex,configs=nconf)

def main():
    domains={}
    general=set()
    for l in range(2,8):
        A0=l
        while 2**A0<3**l:A0+=1
        for A in range(A0,min(2*l,A0+2)):
            if gcd(l,A)!=1:continue
            for w in compositions(A,l):general.add(canon(w))
    binary=set()
    for l in range(2,13):
        for w in product((1,2),repeat=l):
            if sum(w)==2*l or disc(w)<0 or gcd(sum(w),l)!=1:continue
            binary.add(canon(w))
    for name,ws in [('positive_compositions_l_le7',general),('binary_l_le12',binary)]:
        rows=[];n=0
        for w in sorted(ws,key=lambda x:(len(x),x)):
            if not primitive(w):continue
            r=test(w);r['w']=w;rows.append(r);n+=1
        counts=dict(words=len(rows),full_class=sum(r['g']==1 for r in rows),reachable=sum(r['reach'] for r in rows),
                    proper_blocks=sum(r['reach'] and r['mm']<len(r['w']) for r in rows),
                    blocks_atmost3=sum(r['reach'] and r['mm']<=3 for r in rows))
        print(name,json.dumps(counts),flush=True)
        print('examples',json.dumps([r for r in rows if r['reach'] and r['mm']<len(r['w'])][:5]),flush=True)
        print('nonfull',json.dumps([r['w'] for r in rows if r['g']>1][:10]),flush=True)
        domains[name]=dict(counts=counts,rows=rows)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(domains,indent=1))
if __name__=='__main__':main()
