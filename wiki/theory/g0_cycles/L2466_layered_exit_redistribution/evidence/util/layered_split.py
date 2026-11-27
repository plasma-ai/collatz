"""Complete width-two exit labels for the binary width-one counterexample."""
from collections import defaultdict, Counter
from itertools import product
from math import gcd
from donor_cycles import need
from exit_split import setup,nums
from donor_width import full_join

WORD=(1,2,1,2,2,1,1,1,2,2,2,1,1,2,1,1,2,1,2,2,2,2,2,2,2)
HIGH_WORD=(1,1,1,1,1,2,2,2,1,2,1,2,2,2,1,2,2,1,2,2,1,2,2,2,1,1,2,2,2)

def solve_layers(w,H=2,q=3):
    w,ns,delta,groups=setup(w,q)
    weights=[p[0] for p in groups]
    exits=[w[p[1][-1]] for p in groups]
    g=gcd(ns[0],delta);E=len(groups);cut=E//2
    def halves(lo,hi):
        out=[]
        for s in product(range(H+1),repeat=hi-lo):
            if any(exits[lo+j]+s[j+1]-s[j]<1 for j in range(len(s)-1)):
                continue
            r=sum(weights[lo+j]*2**v for j,v in enumerate(s))%g
            out.append((r,s))
        return out
    left=halves(0,cut);right=halves(cut,E)
    lc=Counter((s[0],s[-1],min(s),max(s)) for _,s in left)
    rc=Counter((s[0],s[-1],min(s),max(s)) for _,s in right)
    covered=0
    for (lf,ll,lmin,lmax),ln in lc.items():
        for (rf,rl,rmin,rmax),rn in rc.items():
            if min(lmin,rmin)==0 and max(lmax,rmax)==H and exits[cut-1]+rf-ll>=1 and exits[-1]+lf-rl>=1:
                covered+=ln*rn
    if set(w)<={1,2} and H==2:
        # A second count: trace of the three-level transition matrix,
        # minus the colorings missing either extreme level.
        matrix=[[int(v-u>=-1) for v in range(3)] for u in range(3)]
        power=[[int(i==j) for j in range(3)] for i in range(3)]
        for _ in range(E):
            power=[[sum(power[i][k]*matrix[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        expected=sum(power[i][i] for i in range(3))-2**(E+1)+1
        need(covered==expected,'complete width-two profile count')
    table=defaultdict(list)
    for r,s in right:
        table[r].append(s)
    admitted=[];loss_hist=Counter();minimum_decreases=0
    for r,l in left:
        for rr in table.get((-r)%g,[]):
            s=l+rr
            if min(s)!=0 or max(s)!=H:
                continue
            if exits[cut-1]+rr[0]-l[-1]<1 or exits[-1]+l[0]-rr[-1]<1:
                continue
            labels=[0]*len(w)
            for v,(_,inds) in zip(s,groups):
                for j in inds:
                    labels[j]=v
            f=tuple(e+labels[(i+1)%len(w)]-labels[i] for i,e in enumerate(w))
            nt,dt=nums(f,q)
            need(all(e>=1 for e in f),'legal labels')
            need(dt==delta and sum(f)==sum(w),'same counts')
            need(2**labels[0]*nt[0]==sum(wt*2**s_i for wt,s_i in zip(weights,s)),'layer numerator')
            need(nt[0]%g==0,'whole gcd')
            need(all(y<=2**H*x and x<=2**H*y for x,y in zip(ns,nt)),'profile height')
            loss=E-sum(e>1 for e in f)
            need(loss>=0,'exit nonincrease')
            if set(w)<={1,2}:
                need(loss>0,'binary nonconstant saves')
            loss_hist[loss]+=1
            smaller=min(nt)<min(ns)
            minimum_decreases+=smaller
            admitted.append(dict(group_labels=s,word=f,loss=loss,minimum_numerator=min(nt),
                                 maximum_numerator=max(nt),minimum_decreases=smaller))
    return dict(H=H,word=w,K=len(w),A=sum(w),E=E,g=g,Delta=delta,N=ns[0],
                left_rows=len(left),right_rows=len(right),admitted=len(admitted),loss_hist=dict(loss_hist),
                covered=covered,minimum_decreases=minimum_decreases,matches=admitted)
