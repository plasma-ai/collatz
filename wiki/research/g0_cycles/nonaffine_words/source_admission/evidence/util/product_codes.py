"""Exact two-factor polynomial code tests, including decorated inverse rows."""
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
ROOT=Path(__file__).resolve().parents[7]
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
sys.path.insert(0,str(HERE))
from arithmetic import literal,need,step
from word_controls import rational_cycle


def roots(product,total):
    if total<=0:
        return None
    disc=total*total-4*product
    if disc<0:
        return None
    r=isqrt(disc)
    if r*r!=disc or (total-r)%2:
        return None
    a,b=(total-r)//2,(total+r)//2
    if a<1 or b<1 or not(a%2 and b%2):
        return None
    need(a*b==product and a+b==total,'quadratic inverse')
    return a,b


def row_candidates(x,e,S,d,m,bound):
    # x=ab+c.  If clocks match, the exact two-step identity is
    # md(a+b)=m^2 c+md+d2^e-d^2-2^S c'.
    ans=[]
    for c in range(-bound,bound+1,2):
        if 3*abs(c)>x:
            continue
        for cp in range(-bound,bound+1,2):
            num=m*m*c+m*d+d*2**e-d*d-2**S*cp
            if num%(m*d):
                continue
            ab=roots(x-c,num//(m*d))
            if ab is None or min(ab)<3:
                continue
            a,b=ab
            ap,u=step(a,d,m)
            bp,v=step(b,d,m)
            xp,ee=step(x,d,m)
            xpp,ff=step(xp,d,m)
            if u+v!=S or (ee,ee+ff)!=(e,S):
                continue
            need(xpp==ap*bp+cp,'literal forward product row')
            need(x==a*b+c,'literal inverse product row')
            ans.append(dict(a=a,b=b,c=c,cp=cp,u=u,v=v))
    return ans


def code_source(name,w,d,m=3,bound=32):
    xs=literal(w,d,m)
    if min(xs)<=0:
        return dict(name=name,d=d,m=m,word=w,positive_domain=False)
    K=len(w)
    L=K//gcd(K,2)
    counts=Counter()
    witnesses=[]
    for start in range(gcd(K,2)):
        x=xs[start]
        for row in row_candidates(x,w[start],w[start]+w[(start+1)%K],d,m,bound):
            counts['initial_rows']+=1
            aa,bb=row['a'],row['b']
            a,b=aa,bb
            records=[]
            failure=''
            for j in range(L):
                i=(start+2*j)%K
                c=xs[i]-a*b
                if min(a,b)<3 or abs(c)>bound or 3*abs(c)>xs[i]:
                    failure='offset_or_factor_guard'
                    break
                ap,u=step(a,d,m)
                bp,v=step(b,d,m)
                if u+v != w[i]+w[(i+1)%K]:
                    failure='clock'
                    break
                records.append(dict(i=i,a=a,b=b,c=c,u=u,v=v))
                a,b=ap,bp
            if not failure and sorted((a,b)) != sorted((aa,bb)):
                failure='seam'
            if failure:
                counts[failure]+=1
                if len(witnesses)<2:
                    witnesses.append(dict(start=start,initial=row,failure=failure,rows=records))
                continue
            counts['closed_codes']+=1
            # Ordered period is L or 2L.  Count actual component periods;
            # an odd source is never credited with halving a repetition.
            A=[r['a'] for r in records]
            B=[r['b'] for r in records]
            if (a,b)!=(aa,bb):
                A,B=A+B,B+A
            ka=next(j for j in range(1,len(A)+1) if A==A[:j]*(len(A)//j))
            kb=next(j for j in range(1,len(B)+1) if B==B[:j]*(len(B)//j))
            need(max(A+B)<max(xs),'positive small-offset factor height')
            usable=[(ka,max(A)),(kb,max(B))]
            useful=any(rank<(K,max(xs)) for rank in usable)
            counts['useful' if useful else 'rank_failure']+=1
            witnesses.append(dict(start=start,initial=row,rows=records,
                                  ranks=usable,useful=useful))
    return dict(name=name,d=d,m=m,word=w,positive_domain=True,K=K,
                minimum=min(xs),maximum=max(xs),counts=dict(counts),witnesses=witnesses)


def zero_offset_transients(limit=100001):
    records=[]
    counts=Counter()
    # The first two-step product rule is exact on some integer transients.
    # Passing one row is never called cycle closure.
    for x in range(1,limit,2):
        y,e=step(x,1)
        z,f=step(y,1)
        if (2**e+2)%3:
            continue
        ab=roots(x,(2**e+2)//3)
        if ab is None:
            continue
        a,b=ab
        ap,u=step(a,1)
        bp,v=step(b,1)
        need(u+v==e+f and ap*bp==z,'zero-offset two-step row')
        counts['rows']+=1
        counts['both_nontrivial' if a>1 and b>1 else 'unit_factor']+=1
        if len(records)<15 or (a>1 and b>1 and not any(r['a']>1 and r['b']>1 for r in records)):
            records.append(dict(x=x,e=e,f=f,a=a,b=b,ap=ap,bp=bp))
    return dict(limit_exclusive=limit,counts=dict(counts),examples=records)


def zero_offset_control(name,w,d,m):
    xs=literal(w,d,m)
    out=[]
    for i,x in enumerate(xs):
        e=w[i]
        if (2**e+m-d)%m:
            continue
        ab=roots(x,(2**e+m-d)//m)
        if ab:
            ap,u=step(ab[0],d,m)
            bp,v=step(ab[1],d,m)
            need(u+v==e+w[(i+1)%len(w)] and ap*bp==xs[(i+2)%len(w)],'control product row')
            out.append(dict(i=i,pair=ab,target_pair=(ap,bp)))
    return dict(name=name,rows=out)


def polynomial_first_rows():
    negative=literal([1],1)
    need(negative==[-1],'negative unit fixed control')
    hn=3*negative[0]**2+2*negative[0]
    need(hn==1 and step(hn,1)==(1,2),'negative control maps to the trivial positive cycle')
    w=[1]*12+[2,3,7]
    d=2428309
    xs=literal(w,d)
    a,b=xs[0],xs[1]
    h=3*a*b+d*(a+b)
    ap,u=step(a,d)
    bp,v=step(b,d)
    hp,e=step(h,d*d)
    need((hp,e)==(ap*bp,u+v),'formal product exact first row')
    q=d*d
    need(gcd(h,q)==1 and gcd(ap*bp,q)==1,'squared conductor at nonlinear seed')
    # Rational discriminants for the inverse unit product split cannot be
    # squares: the source conductor is squarefree and >1.
    p=186793
    need(d==13*p and all(p%k for k in range(2,isqrt(p)+1)),'source squarefree conductor')
    rational=[]
    for i,X in enumerate(rational_cycle(w)):
        S=Fraction(2**w[i]+2,3)
        disc=S*S-4*X
        is_square=(disc>=0 and isqrt(disc.numerator)**2==disc.numerator and
                   isqrt(disc.denominator)**2==disc.denominator)
        need(not is_square,'prime rational split has no rational roots')
        rational.append(dict(i=i,sum=str(S),discriminant=str(disc),square=is_square))
    return dict(source=d,first_pair=(a,b),H=h,target=hp,clock=e,
                normalized_seed_conductor=q,rational_inverse=rational,
                negative_fixed=dict(source=-1,polynomial_seed=hn,target=1,nontrivial=False))


if __name__=='__main__':
    controls=[('ordinary_fixed',[2],1,3),('negative_fixed',[1],1,3),('minus5',[1,2],-1,3),
              ('minus17',[1,1,1,2,1,1,4],-1,3),
              ('negative5',[1,2],1,3),('negative17',[1,1,1,2,1,1,4],1,3),
              ('five13',[1,1,5],1,5),('five17',[1,3,3],1,5),
              ('five_basic',[1,4],1,5),
              ('native13',[1,1,1,3,1,1,1,1,1,2,1,2,1,2,5],13,3),
              ('prime',[1]*12+[2,3,7],2428309,3)]
    out=dict(zero_offset=zero_offset_transients(),polynomial=polynomial_first_rows(),
             zero_controls=[zero_offset_control(n,w,d,m) for n,w,d,m in controls],
             offset_controls=[code_source(n,w,d,m) for n,w,d,m in controls])
    bank=json.loads((ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/assets/plus_sources.json').read_text())
    out['offset_bank']=[code_source('plus_'+str(i),s['word'],s['d']) for i,s in enumerate(bank)]
    (OUT/'product_codes.json').write_text(json.dumps(out,indent=2)+'\n')
    print('zero_offset',json.dumps(out['zero_offset']),flush=True)
    print('zero_controls',json.dumps(out['zero_controls']),flush=True)
    print('offset_controls',json.dumps([{k:v for k,v in r.items() if k!='witnesses'} for r in out['offset_controls']]),flush=True)
    total=Counter()
    for r in out['offset_bank']:
        total.update(r.get('counts',{}))
    print('offset_bank',dict(total),flush=True)
