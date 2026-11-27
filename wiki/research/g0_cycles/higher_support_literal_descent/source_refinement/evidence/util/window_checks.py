"""Couple the newly decoded harmonic targets to positive-window rounding.

Exact rational bounds cover the whole independent rounding box at B_t=3^t.
This does not exclude different centers or correlated constructions outside
that box, and is not a theorem about all ordinary sources.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

from sympy import Matrix,eye

ROOT=next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence'))
from util.lift_checks import matrices,rounded
from util.arithmetic import literal
from util.common import prefix
from harmonic import source_case


def require(p,description):
    if not p:
        raise AssertionError(description)


def check():
    w=(1,)*12+(2,3,7);K=len(w);A=sum(w)
    M,inv,_,_=matrices(w,1)
    require(M*inv==eye(K),'exact positive-window matrix inverse')
    X=literal(w);rho=F(2**A,3**K);center=[3**t for t in range(K)]
    Z=[F(t) for t in M*Matrix(center)]
    L=Matrix(K,K,lambda j,t:M[j,t]*X[(j-t)%K])
    W=L*inv
    bounds=[]
    for j in range(K):
        C=sum(F(W[j,l])*Z[l]*(rho if W[j,l]>0 else 1) for l in range(K) if l!=j)
        bounds.append(F(W[j,j])+C/(Z[j]*(1 if C>=0 else rho)))
    bound=max(bounds)
    require(bound==F(19571675527308097573489,503677990982184994989),'exact box mean maximum')
    require(38<bound<39,'box means below thirty-nine')
    means=[F(x)/z for x,z in zip(L*Matrix(center),Z)]
    source_order=sorted(range(K),key=lambda j:X[j])
    up=[source_order.index(j) for j in range(K)]
    mean_order=sorted(range(K),key=lambda j:means[j])
    source=source_case(w)
    hits=next(row['hits'] for row in source['refinements'] if row['length']==K)
    records=[]
    for hit in hits:
        v=tuple(hit['word']);Y=literal(v)
        require(max(Y)>bound+12,'every window in this box fails the E consumer')
        target_order=sorted(range(K),key=lambda j:Y[j])
        matching=[target_order[mean_order.index(j)] for j in range(K)]
        for name,labels in [('up',up),('down',[K-1-j for j in up]),('height_match',matching)]:
            cert,kappa=rounded(w,v,3,1,labels,center)
            max_e=max(map(F,cert['E']))
            require(min(map(F,cert['B']))>0 and max_e>12,'positive windows fail E<12')
            require(cert['rank_down'],'independently checked rational maximum decrease')
            records.append(dict(word=v,labels=name,label_values=labels,kappa=str(kappa),
                                max_E=str(max_e),integer_bracket=[max_e.__floor__(),max_e.__ceil__()],
                                certificate=cert))
    return dict(status='passed',word=w,center=center,rho=str(rho),
                mean_bounds=list(map(str,bounds)),max_mean_bound=str(bound),records=records)
