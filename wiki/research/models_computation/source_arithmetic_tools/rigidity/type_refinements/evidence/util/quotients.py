"""Exact fixed-conductor quotient minima on joint word-type spaces.

Adapts the retained L11297 finite image/LP construction to type classes.
It checks all images in a certified l2 rectangle and every LP basic lift.
No coefficient box or LLL output is treated as an optimality certificate.
"""
from common import OUT, require
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm
from pathlib import Path
import importlib.util
import json
import sys
from flint import fmpz_mat, fmpq_mat
from sympy import Matrix

sys.set_int_max_str_digits(100000)
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('local',HERE/'local_words.py')
local=importlib.util.module_from_spec(spec)
spec.loader.exec_module(local)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def ff(x):
    return F(str(x))

def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)

def gauss(gram):
    bb=[[1,0],[0,1]]
    def inner(x,y):
        return sum(x[i]*y[j]*gram[i][j] for i in range(2) for j in range(2))
    for _ in range(1000):
        a=inner(bb[0],bb[0])
        m=nearest(inner(bb[0],bb[1])/a)
        bb[1]=[y-m*x for x,y in zip(bb[0],bb[1])]
        if inner(bb[1],bb[1])<a:
            bb.reverse()
        else:
            require(abs(bb[0][0]*bb[1][1]-bb[0][1]*bb[1][0])==1, 'quotients: abs(bb[0][0] * bb[1][1] - bb[0][1] * bb[1][0]) == 1')
            gg=[[inner(x,y) for y in bb] for x in bb]
            require(abs(2*gg[0][1])<=gg[0][0]<=gg[1][1], 'quotients: abs(2 * gg[0][1]) <= gg[0][0] <= gg[1][1]')
            return bb,gg
    raise RuntimeError('Gauss reduction did not terminate')

