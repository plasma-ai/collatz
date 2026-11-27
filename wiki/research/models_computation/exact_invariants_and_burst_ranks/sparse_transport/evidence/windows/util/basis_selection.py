"""Build and check an all-target lift from one reduced augmented lattice basis."""
from fractions import Fraction as F
from pathlib import Path
import json
from flint import fmpz_mat
from codewords import codes
ROOT=Path(__file__).resolve().parents[1]/"output"
A,B=3**40,2**63

def need(v,msg):
    if not v:raise RuntimeError(msg)

def frac(x):return F(int(x.numerator),int(x.denominator))

def lift(eps,w,N,baseA=A,baseB=B,maxdigit=1):
    V=fmpz_mat([eps[i:i+w] for i in range(N)])
    rank=V.rank()
    if rank<w:return {'rank':rank}
    scale=2**180
    raw=fmpz_mat([[int(i==j) for j in range(N)]+[scale*int(V[i,j]) for j in range(w)] for i in range(N)])
    red,U=raw.lll(transform=True)
    need(U*raw==red and abs(int(U.det()))==1,'unimodular LLL')
    zero=[];nz=[]
    for row in red.tolist():
        row=list(map(int,row))
        (nz if any(row[N:]) else zero).append(row)
    method='reduced image'
    if len(nz)!=w:
        HH,TT=V.hnf(transform=True)
        G=fmpz_mat([[HH[i,j] for j in range(w)] for i in range(w)])
        R=fmpz_mat([[TT[i,j] for j in range(N)] for i in range(w)])
        method='HNF fallback'
    else:
        G=fmpz_mat([[x//scale for x in row[N:]] for row in nz])
        R=fmpz_mat([row[:N] for row in nz])
    need(R*V==G,'lifted image')
    C=G.inv()*R
    need(C*V==fmpz_mat([[int(i==j) for j in range(w)] for i in range(w)]), 'right inverse')
    K=max(max(sum(max(F(0),frac(C[i,j])) for i in range(w)),
              -sum(min(F(0),frac(C[i,j])) for i in range(w))) for j in range(N))*maxdigit
    def good(g):
        return K.numerator*baseB**g*baseA < K.denominator*(baseA-baseB)*baseA**g
    lo,hi=1,1
    while not good(hi):hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if good(mid):hi=mid
        else:lo=mid+1
    g=lo
    D=N-1+g
    # source-free ceiling B^w > 2 rho^D (Y0 + d); compare to Y0+d>=1.
    ceiling_positive=baseB**(w+D)>2*baseA**D
    member=None
    if D+w<=len(eps):
        coords=fmpz_mat([eps[D:D+w]])*G.inv()
        member=all(frac(coords[0,j]).denominator==1 for j in range(w))
    return {'rank':rank,'method':method,'member_at_D':member,'index':abs(int(G.det())), 'K_num':K.numerator,'K_den':K.denominator,
            'g':g,'D':D,'positive_source_free_margin':ceiling_positive,
            'certificate':{'prefix':eps[:N+w-1], 'G':[[int(G[i,j]) for j in range(w)] for i in range(w)],
                           'R':[[int(R[i,j]) for j in range(N)] for i in range(w)]}}
