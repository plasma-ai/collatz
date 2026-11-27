"""Literal first tests for the equal-odd suffix factorization and entry repair.

Derivation: reversing a common odd endpoint gives y=2^s*x+d and
s'=s+b-a, d'=(2^s'+2^b*d-1)/3. Binary suffixes force s>=0;
the exact rational offset bounds below justify that statement in the report.
The finite repair caps every intermediate s at 10 and extends each resulting
entry by its native minimum positive inverse exponent, at most 48 steps.
"""
from fractions import Fraction as F
import json
from time import monotonic

BLOCKS=((1,1,2,1,2),(1,2,1,1,2))
CASES=((12,2920730981538732438103,F(243,64)),
       (24,20127668544328291988181674056598127396565591,F(531441,65536)),
       (36,174224152747756474283323988432649966342519024263431618650347791831,F(27,16)))
fails=[]
def need(p,msg):
    if not p:fails.append(msg)

def affine(a):
    C=0;A=0
    for e in a:C=3*C+2**A;A+=e
    return 3**len(a),C,2**A

def suffix_bound(a,H):
    p,c,d=affine(a)
    return F(c,p)+F(d,p)*H

H=F(287,115)
need(suffix_bound(BLOCKS[1],H)==H,'head offset fixed bound')
need(suffix_bound(BLOCKS[0],H)<H,'other head bound')
cross_bounds=[]
for a in BLOCKS:
    for i,e in enumerate(a):
        if e==2:cross_bounds.append(suffix_bound(a[i+1:],H))
need(max(cross_bounds)==F(319,115)<4,'all possible first-crossing suffix bounds')

def states(a,cap=10):
    # Store backward exponents, explicitly capped at every intermediate state.
    out={(0,0):()};visited=1
    for e in reversed(a):
        nxt={}
        for (s,d),rev in out.items():
            for b in range(1,cap-s+e+1):
                sp=s+b-e
                if sp<0:continue
                num=2**sp+2**b*d-1
                if num%3:continue
                dp=num//3
                if dp<0:raise RuntimeError('nonnegative carry induction failed')
                if (dp%2==0)!=(sp==0):continue
                key=(sp,dp)
                if key in nxt and nxt[key]!=rev+(b,):
                    raise RuntimeError('different literal histories with same affine state')
                nxt[key]=rev+(b,)
        out=nxt;visited+=len(out)
    return out,visited

def literal(n,a):
    x=n
    for e in a:
        p=3*x+1
        if x<=0 or x%2!=1 or p%(2**e) or (p//2**e)%2!=1:
            raise RuntimeError('ordinary literal valuation failed')
        x=p//2**e
    return x

def greedy(y,cap=48):
    x=y;Q=F(1);best=(Q,y,());rev=();seen={x}
    for _ in range(cap):
        if x%3==0:break
        b=1 if x%3==2 else 2
        x=(2**b*x-1)//3;rev=rev+(b,);Q*=F(3,2**b)
        if x<=0 or x%2!=1:raise RuntimeError('bad inverse source')
        if Q>best[0]:best=(Q,x,rev)
        if x in seen:break
        seen.add(x)
    return best

def main():
    start=monotonic();rows=[]
    for K,m0,baseline in CASES:
        x0=36*m0+31;m=m0;es=[];heads=[x0]
        for _ in range(K):
            need(m%128 in (18,87),'unchanged inherited GE prefix')
            e=0 if m%128==18 else 1;es.append(e)
            m=(243*m+106+e)//128;heads.append(36*m+31)
        checkpoints=sorted({1,2,3,6,12,K})
        if K>=24:checkpoints.append(24);checkpoints=sorted(set(checkpoints))
        cases=[];previous_keys=set()
        for J in checkpoints:
            a=tuple(v for e in es[:J] for v in BLOCKS[e])
            st,nodes=states(a)
            need(previous_keys<=set(st),'bounded-state sets are nested along one future')
            previous_keys=set(st)
            best=(F(1),0,0,x0,(),());improvements=[];allone=F(1)
            for (s,d),rev in st.items():
                y=2**s*x0+d
                b=tuple(reversed(rev))
                need(sum(b)-sum(a)==s,'suffix price factored exactly')
                need(literal(y,b)==heads[J],'actual common future')
                need(F(d,2**s)<=F(287,115),'head carry bound')
                gain,z,pref=greedy(y)
                full=tuple(reversed(pref))+b
                need(literal(z,full)==heads[J],'complete proposed ancestor word')
                ratio=gain/2**s
                need(F(3**len(full),2**sum(full))/F(243,128)**J==ratio,
                     'full original head price, not a local prefix')
                if ratio>best[0]:best=(ratio,s,d,z,tuple(reversed(pref)),b)
                value=y+1;h=0
                while value%3==0:value//=3;h+=1
                allone=max(allone,F(3,2)**h/2**s)
                if ratio>baseline:improvements.append((ratio,s,d,z))
            R,s,d,z,pref,b=best
            cases.append(dict(J=J,states=len(st),visited=nodes,
                              ratio=str(R),baseline=str(baseline),over_baseline=str(R/baseline),
                              s=s,d=d,source=z,entry_word=pref,suffix_word=b,
                              pure_one_best=str(allone),improving_state_count=len(improvements)))
        rows.append(dict(K=K,n=x0,checkpoints=cases))
    print(json.dumps(dict(head_bound=str(H),cross_bounds=[str(x) for x in cross_bounds],
                         scale_cap=10,greedy_cap=48,cases=rows,
                         seconds=monotonic()-start,failures=fails),indent=2))
    raise SystemExit(bool(fails))

if __name__ == "__main__":
    main()