def prefix(p,q,s,L):
    ys,w=[s],[]
    for _ in range(L):
        e=-ys[-1]%q
        require(e<=1, 'quotients: e <= 1')
        w.append(e)
        ys.append((p*ys[-1]+(p-q)*e)//q)
    return ys,w

def solve(label,p,q,chart,ys,w,n,k,ell,rectangle_limit=100000):
    R=n-1
    a,b,h=chart
    ho=h//(h&-h)
    source=(h*ys[0]-b)//a
    groups,matrix=local.grouped(w,n,k,ell) if ell else ([[j] for j in range(n)],
        [[w[j+i] for i in range(k)] for j in range(n)])
    t=len(groups)
    bb=local.core.rows(local.core.kernel(matrix))
    require(bb, 'quotients: bb')
    slope=[a*sum(p**j*q**(R-j) for j in group) for group in groups]
    weights=[sum(ys[j] for j in group) for group in groups]
    normweights=[F(ho*x,q**k) for x in weights]
    images=[[dot(row,slope),dot(row,normweights)] for row in bb]
    require(all(F(x).denominator==1 for row in images for x in row), 'quotients: all((F(x).denominator == 1 for row in images for x in row))')
    images=[[int(x) for x in row] for row in images]
    require(fmpz_mat(images).rank()==2, 'quotients: fmpz_mat(images).rank() == 2')
    gram=Matrix(bb)*Matrix.diag(*(x*x for x in normweights))*Matrix(bb).T
    qq=(Matrix(images).T*gram.inv()*Matrix(images)).inv()
    qgram=[[ff(qq[i,j]) for j in range(2)] for i in range(2)]
    ib,rg=gauss(qgram)
    constraints=[[row[i] for row in matrix] for i in range(k)]+[slope,weights]
    require(fmpz_mat(constraints).rank()==k+2, 'quotients: fmpz_mat(constraints).rank() == k + 2')
    lifts=[]
    for support in combinations(range(t),k+2):
        square=[[row[j] for j in support] for row in constraints]
        if not fmpz_mat(square).det():
            continue
        inv=fmpq_mat(square).inv()
        pair=[[F(0),F(0)] for _ in range(t)]
        for j,pos in enumerate(support):
            pair[pos]=[ff(inv[j,k]),ff(inv[j,k+1])*F(q**k,ho)]
        lifts.append(pair)
    require(lifts, 'quotients: lifts')
    def lp(u,v):
        result=[]
        for pair in lifts:
            coeff=[x*u+y*v for x,y in pair]
            cost=sum(abs(x)*y for x,y in zip(coeff,normweights))
            result.append((cost,coeff))
        return min(result)
    def image(x,z):
        return [x*ib[0][j]+z*ib[1][j] for j in range(2)]
    seeds=[]
    for x,z in product(range(-2,3),repeat=2):
        u,v=image(x,z)
        if u%2 and v%2:
            seeds.append((lp(u,v)[0],x,z))
    best=min(seeds)
    T=best[0]
    aa,cc=rg[0][0],rg[1][1]
    cross=rg[0][1]
    det=aa*cc-cross*cross
    bx=T*T*cc/det;bz=T*T*aa/det
    xmax=isqrt(bx.numerator//bx.denominator)
    zmax=isqrt(bz.numerator//bz.denominator)
    total=(2*xmax+1)*(2*zmax+1)
    print(label,p,q,'ell',ell,'types',t,'LP bases',len(lifts),'rectangle',total,flush=True)
    require(total<=rectangle_limit, 'quotients: total <= rectangle_limit')
    candidates=0
    tied=[]
    for x,z in product(range(-xmax,xmax+1),range(-zmax,zmax+1)):
        if aa*x*x+2*cross*x*z+cc*z*z>best[0]**2:
            continue
        u,v=image(x,z)
        if not (u%2 and v%2):
            continue
        price,_=lp(u,v)
        candidates+=1
        if price<best[0]:
            tied=[]
        if price<=best[0]:
            tied.append([u,v])
        best=min(best,(price,x,z))
    price,x,z=best
    u,v=image(x,z)
    price,coeff=lp(u,v)
    require(gcd(u,v)==1 and price>=abs(v)>=1, 'quotients: gcd(u, v) == 1 and price >= abs(v) >= 1')
    row=[F(0)]*n
    for value,group in zip(coeff,groups):
        for j in group:
            row[j]=value
    clear=lcm(*(x.denominator for x in row))
    integer=[int(clear*x) for x in row]
    full=local.core.full_pair(ys,w,integer,p,q,chart,k)
    K=(R+k)*(q.bit_length()-1)+(h&-h).bit_length()-1
    require(full['full_gcd']==clear, "quotients: full['full_gcd'] == clear")
    require(full['primitive_pair']==[u,2**K*v-source*u], "quotients: full['primitive_pair'] == [u, 2 ** K * v - source * u]")
    require(full['primitive_value']==2**K*v, "quotients: full['primitive_value'] == 2 ** K * v")
    require(full['actual_v2']==K, "quotients: full['actual_v2'] == K")
    require(F(h*q**R*full['price'],clear*2**K)==price, "quotients: F(h * q ** R * full['price'], clear * 2 ** K) == price")
    require(gcd(*integer)==1, 'quotients: gcd(*integer) == 1')
    result=dict(label=label,p=p,q=q,chart=chart,source=ys[0],original=source,
        n=n,k=k,ell=ell,K=K,groups=groups,dimension=len(bb),LP_bases=len(lifts),
        gram=[[str(x) for x in r] for r in qgram],image_basis=ib,
        reduced_gram=[[str(x) for x in r] for r in rg],
        rectangle=[xmax,zmax,total],images_checked=candidates,
        u=u,v=v,price=str(price),rational_row=[str(x) for x in row],
        full_price=full,entire_clearing=clear,tied_minimizing_images=tied)
    print('OPT',label,p,q,ell,'price',float(price),'v',v,'clearing',clear,flush=True)
    return result

def main():
    out=[]
    for p,q,s,chart in [(9,8,891711488,(1,5,2)),(3,2,1,(1,0,1))]:
        ys,w=prefix(p,q,s,18)
        for ell in (4,5,0):
            out.append(solve('fixed18',p,q,chart,ys,w,13,6,ell))
    (OUT / 'quotients.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
