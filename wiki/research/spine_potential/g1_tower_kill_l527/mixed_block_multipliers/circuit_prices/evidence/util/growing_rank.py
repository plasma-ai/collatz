"""Complete covariance repair beyond the quartic frequency lattice.

All Gram entries are exact sums of the full multiplier/product coefficients.
The two directions contain every positive-time covariance at cuts 76,84.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json

from . import circuit_price as C
from . import circuit_repair as CR
from sympy import Matrix, Rational, factorint

OUT=Path(__file__).resolve().parents[1] / 'output'

def scale(poly,a):
    return {k:v*a for k,v in poly.items() if v*a}

def positive_weight(N):
    residual=C.mul(C.A,C.graph(N))
    weight=C.add(C.corr(C.A),C.corr(residual))
    return {k:v for k,v in weight.items() if k[0]>0}

def fit(N,basis,coefficients=None):
    images=[]
    for p in basis:
        h=C.mul(C.A,p)
        images.append((h,C.mul(h,C.graph(N))))
    gram=Matrix([[Rational(C.dot(h,k)+C.dot(hz,kz))
                  for k,kz in images] for h,hz in images])
    alpha=([F(1)]+[C.qsym(x) for x in -gram[1:,1:].inv()*gram[1:,0]]
           if coefficients is None else coefficients)
    h={};hz={}
    for a,(b,bz) in zip(alpha,images):
        h=C.add(h,scale(b,a));hz=C.add(hz,scale(bz,a))
    C.require(h.get(C.ORIGIN)==1 and all(k[0]>0 or k==C.ORIGIN for k in h),
              'entire time-zero row one')
    # Re-expand hZ rather than trusting a Gram formula alone.
    C.require(hz==C.mul(h,C.graph(N)),'whole literal source convolution')
    E=C.dot(h,h)+C.dot(hz,hz)
    C.require(E==C.qsym((Matrix(alpha).T*gram*Matrix(alpha))[0]),'Gram price')
    return dict(N=N,alpha=list(map(str,alpha)),gram=[list(map(str,r)) for r in gram.tolist()],
                energy=str(E),energy_decimal=float(E),multiplier_norm=str(C.dot(h,h)),
                product_norm=str(C.dot(hz,hz)),terms=len(h),product_terms=len(hz),
                last_product_time=max(k[0] for k in hz)),alpha

def lattice_classes(N,edges):
    graph=C.graph(N)
    primes=sorted({p for t,v,e in list(graph)+edges
                   for z in [v.numerator,v.denominator] for p in factorint(z)})
    def vec(k):
        return Matrix(CR.coordinate(k,primes))
    mat=Matrix.hstack(*(vec(k) for k in edges))
    piv=mat.T.rref()[1]
    inv=mat[list(piv),:].inv()
    def signature(k):
        v=vec(k);x=inv*v[list(piv),:]
        residual=v-mat*x
        return tuple(residual)+tuple(xi%1 for xi in x)
    groups=defaultdict(dict)
    for k,v in graph.items():
        groups[signature(k)][k]=v
    rebuilt=dict(C.ONE)
    for g in groups.values():
        rebuilt=C.add(rebuilt,C.corr(g))
    zero=signature(C.ORIGIN)
    raw=C.add(C.ONE,C.corr(graph))
    projected={k:v for k,v in raw.items() if signature(k)==zero}
    C.require(projected==rebuilt,'complete arbitrary timed-coset identity')
    spatial_rank=mat[1:,:].rank()
    heads=[0]+[t+1 for t in range(N-1) if C.XS[t]%2==0]
    return dict(N=N,lattice_rank=mat.rank(),spatial_rank=spatial_rank,
                occupied_cosets=len(groups),head_count=len(heads),
                energy_floor=1+len(groups),
                groups=[sorted(k[0] for k in g) for g in groups.values()])

def main():
    lattices={
        'time':[(1,F(1),0)],
        'run':[CR.W],
        'quartic_plus_time':[CR.W]+CR.EDGES+[(1,F(1),0)],
    }
    cosets=[]
    for name,edges in lattices.items():
        for N in [76,84]:
            row=lattice_classes(N,edges);row['name']=name;cosets.append(row)
            print('cosets',name,N,row['occupied_cosets'],row['energy_floor'],flush=True)
    p0=positive_weight(76);p1=positive_weight(84)
    added=C.add(p1,scale(p0,F(-1)))
    basis=[C.ONE,p0,added]
    before,old=fit(76,basis)
    after,new=fit(84,basis)
    inherited,_=fit(84,basis,old)
    one_old,_=fit(76,[C.ONE,p0])
    one_new,_=fit(84,[C.ONE,p1])
    out=dict(source=871,cuts=[76,84],cosets=cosets,
             support_sizes=[len(p0),len(added)],before=before,after=after,
             inherited=inherited,one_old=one_old,one_new=one_new,
             increment=str(F(after['energy'])-F(before['energy'])),
             return_forcing=str(F(inherited['energy'])-F(before['energy'])),
             retuning_saving=str(F(inherited['energy'])-F(after['energy'])))
    C.require(F(out['increment'])>0,'specified full-rank repair still has positive increment')
    print('whole covariance',before['energy_decimal'],after['energy_decimal'],
          inherited['energy_decimal'],'increment',out['increment'],flush=True)
    print('one-step',one_old['energy_decimal'],one_new['energy_decimal'],flush=True)
    C.require(F(after['energy'])<F(5151,100),'escapes the entire old quartic lattice')
    # Prefix-adapted, nested correction through both deep runs and all
    # intervening even halvings: no direction uses a later prefix here.
    covariances=[]
    cumulative=[]
    old_alpha=None
    old_price=None
    for N in [76,84,91]:
        covariances.append(positive_weight(N))
        nested=[C.ONE]+covariances
        row,alpha=fit(N,nested)
        if old_alpha is not None:
            carried,_=fit(N,nested,old_alpha+[F(0)])
            row['inherited']=carried
            row['forcing']=str(F(carried['energy'])-old_price)
            row['new_credit']=str(F(carried['energy'])-F(row['energy']))
            row['net_increment']=str(F(row['energy'])-old_price)
            C.require(F(row['net_increment'])>0,'two full-return net costs')
        print('nested return',N,row['energy_decimal'],row.get('net_increment','initial'),flush=True)
        cumulative.append(row)
        old_alpha=alpha;old_price=F(row['energy'])
    out['nested_returns']=cumulative
    out['cumulative_increment']=str(F(cumulative[-1]['energy'])-F(cumulative[0]['energy']))
    (OUT/'growing_rank.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
