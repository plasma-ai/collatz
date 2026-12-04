"""Every local valuation option and the prescribed-deficit greedy failure."""
from fractions import Fraction as F
import json

from .core import affine, need, orbit, seed_cost


def v2(n):
    n=abs(n)
    need(n>0,'zero valuation is not finite')
    return (n&-n).bit_length()-1


def options(x,nextx,e,nextbit,h,d,budget):
    """Every r up to the actual remaining budget, including optional r=0."""
    y=x-2*h
    need(y>0 and y%2==e,'native current input')
    z=(3*y+d)//2 if e else y//2
    need(z==nextx-3**e*h,'source-conditioned endpoint')
    n=z-2*d
    maximum=budget if n==0 else min(budget,v2(n)//2)
    result=[]
    for r in range(maximum+1):
        need(n%4**r==0,'entire local denominator')
        target=2*d+3**r*(n//4**r)
        if target%2!=nextbit or not (0<target<nextx):
            continue
        hh=(nextx-target)//2
        t=z
        for _ in range(r):
            need(t%2==0 and (t//2)%2==1,'literal J parity')
            t=(3*(t//2)+d)//2
        need(t==target,'literal J composition')
        need(2*4**r*hh==(4**r-3**r)*(nextx-2*d)+3**(r+e)*h,
             'coupled row')
        result.append((r,hh,target))
    return result


def main():
    w='11100'; v='1110100'; d=235
    xs=list(map(int,orbit(w,d))); ys=list(map(int,orbit(v,d)))
    need(xs==[893,1457,2303,3572,1786],'same complete source')
    need(ys==[365,665,1115,1790,895,1460,730],'new target')
    h0=(xs[0]-ys[0])//2
    expected=[264,396,594,1056,528]
    rows=[]
    for i,h in enumerate(expected):
        j=(i+1)%len(w)
        opts=options(xs[i],xs[j],int(w[i]),int(w[j]),h,d,3)
        chosen=next(t for t in opts if t[1]==expected[j])
        need(chosen[0]==int(i==2),'exact optional placement')
        rows.append(dict(i=i,h=h,choices=opts,chosen=chosen))
    h=h0; greedy=[]
    for i in range(len(w)):
        j=(i+1)%len(w)
        opts=options(xs[i],xs[j],int(w[i]),int(w[j]),h,d,3)
        greedy.append(dict(i=i,h=h,choices=opts))
        if not opts:break
        h=opts[0][1]
    need(greedy[-1]['i']==3 and not greedy[-1]['choices'],'greedy dead end')
    # Complete symbolic-output and canonical ordinary/native seed accounting.
    M=max(xs); Z=min(ys); U=v[:-1]
    A,S,Q=affine(U); delta=2*Q-A; J=Q*M-A*(M//2)-d*S; shift=F(J,delta)
    need(delta==47 and J==66787 and shift==1421,'full proper-arc divisor')
    cap=[]
    for j in range(len(U)+1):
        aj,sj,qj=affine(U[:j]);cap.append((F(aj*(M//2)+d*sj,qj),F(aj,qj)))
    cap.append((F(M),F(2)))
    low=max((cc-M)/bb for cc,bb in cap); high=min(cc/bb for cc,bb in cap)
    need(low<shift<high,'complete height interval')
    need((low,high) == (893,1786),'declared complete height interval')
    cost=[seed_cost(U,d),seed_cost(U,1)]
    need(cost[0]['e']==60 and cost[1]['e']==30,'actual canonical costs')
    # Every parity and the algebraic recurrence agree on local integer states.
    tests=0
    for dtest in (1,5,13,235):
        for x in range(3,100):
            e=x%2; xn=(3*x+dtest)//2 if e else x//2
            for h in range(1,(x-1)//2+1):
                got=options(x,xn,e,xn%2,h,dtest,4)
                brute=[]
                z=xn-3**e*h
                for r in range(5):
                    out=F(2*dtest)+F(3,4)**r*(z-2*dtest)
                    if out.denominator==1 and out%2==xn%2 and 0<out<xn:
                        brute.append((r,int((xn-out)/2),int(out)))
                need(got==brute,('valuation choices versus fractions',dtest,x,h))
                tests+=1
    need(tests == 9604, 'complete declared local comparison range')
    print(json.dumps(dict(source=xs,target=ys,source_word=w,target_word=v,offset=d,
                         rows=rows,greedy=greedy,retained_arc='0',U=U,
                         Delta=delta,J=J,h=str(shift),interval=[str(low),str(high)],
                         source_max=M,target_max=max(ys),canonical_costs=cost,
                         local_valuation_comparisons=tests)),flush=True)
