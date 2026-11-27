"""Exact source-relative offset graphs; native/signed controls only for closure."""
from collections import Counter
from math import isqrt
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from product_codes import need,step,literal


def pairs(x,theta=1):
    lo=((3-theta)*x+2)//3
    hi=(3+theta)*x//3
    for a in range(3,isqrt(hi)+1,2):
        low=max(a,(lo+a-1)//a)
        low+=1-low%2
        for b in range(low,hi//a+1,2):
            c=x-a*b
            need(c%2==0 and 3*abs(c)<=theta*x,'entire relative offset domain')
            yield a,b,c


def forward(x,e,S,a,b,d=1,m=3,theta=1,clock_match=True):
    y,ee=step(x,d,m)
    z,f=step(y,d,m)
    need((ee,e+f)==(e,S),'actual source two-edge clock')
    ap,u=step(a,d,m)
    bp,v=step(b,d,m)
    if min(ap,bp)<3:
        return None,'unit_or_small_factor'
    if clock_match and u+v!=S:
        return None,'clock'
    cp=z-ap*bp
    if 3*abs(cp)>theta*z:
        return None,'relative_offset'
    c=x-a*b
    U=u+v
    need(2**S*(m*m*a*b+m*d*(a+b)+d*d+2**U*cp)==
         2**U*(m*m*x+m*d+d*2**e),'forward and inverse offset row')
    return (ap,bp,cp),'ok'


def graph_source(name,w,d,m=3,theta=1,clock_match=True):
    xs=literal(w,d,m)
    if min(xs)<1:
        return dict(name=name,domain=False)
    nodes={}
    vertices=[]
    for i,x in enumerate(xs):
        for a,b,c in pairs(x,theta):
            nodes[(i,a,b)]=len(vertices)
            vertices.append((i,a,b,c))
    nxt=[-1]*len(vertices)
    reasons=Counter()
    for h,(i,a,b,c) in enumerate(vertices):
        out,reason=forward(xs[i],w[i],w[i]+w[(i+1)%len(w)],a,b,d,m,theta,clock_match)
        reasons[reason]+=1
        if out:
            ap,bp,_=out
            a2,b2=sorted((ap,bp))
            key=((i+2)%len(w),a2,b2)
            need(key in nodes,'complete next-state enumeration')
            nxt[h]=nodes[key]
    colors=[0]*len(vertices)
    cycles=[]
    for seed in range(len(vertices)):
        if colors[seed]:
            continue
        path=[]
        positions={}
        j=seed
        while j!=-1 and not colors[j]:
            colors[j]=1
            positions[j]=len(path)
            path.append(j)
            j=nxt[j]
        if j in positions:
            cycle=path[positions[j]:]
            aa,bb=vertices[j][1:3]
            A,B=[],[]
            a,b=aa,bb
            for _ in range(2*len(cycle)):
                A.append(a)
                B.append(b)
                a=step(a,d,m)[0]
                b=step(b,d,m)[0]
            need((a,b)==(aa,bb),'ordered pair closes after twice graph cycle')
            ka=next(n for n in range(1,len(A)+1) if A==A[:n]*(len(A)//n))
            kb=next(n for n in range(1,len(B)+1) if B==B[:n]*(len(B)//n))
            need(max(A+B)<max(xs),'relative factor height bound')
            cycles.append(dict(graph_length=len(cycle),ranks=[(ka,max(A)),(kb,max(B))],
                useful=any(r<(len(w),max(xs)) for r in [(ka,max(A)),(kb,max(B))]),
                vertices=[vertices[h] for h in cycle]))
        for h in path:
            colors[h]=2
    return dict(name=name,m=m,d=d,theta_numerator=theta,clock_match=clock_match,
                word=w,K=len(w),minimum=min(xs),maximum=max(xs),
                vertices=len(vertices),edges=sum(j!=-1 for j in nxt),
                exit_counts=dict(reasons),cycles=cycles)


def transient_test(limit=4095,theta=1,clock_match=True):
    counts=Counter()
    longest=[]
    miss=[]
    for x in range(3,limit+1,2):
        y,e=step(x,1)
        z,f=step(y,1)
        available=0
        for a,b,c in pairs(x,theta):
            counts['states']+=1
            out,reason=forward(x,e,e+f,a,b,theta=theta,clock_match=clock_match)
            counts[reason]+=1
            if out is None:
                continue
            available+=1
            xx,aa,bb=x,a,b
            rs=[]
            for _ in range(256):
                yy,ee=step(xx,1)
                zz,ff=step(yy,1)
                oo,rr=forward(xx,ee,ee+ff,aa,bb,theta=theta,clock_match=clock_match)
                if oo is None:
                    break
                ap,bp,cp=oo
                rs.append(dict(x=xx,a=aa,b=bb,c=xx-aa*bb,e=ee,f=ff,cp=cp))
                xx,aa,bb=zz,ap,bp
            else:
                raise ValueError('unclassified long ordinary prefix')
            if len(rs)>len(longest):
                longest=rs
                print('relative_prefix',len(rs),'x',x,'pair',a,b,'exit',rr,flush=True)
        counts['covered_x' if available else 'missing_x']+=1
        if not available and len(miss)<20:
            miss.append(x)
    return dict(limit=limit,theta_numerator=theta,clock_match=clock_match,
                counts=dict(counts),first_missing=miss,longest=longest)


if __name__=='__main__':
    controls=[('ordinary_fixed',[2],1,3),('minus5',[1,2],-1,3),
              ('minus17',[1,1,1,2,1,1,4],-1,3),
              ('negative5',[1,2],1,3),('negative17',[1,1,1,2,1,1,4],1,3),
              ('five13',[1,1,5],1,5),('five17',[1,3,3],1,5),
              ('five_basic',[1,4],1,5),
              ('native13',[1,1,1,3,1,1,1,1,1,2,1,2,1,2,5],13,3),
              ('native191',[2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4],191,3)]
    out=dict(controls=[],transients={})
    for args in controls:
        result=graph_source(*args)
        out['controls'].append(result)
        print('graph',json.dumps({k:v for k,v in result.items() if k!='cycles'}),flush=True)
    out['transients']=transient_test()
    (OUT/'relative_product_graph.json').write_text(json.dumps(out,indent=2)+'\n')
    print('SUMMARY',json.dumps({k:v for k,v in out['transients'].items() if k!='longest'}),flush=True)
