"""Exact finite certificates and scoped failures for a joint terminal cone.

All weights use integer fourth-root enclosures, no floating decisions.
Certified finite N values do not establish the all-N supplier. The bad
free-tail vectors are comparison-cone witnesses, not Collatz trajectories.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json

S = 1 << 100
H = 256
OUT = Path(__file__).resolve().parent.parent / 'output'
OUT.mkdir(exist_ok=True)

def check(v, msg):
    if not v:
        raise ArithmeticError(msg)

def T(x): return (3*x+1)//2 if x&1 else x//2
def ceil(x): return -((-x.numerator)//x.denominator)

@lru_cache(None)
def root(v):
    v=F(v)
    z=isqrt(isqrt(v.numerator*S**4//v.denominator))
    check(z**4*v.denominator <= v.numerator*S**4 < (z+1)**4*v.denominator,
          'integer fourth-root enclosure')
    return F(z,S),F(z+1,S)

@lru_cache(None)
def wt(o,t): return root(F(3**o,2**t))

def get_groups(N):
    selected=defaultdict(list)
    for x in range(ceil(N-1),ceil(2*N-1)):
        if not x&1: continue
        M=((x+1)&-(x+1)).bit_length()-1
        v=(x+1)>>M
        if 3**M*v%4==3:
            selected[M].append((3**M*v-1)//2)
    result={}
    for M,A in sorted(selected.items()):
        c=F(3,2)**M;NM=(c*N+1)/2
        lo,hi=ceil(NM-1),ceil(2*NM-1)
        O=list(range(lo+(lo%2==0),hi,2))
        check(set(A)<=set(O),'all actual image atoms retained')
        blo,bhi=wt(M,M)
        factor=(1+1/(c*N))/2**M
        result[M]={'A':A,'O':O,'wl':blo*factor,'wu':bhi*factor}
    return result

def mul(poly,form):
    out=defaultdict(F)
    for e,c in poly.items():
        for j,v in enumerate(form):
            ee=list(e);ee[j]+=1
            out[tuple(ee)]+=c*v
    return dict(out)

def bound_text(v, denom=10**9):
    z=v.numerator*denom//v.denominator
    return [str(F(z,denom)),str(F(z+1,denom))]

alo,ahi=wt(0,1);blo,bhi=wt(1,1);clo,chi=wt(1,2)
check(chi<1,'positive cycle contracts')
g1=( (1+blo)/(1-clo), (1+bhi)/(1-chi) )
g2=( (1+alo)/(1-clo), (1+ahi)/(1-chi) )
vertices=[{1:(F(0),F(0)),2:(F(0),F(0))},
          {1:(F(1),F(1)),2:(F(1),F(1))},
          {1:g1,2:g2}]

def certificate(N):
    groups=get_groups(N)
    originals=sorted(set(y for row in groups.values() for y in row['O']))
    # Store floor numerators instead of repeatedly adding Fractions.
    cur={x:x for x in originals};odd={x:0 for x in originals};p={x:0 for x in originals}
    worst_lo=F(0);worst_hi=F(0);worst_clock=0
    for h in range(1,H+1):
        for x in originals:
            lo,_=wt(odd[x],h-1)
            p[x]+=int(lo*S)
            odd[x]+=cur[x]&1;cur[x]=T(cur[x])
        Sl=F(0);Su=F(0)
        for M,row in groups.items():
            A,O=row['A'],row['O']
            pa=sum(p[x] for x in A);po=sum(p[x] for x in O)
            Sl+=row['wl']*3**M*pa/(po+h*len(O))
            Su+=row['wu']*3**M*(pa+h*len(A))/po
        check(Su<F(27,20),'all finite preceding clocks paid')
        if Su>worst_hi:worst_lo=Sl;worst_hi=Su;worst_clock=h
    check(all(x in (1,2) for x in cur.values()),'every terminal is in the actual 1,2 cycle')
    forms=[];free_lo=F(0);free_hi=F(0);ray_lo=F(0);ray_hi=F(0)
    for M,row in groups.items():
        A,O=row['A'],row['O']
        def prefix(xs): return F(sum(p[x] for x in xs),S),F(sum(p[x] for x in xs)+H*len(xs),S)
        def mass(xs,state):
            pairs=[wt(odd[x],H) for x in xs if cur[x]==state]
            return sum(v[0] for v in pairs),sum(v[1] for v in pairs)
        pl,pu=prefix(O);al,au=prefix(A)
        den={z:mass(O,z) for z in (1,2)}
        num={z:mass(A,z) for z in (1,2)}
        check(den[2][0]>0,'phase-two denominator positive')
        free_lo+=row['wl']*3**M*num[2][0]/den[2][1]
        free_hi+=row['wu']*3**M*num[2][1]/den[2][0]
        nl=sum(num[z][0]*vertices[2][z][0] for z in (1,2))
        nu=sum(num[z][1]*vertices[2][z][1] for z in (1,2))
        dl=sum(den[z][0]*vertices[2][z][0] for z in (1,2))
        du=sum(den[z][1]*vertices[2][z][1] for z in (1,2))
        ray_lo+=row['wl']*3**M*nl/du
        ray_hi+=row['wu']*3**M*nu/dl
        dlo=[];dhi=[];nlo=[];nhi=[]
        for v in vertices:
            dlo.append((pl+sum(den[z][0]*v[z][0] for z in (1,2)))/pl)
            dhi.append((pu+sum(den[z][1]*v[z][1] for z in (1,2)))/pl)
            nlo.append(row['wl']*3**M*(al+sum(num[z][0]*v[z][0] for z in (1,2)))/pl)
            nhi.append(row['wu']*3**M*(au+sum(num[z][1]*v[z][1] for z in (1,2)))/pl)
        forms.append((M,dlo,dhi,nlo,nhi))
    # Coefficientwise lower enclosure for B product D - sum N product D.
    P={(0,0,0):F(27,20)}
    for M,dl,du,nl,nu in forms:P=mul(P,dl)
    for i,(M,dl,du,nl,nu) in enumerate(forms):
        term={(0,0,0):F(1)}
        for j,(_,dlj,duj,nlj,nuj) in enumerate(forms):term=mul(term,nuj if i==j else duj)
        for e,c in term.items():P[e]-=c
    check(all(c>0 for c in P.values()),'all joint cycle-triangle coefficients strictly positive')
    if N in (F(615),F(1229,2)):
        check(free_lo>F(152,100),'unrestricted shared phase cone fails')
        check(ray_lo>F(138,100),'correct phase ratio without full amplitude price still fails')
    if N==F(1024):check(free_lo>F(27,20),'unrestricted shared phase cone still fails')
    result={'N':str(N),'cut':H,'actual_original_count':len(originals),
            'runs':list(groups),'max_prefix_clock':worst_clock,
            'max_prefix_interval':bound_text(worst_lo)+bound_text(worst_hi),
            'free_phase_two_limit_interval':bound_text(free_lo)+bound_text(free_hi),
            'correct_phase_ratio_unbounded_amplitude_limit_interval':bound_text(ray_lo)+bound_text(ray_hi),
            'terminal_states':[1,2],'cycle_triangle_vertices':['(0,0)','(1,1)','(g(1),g(2))'],
            'polynomial_degree':len(forms),'positive_coefficients':len(P),
            'minimum_coefficient_lower_enclosure':bound_text(min(P.values())),
            'all_horizons_below':'27/20'}
    print(json.dumps(result),flush=True)
    return result

def zero_heavy_relaxation():
    N=F(615);h=12;row=get_groups(N)[1];A=set(row['A']);O=row['O']
    at={};p={};os={};by=defaultdict(list)
    for x in O:
        y=x;o=0;total=F(0)
        for t in range(h):
            total+=wt(o,t)[0];o+=y&1;y=T(y)
        at[x]=y;p[x]=total;os[x]=o;by[y].append(x)
    pure={y:xs for y,xs in by.items() if set(xs)<=A}
    check(sum(len(xs) for xs in pure.values())==49,'49 pure selected originals')
    check(all(len({os[x] for x in xs})==1 for xs in pure.values()),
          'equal multipliers within each pure class')
    # u_y=1+L/f_max on pure selected merger classes, u_y=1 elsewhere.
    # Therefore all terminal variables are shared and >=1.
    L=F(10**6);lower={};upper={};Cl=F(0);Cu=F(0)
    for x in O:
        wl,wu=wt(os[x],h)
        lo,hi=p[x]+wl,p[x]+F(h,S)+wu
        if at[x] in pure:
            mx=max(os[z] for z in pure[at[x]])
            rl,ru=root(F(3)**(os[x]-mx))
            lo+=L*rl;hi+=L*ru;Cl+=rl;Cu+=ru
        lower[x]=lo;upper[x]=hi
    dl=sum(lower.values());du=sum(upper.values())
    max_over_mean=F(len(O))*max(upper.values())/dl
    term_lower=row['wl']*3*sum(lower[x] for x in A)/du
    check(max_over_mean<5,'no atom in M1 is heavy in the shared-tail relaxation')
    check(term_lower>F(16,10),'first class alone exceeds the complete coarsening allowance')
    result={'N':str(N),'M':1,'cut':h,'pool_count':len(O),'selected_count':len(A),
            'pure_selected_merger_classes':len(pure),
            'pure_capacity_interval':bound_text(Cl)+bound_text(Cu),
            'max_over_mean_upper':bound_text(max_over_mean),
            'first_weighted_term_lower':bound_text(term_lower),
            'scope':'shared nonnegative terminal relaxation, not an actual future'}
    print(json.dumps(result),flush=True)
    return result

if __name__ == '__main__':
    results={'zero_heavy_relaxation':zero_heavy_relaxation(),
             'certificates':[certificate(F(615)),certificate(F(1229,2)),certificate(F(1024))]}
    # Native controls retain their full cycles and homogeneous moment.
    check([((3*x-1)//2 if x&1 else x//2) for x in (5,7,10)]==[7,10,5], 'native minus cycle')
    check(F(9,8)>1,'native minus multiplier')
    five_lo,_=root(F(5,2));check(alo+five_lo>2,'native five homogeneous quarter-moment expansion')
    results['controls']='native minus expanding full cycle; native five moment expansion'
    (OUT/'exact_terminal.json').write_text(json.dumps(results,indent=2)+'\n')
