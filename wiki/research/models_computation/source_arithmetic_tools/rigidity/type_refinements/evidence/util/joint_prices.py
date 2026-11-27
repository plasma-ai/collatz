"""Bounded joint searches at one unchanged original; no global minimum claim."""
from common import OUT, require
from pathlib import Path
from itertools import product
from math import gcd
from fractions import Fraction
import importlib.util
import json
import sys
from flint import fmpz_mat

sys.set_int_max_str_digits(100000)
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('local',HERE/'local_words.py')
local=importlib.util.module_from_spec(spec)
spec.loader.exec_module(local)

def basis(w,n,k,ell):
    groups,matrix=local.grouped(w,n,k,ell)
    out=[]
    for aa in local.core.rows(local.core.kernel(matrix)):
        row=[0]*n
        for a,group in zip(aa,groups):
            for j in group:
                row[j]=a
        out.append(row)
    return local.core.rows(fmpz_mat(out).lll()) if out else []

def search(label,p,q,chart,ys,w,n,k,ell,bound):
    bb=basis(w,n,k,ell)
    require(bb, 'joint_prices: bb')
    R=n-1
    a,b,h=chart
    alpha=[sum(x*p**j*q**(R-j) for j,x in enumerate(row)) for row in bb]
    gamma=[sum(x*(q**j*ys[j]-p**j*ys[0])*q**(R-j) for j,x in enumerate(row)) for row in bb]
    images=[(a*u,b*u+h*v) for u,v in zip(alpha,gamma)]
    source=(h*ys[0]-b)//a
    require(source>0 and a*source+b==h*ys[0], 'joint_prices: source > 0 and a * source + b == h * ys[0]')
    oh=h//(h&-h)
    best=None
    count=zeros=0
    for coeff in product(range(-bound,bound+1),repeat=len(bb)):
        if not any(coeff) or next(c for c in coeff if c)<0 or gcd(*coeff)!=1:
            continue
        A=sum(c*t[0] for c,t in zip(coeff,images))
        B=sum(c*t[1] for c,t in zip(coeff,images))
        if A*source+B==0:
            zeros+=1
            continue
        row=[sum(c*bb[i][j] for i,c in enumerate(coeff)) for j in range(n)]
        W=sum(abs(x)*y for x,y in zip(row,ys))
        g=gcd(A,B)
        og=g//(g&-g)
        price=Fraction(oh*W,og*q**k)
        require(price>=1, 'joint_prices: price >= 1')
        count+=1
        if best is None or price<best[0]:
            best=(price,coeff,row)
    price,coeff,row=best
    full=local.core.full_pair(ys,w,row,p,q,chart,k)
    out=dict(label=label,p=p,q=q,source=ys[0],original=source,n=n,k=k,ell=ell,
             basis=bb,coefficient_bound=bound,candidates=count,zero_candidates=zeros,
             selected_coefficients=coeff,selected_norm=sum(map(abs,row)),
             selected_normalized_price=str(price),full_price=full)
    print(label,p,q,'dimension',len(bb),'candidates',count,'zero',zeros,
          'norm',out['selected_norm'],'price',float(price),'gcd',full['full_gcd'],flush=True)
    return out

def main():
    out=[]
    f=json.loads((local.BASE/'geometric_rows/evidence/assets/dense_direction.json').read_text())
    w=list(map(int,f['word']))
    for p,q,chart in local.core.NATIVE:
        ys=local.core.realized(p,q,w,chart)
        out.append(search('norm26_joint6',p,q,chart,ys,w,65,32,6,2))
    for p,q,s,chart in ((9,8,891711488,(1,5,2)),(3,2,1,(1,0,1))):
        ys,w=[s],[]
        for _ in range(18):
            e=-ys[-1]%q
            require(e<=1, 'joint_prices: e <= 1')
            w.append(e)
            ys.append((p*ys[-1]+(p-q)*e)//q)
        for ell in (4,5):
            out.append(search('fixed_source18',p,q,chart,ys,w,13,6,ell,3))
    (OUT / 'joint_prices.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
