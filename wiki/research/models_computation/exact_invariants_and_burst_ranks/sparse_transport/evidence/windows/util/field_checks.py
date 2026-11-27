"""Binary sliding windows with superexponential index but unit relative lift norm."""
from pathlib import Path
from fractions import Fraction
from flint import fmpz_mat
import json
ROOT=Path(__file__).resolve().parents[1]/"assets"

from common import need

rows=[]
# Irreducibility and primitivity for these test degrees are checked by the full cycle.
for r,polynomial in ((2,0b111),(3,0b1011),(4,0b10011),(5,0b100101),(6,0b1000011),(7,0b10000011)):
    w=2**r-1; x=1; elements=[]
    for _ in range(w):
        elements.append(x)
        x<<=1
        if x&(1<<r):x^=polynomial
    need(x==1 and len(set(elements))==w and set(elements)==set(range(1,2**r)), 'primitive multiplicative cycle')
    word=[x&1 for x in elements]
    V=fmpz_mat([[word[(m+j)%w] for j in range(w)] for m in range(w)])
    c=2**(r-2)
    gram=V*V.transpose()
    need(gram==fmpz_mat([[c*(1+int(i==j)) for j in range(w)] for i in range(w)]), 'binary Gram formula')
    exponent=(r-2)*2**(r-1)+1
    det=abs(int(V.det()))
    need(det==2**exponent,'exact index')
    C=V.inv()
    need(all(C[i,j]*2**(r-1)==2*int(V[j,i])-1 for i in range(w) for j in range(w)), 'explicit inverse')
    need(all(sum(max(C[i,j],0) for i in range(w))==1 for j in range(w)), 'universal binary-target coefficient budget one')
    D=w+5
    target=fmpz_mat([[word[(D+j)%w] for j in range(w)]])
    coeff=target*C
    need(all(coeff[0,j].denominator==1 and abs(coeff[0,j])<=1 for j in range(w)), 'relative integer representation')
    rows.append({'r':r,'w':w,'primitive_polynomial':polynomial,'word':word,'index':str(det),'log2_index':exponent,'K':1,'D':D})
    print('r',r,'w',w,'log2(index)',exponent,'relative K 1',flush=True)
need(rows==json.loads((ROOT/'large_index.json').read_text()), 'retained field witnesses reconstructed')
