"""Exact p=33/32 source normalization and native signed-reveal first tests.

This checks a conditional all-height normalization theorem; the uniform
native signed-moment estimate itself remains an explicit hypothesis.
All roots and comparisons use rational outward enclosures.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
import sys

OUT=Path(__file__).resolve().parents[1]/'output'
from source_norm import model, need, root

BITS=64
SCALE=1<<BITS

def iroot(n,k):
    if not n:
        return 0
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            need(x**k<=n<(x+1)**k,'integer root enclosure')
            return x
        x=y

def power_bounds(x,p,q):
    n=(x.numerator**p << (BITS*q))//(x.denominator**p)
    z=iroot(n,q)
    return F(z,SCALE),F(z+1,SCALE)

def mul(x,y):
    return x[0]*y[0],x[1]*y[1]

q=power_bounds(F(3),33,64)
r=power_bounds(F(2),33,64)
lam=((1+q[0])/(2*r[1]),(1+q[1])/(2*r[0]))
a=(q[0]/(2*r[1]-1),q[1]/(2*r[0]-1))
delta=((q[0]-1)/(q[0]+1),(q[1]-1)/(q[1]+1))
cinv=(2-1/r[0],2-1/r[1])
b=(2*q[0]**2/(r[1]*(1+q[0])),2*q[1]**2/(r[0]*(1+q[1])))

@lru_cache(None)
def radical(P,Q):
    return power_bounds(F(3**P,2**Q),33,64)

@lru_cache(None)
def weight(P,Q,K):
    return mul(radical(P,Q),(lam[0]**K,lam[1]**K))

def uniform_constants():
    need(3**63<2**100,'critical density above 63/100')
    need(100**1000<2**951*63**630*37**370,'entropy deficit above 49/1000')
    need(lam[1]<F(96601,100000),'rational lambda enclosure')
    C=cinv[1]*(a[1]*b[1]+F(1,2))
    need(C<F(13,5),'native moment constant under signed-debt hypothesis')
    need(12*F(13,5)**32<F(11,4)**33,'source mass and moment constant')
    rho=F(29,30);eta=F(4999,5000)
    need(F(96601,100000)**64000<2**49*(rho*rho*eta)**33000,
         'uniform p norm exponent after source mass')
    need(F(11,4)*eta**4200<F(6,5),'HIGH payment at every h>=4200')
    # Two-component carry potential for the exact tilted first-word measure.
    theta=(q[0]/(1+q[0]),q[1]/(1+q[1]))
    aa=power_bounds(F(2),1,32);bb=power_bounds(F(3),1,32)
    Rhi=aa[1]*(1-theta[0]+theta[0]/bb[0])
    need(theta[1]/bb[0]+6000*(Rhi-1)<0,'uniform carry Bellman coefficient')
    need(1/bb[0]+6000*aa[1]/bb[0]<6000,'forced odd initial carry norm')
    need(a[1]*b[1]<F(3,2),'initial carried norm coefficient')
    need(bb[1]*cinv[1]*36004<50000,'carried signed-debt implication')
    need(12*50000**32<40000**33,'carried Holder norm constant')
    need(40000*eta**55000<F(6,5),'carried HIGH normalization threshold')
    q5=power_bounds(F(5),33,64)
    need((1+q5[0])/(2*r[1])>1,'5x+1 reference factor does not decay')
    return dict(p='33/32',I_lower='49/1000',lambda_upper='96601/100000',
        moment_constant_upper='13/5',norm_constant_upper='11/4',
        relative_decay_upper='4999/5000',height_floor=4200,
        carry_alpha='1/32',carry_potential_constant=6000,
        carry_reference_contraction_upper=float(Rhi),
        carry_bellman_margin_lower=float(-(theta[1]/bb[0]+6000*(Rhi-1))),
        carried_initial_constant=18002,carried_positive_debt_allowance=18002,
        carried_moment_constant=50000,carried_norm_constant=40000,carried_height_floor=55000,
        caveat='Requires the native p-moment bound, or its sufficient global signed-debt bound.')

def census(path):
    N=None;native=[F(0),F(0)];qnative=[F(0),F(0)];ref=[F(0),F(0)];initial=[F(0),F(0)]
    for line in path.read_text().splitlines():
        fields=line.split('\t');tag=fields[0];z=list(map(int,fields[1:]))
        if tag=='meta':
            h,ell,m,N,n0,n1,states,positive_states=z
        elif tag=='native':
            P,Q,n=z;l,u=radical(P,Q)
            native[0]+=n*l;native[1]+=n*u
            l,u=root(F(3**P,2**Q));qnative[0]+=n*l;qnative[1]+=n*u
        elif tag=='reference':
            t,A,H,n=z;l,u=model(t,A,H,3);ref[0]+=n*l;ref[1]+=n*u
            l,u=mul(a,weight(t,A,H));initial[0]+=n*l;initial[1]+=n*u
    need(N is not None,'native metadata')
    normlo=power_bounds(N*native[0]**32,1,33)[0]
    normhi=power_bounds(N*native[1]**32,1,33)[1]
    need(normhi>=qnative[0],'global Holder majorant')
    budget=F(6,5)*(1<<(h-1))*F(29,30)**(2*h)
    if h==28:
        need(normhi-ref[0]<F(1,50)*budget,'finite global small-exponent moment repair')
    if h in (20,22,24,26,28):
        limit={20:'-0.004609',22:'0.013655',24:'0.016507',26:'0.016247',28:'0.019351'}[h]
        need(normhi-ref[0]<F(limit)*budget,'displayed finite global moment cost')
    base=((1<<(h-1))*lam[0]**(2*h),(1<<(h-1))*lam[1]**(2*h))
    output=dict(h=h,admitted=N,native_moment_bounds=list(map(str,native)),
        norm_bounds=list(map(str,(normlo,normhi))),initial_bounds=list(map(str,initial)),
        native_moment_over_lambda_reference=[float(native[0]/base[1]),float(native[1]/base[0])],
        norm_residual_over_HIGH=[float((normlo-ref[1])/budget),float((normhi-ref[0])/budget)],
        exact_norm_residual_upper=str((normhi-ref[0])/budget))
    reveal_path=path.with_name(path.stem+'_reveal.tsv')
    if reveal_path.exists():
        increments=defaultdict(lambda:[F(0),F(0)])
        ad=mul(a,delta)
        for line in reveal_path.read_text().splitlines():
            depth,P,Q,K,n=map(int,line.split('\t'))
            l,u=mul(ad,weight(P,Q,K));lo,hi=(n*l,n*u) if n>0 else(n*u,n*l)
            increments[depth][0]+=lo;increments[depth][1]+=hi
        debt=(sum(max(0,z[0]) for z in increments.values()),sum(max(0,z[1]) for z in increments.values()))
        if h==20:
            need(2*debt[1]<F('0.002971')*base[0],'displayed complete native signed-debt bound')
            need([r for r,z in sorted(increments.items()) if z[0]>0]==[1,5,13,14,16,29],
                 'positive complete-population reveal depths')
        upper=cinv[1]*(initial[1]+sum(z[1] for z in increments.values()))
        need(native[0]<=upper,'native terminal domination and signed telescoping')
        output['signed_debt_bounds']=list(map(str,debt))
        output['signed_debt_over_half_lambda_reference']=[float(2*debt[0]/base[1]),float(2*debt[1]/base[0])]
        output['increments']={r:list(map(str,z)) for r,z in sorted(increments.items())}
        output['native_moment_upper_from_reveals']=str(upper)
    path.with_name(path.stem+'_moment.json').write_text(json.dumps(output,indent=2))
    print(json.dumps({k:output[k] for k in ['h','admitted','native_moment_over_lambda_reference','norm_residual_over_HIGH']}
        |({'signed_debt_over_half_lambda_reference':output['signed_debt_over_half_lambda_reference']} if reveal_path.exists() else{})))
    return output

if __name__=='__main__':
    constants=uniform_constants()
    (OUT/'moment_constants.json').write_text(json.dumps(constants,indent=2))
    print('PASS exact uniform normalization constants; native signed-debt hypothesis remains open',flush=True)
    for arg in sys.argv[1:]:
        census(Path(arg))
