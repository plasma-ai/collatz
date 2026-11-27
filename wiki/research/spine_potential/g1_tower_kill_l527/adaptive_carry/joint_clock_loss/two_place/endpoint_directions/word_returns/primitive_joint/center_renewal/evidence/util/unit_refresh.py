"""Unbounded Bezout repair: exhaust its sharp denominator upper margin.

When two primitive residuals are coprime, every integer combination with
residual +/-1 lies on one of two exact diagonal arithmetic progressions.
CRT cells certify the maximum possible J-bound, with no coefficient bound.
Small complete center covers also give every sub-threshold paid witness.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import contextlib
import io
import json
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(BASE/'packet_trees/evidence/util'))
sys.path.insert(0,str(BASE/'complete_centers/evidence/util'))
from common import records, hist, v, lg, out
from common import require
from center_grid import canonical
from complete_grid import cover
HERE = Path(__file__).resolve().parents[1] / 'output'


def egcd(a,b):
    x0,x1,y0,y1=1,0,0,1
    while b:
        q=a//b
        a,b=b,a-q*b
        x0,x1=x1,x0-q*x1
        y0,y1=y1,y0-q*y1
    if a<0:
        a,x0,y0=-a,-x0,-y0
    return a,x0,y0


def crt(r,m,s,n):
    g=gcd(m,n)
    if (s-r)%g:
        return None
    nn=n//g
    k=0 if nn==1 else ((s-r)//g*pow(m//g,-1,nn))%nn
    period=m*nn
    return (r+m*k)%period,period


def cores(z,N,S):
    q=F((1<<N)*z['b0'],3**S*z['r0'])
    require(q.numerator - q.denominator == z['Q'], "unit_refresh: q.numerator - q.denominator == z['Q']")
    return q.numerator,q.denominator


def family(v1,v2):
    x1,y1=v1
    x2,y2=v2
    g,a,b=egcd(x1-y1,x2-y2)
    require(g == 1, 'unit_refresh: g == 1')
    X,Y=a*x1+b*x2,a*y1+b*y2
    require(X - Y == 1, 'unit_refresh: X - Y == 1')
    T=abs(x1*y2-x2*y1)
    require(T, 'unit_refresh: T')
    return dict(v1=v1,v2=v2,T=T,r=Y%T,a=a,b=b,Y=Y)


def exponent_cells(r,T,p,cap):
    power=v(T,p)
    modulus=p**power
    if r%modulus:
        return [min(v(r,p),cap)]
    return range(min(power,cap),cap+1)


def factor(x,y,N,S):
    require(min(x, y) > 0 and abs(x - y) == 1, 'unit_refresh: min(x, y) > 0 and abs(x - y) == 1')
    return F(2**min(v(x,2),N)*3**min(v(y,3),S),y)


def maximum(f,N,S):
    T,r=f['T'],f['r']
    best=None
    cells=feasible=0
    for eps in [-1,1]:
        residue=eps*r%T
        us=list(exponent_cells(residue+eps,T,2,N))
        vs=list(exponent_cells(residue,T,3,S))
        for u in us:
            a=crt(residue,T,-eps,2**u)
            if a is None:
                continue
            for z in vs:
                cells+=1
                b=crt(*a,0,3**z)
                if b is None:
                    continue
                rr,period=b
                lower=1 if eps==1 else 2
                y=rr+max(0,(lower-rr+period-1)//period)*period
                x=y+eps
                require(x > 0 and y > 0 and ((y - eps * r) % T == 0), 'unit_refresh: x > 0 and y > 0 and ((y - eps * r) % T == 0)')
                require(x % 2 ** u == 0 and y % 3 ** z == 0, 'unit_refresh: x % 2 ** u == 0 and y % 3 ** z == 0')
                value=factor(x,y,N,S)
                feasible+=1
                if best is None or value>F(best['factor']):
                    best=dict(eps=eps,x=x,y=y,u=u,z=z,factor=str(value),
                              log2_factor=lg(value.numerator)-lg(value.denominator))
    require(best is not None, 'unit_refresh: best is not None')
    # Every tested lift belongs to one of the enumerated valuation cells.
    for eps in [-1,1]:
        r0=eps*r%T
        for lift in range(-2,300):
            y=r0+T*lift
            if y>0 and y+eps>0:
                require(factor(y + eps, y, N, S) <= F(best['factor']), "unit_refresh: factor(y + eps, y, N, S) <= F(best['factor'])")
    return dict(cells=cells,feasible=feasible,best=best)


controls=[]
for name,original,es in records():
    ms,ns,ss=hist(es)
    M=ms[0]
    for p in sorted({1,max(1,len(es)//2),max(1,len(es)-1)}):
        j=min(p+1,len(es))
        zz=[canonical(M,ms[p],ns[p],ss[p],F(0),F(q)) for q in [0,1]]
        vv=[cores(z,ns[p],ss[p]) for z in zz]
        f=family(*vv)
        B=3**ss[p]*M
        g0=gcd((1<<ns[p])*ms[p],B)
        g1=gcd((1<<ns[p])*(ms[p]+1),B)
        expected=(1<<ns[p])*B//(g0*g1)
        require(f['T'] == expected, "unit_refresh: f['T'] == expected")
        require(f['r'] % (1 << ns[p]) == (1 << ns[p]) - 1, "unit_refresh: f['r'] % (1 << ns[p]) == (1 << ns[p]) - 1")
        require(f['r'] % 3 ** v(f['T'], 3) == 0, "unit_refresh: f['r'] % 3 ** v(f['T'], 3) == 0")
        cert=maximum(f,ns[j],ss[j])
        row=dict(name=name,p=p,j=j,M=M,N=ns[j],S=ss[j],family=f,certificate=cert,
                 source_price_upper_margin=ns[j]-lg(M+1))
        controls.append(row)
        print(name,p,j,'cells',cert['cells'],'maxJ',round(cert['best']['log2_factor'],6),
              'root',round(row['source_price_upper_margin'],6),flush=True)


complete=[]
prior=json.loads((HERE/'ray_refresh.json').read_text())
wordmap={name:es for name,original,es in records()}
for r in prior['complete']:
    name,p=r['name'],r['p']
    ms,ns,ss=hist(wordmap[name])
    j=p+1
    f=family(*r['seeds'])
    cert=maximum(f,ns[j],ss[j])
    with contextlib.redirect_stdout(io.StringIO()):
        cov=cover(name,ms[0],ms[j],ns[j],ss[j])
    all_matches=[]
    for z in cov['witnesses']:
        x,y=cores(z,ns[j],ss[j])
        if abs(x-y)!=1:
            continue
        eps=x-y
        if (y-eps*f['r'])%f['T']==0:
            require(factor(x, y, ns[j], ss[j]) <= F(cert['best']['factor']), "unit_refresh: factor(x, y, ns[j], ss[j]) <= F(cert['best']['factor'])")
            all_matches.append(z)
    best=min(all_matches,key=lambda z:z['W'],default=None)
    row=dict(name=name,p=p,j=j,N=ns[j],S=ss[j],family=f,certificate=cert,
             paid_cheap_pairs=len(all_matches),paid_best=best,
             global_best=cov['best'],attains_global=best is not None and best['W']==cov['best']['W'],
             bounded_euclidean_best=None if r['best'] is None else r['best']['center']['W'])
    complete.append(row)
    print('ALL',name,p,'pairs',len(all_matches),'global',row['attains_global'],flush=True)

# Independent exhaustive small progressions also include incompatible CRT cells.
smallchecks=0
for T in range(1,16):
    for r in range(T):
        fake=dict(T=T,r=r)
        for N,S in [(1,1),(3,2),(5,4)]:
            ans=maximum(fake,N,S)
            # Truncation after a full combined modulus contains a smallest
            # positive representative for every feasible valuation cell.
            period=(T*(1<<N)*3**S)//gcd(T,(1<<N)*3**S)
            actual=max(factor(y+eps,y,N,S) for eps in [-1,1]
                       for y in range(1,period+2)
                       if y+eps>0 and (y-eps*r)%T==0)
            require(actual == F(ans['best']['factor']), "unit_refresh: actual == F(ans['best']['factor'])")
            smallchecks+=1

(HERE/'unit_refresh.json').write_text(json.dumps(dict(controls=controls,complete=complete,small_exhaustive_checks=smallchecks),indent=2)+'\n')
print('small full-progression checks',smallchecks,flush=True)
