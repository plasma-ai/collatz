"""Exact maximal-run returns and scoped mixed-word budget tests.

The cap is a finite experiment bound on the number of macro blocks, never
an assumption of divergence when it is reached. Individual block lengths
are unrestricted. Every reported finite source retains its original label.
"""
from collections import Counter
from fractions import Fraction

from .return_graph import T, affine, forest, require, returning


def v2(n):
    require(n>0,'positive valuation input')
    return (n & -n).bit_length()-1


def run_return(p,N,cap=64,a=3,b=1):
    x=p
    A,B,Q=1,0,1
    steps=0
    peak=p
    seen=set()
    for blocks in range(1,cap+1):
        require(x&1 and x>=p if blocks==1 else x&1 and x>N,
                'odd macro input and exterior guard')
        if x in seen:
            return dict(kind='cycle',end=x,blocks=blocks-1,steps=steps,
                        A=A,B=B,Q=Q,peak=peak)
        seen.add(x)
        z=(a-2)*x+b
        if z==0:
            return dict(kind='cycle',end=x,blocks=blocks-1,steps=steps,
                        A=A,B=B,Q=Q,peak=peak)
        k=v2(z)
        ak=a**k
        # Full affine coordinates of k consecutive odd steps.
        C=b*(ak-2**k)//(a-2)
        require(b*(ak-2**k)%(a-2)==0,'integer odd-block carry')
        A,B,Q=ak*A,ak*B+C*Q,Q*2**k
        x=(ak*x+C)//2**k
        steps+=k
        require(Q*x==A*p+B and x%2==0,'odd-run affine identity')
        peak=max(peak,x)
        v=v2(x)
        j=0
        # Decide the earliest return by exact shifts, not floating logs.
        while j<v and x>N:
            x//=2
            j+=1
        Q*=2**j
        steps+=j
        require(Q*x==A*p+B,'even-run affine identity')
        if x<=N:
            return dict(kind='return',end=x,blocks=blocks,steps=steps,
                        A=A,B=B,Q=Q,peak=peak)
        require(j==v and x&1,'unresolved exterior odd state')
    return dict(kind='unknown',end=x,blocks=cap,steps=steps,
                A=A,B=B,Q=Q,peak=peak)


def run_census(N):
    roots,root,size,_,_=forest(N)
    rows={p:run_return(p,N) for p in roots}
    require(all(r['kind']=='return' for r in rows.values()),
            'finite tested return domain, no extrapolation')
    if N<=4096:
        for p,row in rows.items():
            plain=returning(p,N,cap=row['steps'])
            require(plain==('return',row['end'],row['steps'],row['peak']),
                    'independent stepwise first-return comparison')
            cert=affine(p,row['steps'])
            require((cert['A'],cert['B'],cert['Q'])==
                    (row['A'],row['B'],row['Q']),'full affine coordinates')
    prefix=128
    weight={p:Fraction(0) for p in roots}
    for y in range(1,min(prefix,N)+1):
        if root[y]: weight[root[y]]+=Fraction(1,y*y)
    result=dict(N=N,roots=len(roots),max_blocks=max(r['blocks'] for r in rows.values()),
                block_histogram=Counter(r['blocks'] for r in rows.values()),profiles=[])
    for J in (1,2,4,8,16,32,64):
        dest={p:root[row['end']] if row['blocks']<=J else -1
              for p,row in rows.items()}
        unknown={0:False,-1:True}
        for p in roots:
            trail=[]
            seen=set()
            q=p
            while q not in unknown and q not in seen:
                seen.add(q)
                trail.append(q)
                q=dest[q]
            outcome=unknown[q] if q in unknown else False
            for q in trail: unknown[q]=outcome
        bad=[p for p in roots if unknown[p]]
        result['profiles'].append(dict(J=J,unresolved_sources=sum(size[p] for p in bad),
            exact_prefix_mass=str(sum((weight[p] for p in bad),Fraction(0)))))
    return result


