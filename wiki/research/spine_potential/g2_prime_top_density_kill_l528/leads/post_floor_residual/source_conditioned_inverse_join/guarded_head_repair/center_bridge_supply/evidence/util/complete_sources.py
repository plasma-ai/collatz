"""Complete finite-source tests of unbounded-tail center bridges.

Every candidate source in the positive-carry bound is followed to {1,2};
unknown hitting is never treated as failure. Literal source and clock
certificates admit all head lengths and counts for these finite fixtures.
"""
from fractions import Fraction as F
import json
from util.center_math import MAPS, check, literal, clock

def closed_path(n):
    xs, w, seen = [n], "", set()
    while n != 1:
        check(n not in seen and len(w)<10000, ("unclosed source",xs[0]))
        seen.add(n)
        bit=n%2; w+=str(bit)
        n=(3*n+1)//2 if bit else n//2
        xs.append(n)
    return xs,w

def six_free(n):
    a=b=0
    while n%2==0: n//=2; a+=1
    while n%3==0: n//=3; b+=1
    return a,b,n

def fixed_anchor_test(n):
    centers=[c for c,_ in MAPS['p3'][2]]
    xs,w=closed_path(n)
    Dn=2*w.count('1')-len(w)
    out={}
    for c1 in centers:
        a1,b1,h=six_free(n-c1)
        possible=[]; accepted=[]
        for c2 in centers:
            # gamma>1 iff m-c2<n-c1. The common 6-free part is necessary.
            a=0
            while 2**a*h <= n-c1:
                b=0
                while 2**a*3**b*h <= n-c1:
                    m=c2+2**a*3**b*h
                    if m>0 and m%3 and (2**a*3**b*h<n-c1 or m<n):
                        ys,v=closed_path(m)
                        Dm=2*v.count('1')-len(v)
                        gamma=F(n-c1,m-c2)
                        possible.append((m,c2,str(gamma)))
                        # At 1 the remaining ratio must be an integer power
                        # of 3/4. Its prime exponents satisfy 2*e3+e2=0.
                        if Dm+a+2*b == Dn+a1+2*b1:
                            delta=(b1-b)-(v.count('1')-w.count('1'))
                            ww=w+'10'*max(-delta,0)
                            vv=v+'10'*max(delta,0)
                            check(clock(vv)/clock(ww)==gamma, 'cycle ratio')
                            from util.center_math import value
                            check(value(F(c1),ww)==value(F(c2),vv), 'anchor replay')
                            accepted.append((m,c2,str(gamma)))
                    b+=1
                a+=1
        out[str(c1)]={"candidates":possible,"all_time_accepted":accepted}
    return {"n":n,"fixed_splice_s":0,"results":out}

def all_head_atlas(n,t):
    xs,w=literal(n,t)
    y=xs[-1]; A=clock(w)
    cap=(F(y)/A).numerator//(F(y)/A).denominator
    centers=[c for c,_ in MAPS['p3'][2]]
    gains=[]
    for m in range(1,cap+1):
        if m%3==0: continue
        ys,v=closed_path(m)
        if y not in ys: continue
        M=ys.index(y); v=v[:M]; gamma=clock(v)/A
        if gamma<1 or (gamma==1 and m>=n): continue
        represented=[]
        for s in range(t+1):
            As=clock(w[:s])
            for c1 in centers:
                for c2 in centers:
                    if xs[s]-c1 == gamma*As*(m-c2):
                        represented.append((s,c1,c2))
        gains.append({"m":m,"M":M,"P":v.count('1'),"gain":str(gamma),
                      "unbounded_tail_CCB":represented})
    return {"n":n,"t":t,"endpoint":y,"cap":cap,"gains":gains}

if __name__=='__main__':
    for n in (27,31,127,1567):
        result=fixed_anchor_test(n)
        if n in (27,127):
            check(all(not row['all_time_accepted'] for row in result['results'].values()),
                  ('fixed-anchor exception',n))
        print(json.dumps(result),flush=True)
    for n,t in ((31,55),(31,56),(1567,7),(8191,0)):
        result=all_head_atlas(n,t)
        if (n,t)==(31,55): check(not result['gains'],'31 prefix')
        if (n,t)==(31,56): check([row['m'] for row in result['gains']]==[23],'31 first gain')
        if n==1567:
            check([r['m'] for r in result['gains']]==[703,937,1055,1249,1406], '1567 complete pool')
            check(all(not r['unbounded_tail_CCB'] for r in result['gains']), '1567 atlas')
        if n==8191:
            check([r['m'] for r in result['gains']]==[4255,6383], '8191 complete pool')
            check(all(not r['unbounded_tail_CCB'] for r in result['gains']), '8191 atlas')
        print(json.dumps(result),flush=True)