def power_two_family(r):
    # Construct h with 2^h=-5 modulo 3^(2r), using the elementary order lift.
    h=2
    mod=9
    order=6
    for _ in range(2,2*r):
        newmod=3*mod
        candidates=[h+t*order for t in range(3)
                    if (pow(2,h+t*order,newmod)+5)%newmod==0]
        require(len(candidates)==1,'unique primitive-root exponent lift')
        h=candidates[0]
        mod=newmod
        order*=3
    terminal=1<<h
    b=(terminal+5)//(9**r)
    p=8**r*b-5
    require(b>0 and 9**r*b==terminal+5,'integer source construction')
    x=p
    for j in range(r):
        require(x%8==3,'full 110 source congruence')
        x=(9*x+5)//8
        require(x>p,'no intermediate macro return')
        require(x==9**(j+1)*8**(r-j-1)*b-5,'exact repeated affine word')
    require(x==terminal,'noncyclic power-of-two terminal')
    row=run_return(p,p,cap=r)
    require(row['kind']=='return' and row['blocks']==r,'arbitrary macro return length')
    require(row['peak']==2*terminal,'last odd step precedes final halving run')
    return dict(r=r,h=h,source=p if p.bit_length()<100 else None,
                source_bits=p.bit_length(),return_steps=row['steps'],
                return_blocks=row['blocks'],return_trace_loss_bound=str(Fraction(10,p))
                if p.bit_length()<100 else 'less than 10/p')


def E(p):
    require(p%8==1,'E=10 is a complete odd-even macro')
    return (3*p+1)//4


def W(p):
    require(p%8==3,'W=110 is a complete odd block')
    return (9*p+5)//8


def reaches_one(n):
    x=n
    seen=set()
    peak=n
    while x not in seen:
        seen.add(x)
        if x==1: return len(seen)-1,peak
        x=T(x)
        peak=max(peak,x)
        require(len(seen)<100000,'unresolved finite control, not convergence')
    raise RuntimeError('unexpected positive cycle in finite witness')


def mixed_budget_tests():
    rows=[]
    for s in range(3):
        # Actual E W^s E-boundary sources, when this congruence holds.
        found=0
        for u in range(1,5000):
            if v2(u)!=3*s or (u>>(3*s))%4!=1: continue
            p=8*u-7
            x=E(p)
            for _ in range(s): x=W(x)
            require(x==Fraction(3**(2*s+1)*(p+7),2**(3*s+2))-5,
                    'mixed macro formula')
            require(x<=p and (x<p or p==1),'s<=2 strict integer descent')
            found+=1
        rows.append(dict(s=s,complete_samples=found))
    p=36857
    x=E(p)
    for _ in range(3): x=W(x)
    require(x==39361 and x>p and x%8==1,'mixed expansion survives into E domain')
    steps,peak=reaches_one(p)
    recharge=[]
    for h in (3,5,8,12,16):
        p=(1<<(h+2))-7
        q=E(p)
        require(q==3*(1<<h)-5,'recharge family')
        before=v2(p+1)+v2(p+5)
        after=v2(q+1)+v2(q+5)
        require((before,after)==(2,h+2),'unbounded valuation replenishment')
        steps2,peak2=reaches_one(p)
        recharge.append(dict(h=h,p=p,q=q,fuel_before=before,fuel_after=after,
                             convergence_steps=steps2,orbit_peak=peak2))
    require(3**7-2**11==139,'expanding mixed-word denominator')
    cert=affine(36857,11)
    require((cert['A'],cert['B'],cert['Q'])==(2187,5069,2048),
            'same actual original source mixed affine word')
    return dict(descent=rows,expansion=dict(p=36857,q=x,steps=steps,peak=peak),
                recharge=recharge,mixed_word=cert)


def controls():
    minus=run_return(5,5,cap=2,a=3,b=-1)
    five=run_return(1,1,cap=2,a=5,b=1)
    require(minus['end']==5 and Fraction(minus['A'],minus['Q'])==Fraction(9,8),
            'minus cycle preserved')
    require(five['end']==1 and Fraction(five['A'],five['Q'])==Fraction(25,32),
            'five cycle preserved')
    return dict(minus=minus,five=five)
