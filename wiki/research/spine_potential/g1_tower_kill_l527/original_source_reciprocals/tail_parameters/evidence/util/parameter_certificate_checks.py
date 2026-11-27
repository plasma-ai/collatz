"""Replay complete content certificates, source contacts, and dyadic first test."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
from math import gcd,comb
import json,os
import positive_hankel as h
from parameter_source_roots import source_coefficients,evalmod

HERE=OUTPUT


def read(name):return json.loads((HERE/(name+'.json')).read_text())


def coverage(cells):
    for chart in (0,1):
        rows=[x for x in cells if x['chart']==chart]
        h.require(sum((F(1,int(x['modulus'])) for x in rows),F(0))==1,'complete chart measure is one')
        for i,u in enumerate(rows):
            for v in rows[:i]:
                h.require((int(u['residue'])-int(v['residue']))%min(int(u['modulus']),int(v['modulus']))!=0,
                          'p-adic certificate cells are pairwise disjoint')


def content_certificate(record,tree):
    n=record['N'];p=tree['prime'];cs=[[int(x) for x in row] for row in record['coefficient_matrix']]
    coverage(tree['leaves'])
    for leaf in tree['leaves']:
        c=leaf['content'];pp=p**c;mod=pp*p;a=int(leaf['residue']);b=int(leaf['modulus'])
        has_unit=False
        for row in cs:
            if leaf['chart']==1:row=[row[n-j]*p**j for j in range(n+1)]
            row=[x%mod for x in row]
            transformed=[sum(row[j]*comb(j,k)*pow(a,j-k,mod)*pow(b,k,mod) for j in range(k,n+1))%mod for k in range(n+1)]
            h.require(all(x%pp==0 for x in transformed),'every coefficient has the claimed local content floor')
            h.require(all(x==0 for x in transformed[1:]),'nonconstant residual coefficients vanish modulo the next prime power')
            has_unit=has_unit or transformed[0]!=0
        h.require(has_unit,'a coefficient is a unit after exact content removal throughout the cell')
        if p==5:
            s,t=(1,a) if leaf['chart']==0 else (p*a,1)
            h.require(c==(n if (s+t)%5==0 else 0),'quinary content is exactly the S+T residue condition')
    maxima={2:5*n*n+10*n+39,3:3*n*n+26,5:n}
    h.require(tree['max_content']==maxima[p],'finite-order exact content maximum')


def source_certificate(record,rd):
    pr=rd['source_precision'];cs,_=source_coefficients(record,pr+97);n=record['N'];cells=list(rd['leaves'])
    for root in rd['roots']:
        a=int(root['offset']);b=int(root['step']);r=root['local_residue'];base=root['base'];mod=1<<(base+4)
        row=cs if root['chart']==0 else [cs[n-j]*2**j for j in range(n+1)]
        ts=[sum(row[j]*comb(j,k)*pow(a,j-k,mod)*pow(b,k,mod) for j in range(k,n+1))%mod for k in range(n+1)]
        h.require(all(x%(1<<base)==0 for x in ts),'whole-source root normalization is valid')
        ps=[x>>base for x in ts]
        h.require(evalmod(ps,r,2)==0,'whole-source root residue')
        h.require(evalmod([j*ps[j] for j in range(1,n+1)],r,2)==1,'simple Hensel derivative is an exact unit')
        cells.append(dict(chart=root['chart'],residue=str(a+b*r),modulus=str(2*b)))
    coverage(cells)
    for leaf in rd['leaves']:
        a=int(leaf['residue']);b=int(leaf['modulus']);v=leaf['V'];mod=1<<(v+1)
        row=cs if leaf['chart']==0 else [cs[n-j]*2**j for j in range(n+1)]
        ts=[sum(row[j]*comb(j,k)*pow(a,j-k,mod)*pow(b,k,mod) for j in range(k,n+1))%mod for k in range(n+1)]
        h.require(ts[0]==1<<v and not any(ts[1:]),'constant exact source valuation on every complementary cell')


def replay(record,rows):
    cs=[[int(x) for x in row] for row in record['coefficient_matrix']];n=record['N']
    for row in rows:
        s=int(row['S']);t=int(row['T']);P=list(map(int,row['polynomial']))
        raw=[sum(c[j]*s**(n-j)*t**j for j in range(n+1)) for c in cs];g=gcd(*raw)
        h.require(P==[x//g for x in raw],'retained polynomial has full coefficient content removed')
        h.require(all(x>0 for x in P) and gcd(*P)==1,'complete primitive positive coefficients')
        pr=row['source_precision']+97;xi,_=h.source(record['name'],pr);value=evalmod(P,xi,1<<pr)
        h.require(value and h.v2(value)==row['V'],'extended source precision gives the same exact valuation')
        h.require(sum(P).bit_length()==row['norm_bits'],'retained original norm price')


def decimation():
    # Symbolic monomial coefficients; no rounded q-series identity is tested.
    for k in range(256):
        m=k//2;e=sum(h.eps('thue',j) for j in range(k+1))
        if k%2==0:
            h.require(e==m+h.eps('thue',m),'exact even prefix count')
            h.require(h.choose2(k)==4*h.choose2(m)+m,'even quadratic exponent')
            h.require(h.r**e==h.r**m*((1+h.r)/2+(1-h.r)/2*(-1)**h.eps('thue',m)),
                      'even two-variable functional coefficient')
        else:
            h.require(e==m+1,'exact odd prefix count')
            h.require(h.choose2(k)==4*h.choose2(m)+3*m,'odd quadratic exponent')
        h.require((-1)**h.eps('thue',k)==(-1 if k%2 else 1)*(-1)**h.eps('thue',m),
                  'signed dyadic functional coefficient')
    points={(1,0,1)};counts=[]
    for depth in range(1,11):
        points={(4*A,c*A+2*B,2*C) for A,B,C in points for c in (1,3)}
        expected={(4**depth,2**(depth-1)*(2**depth-1+2*j),2**depth) for j in range(2**depth)}
        h.require(points==expected,'exact exponentially growing monomial evaluation orbit')
        counts.append(dict(depth=depth,distinct_points=len(points)))
    return counts


def main():

    base=read('parameter_ideal')['records'];trees=read('parameter_content_tree')['records']
    roots=read('parameter_source_roots')['records'];joint=read('parameter_joint_lifts')['rows'];summary=[]
    for record,rd in zip(base,roots):
        n=record['N'];cs=[[int(x) for x in row] for row in record['coefficient_matrix']]
        p0=[row[0] for row in cs];pn=[row[n] for row in cs];g0=gcd(*p0);gn=gcd(*pn)
        h.require(g0==3**(3*n*n) and gn==2**(5*n*n),'exact endpoint price multipliers')
        h.require([x//g0 for x in p0]==[x//gn for x in pn],'both endpoint primitive polynomials agree')
        for tree in trees:
            if tree['N']==n:content_certificate(record,tree)
        source_certificate(record,rd)
        tests=record['tests']+rd['tests']+[x for x in joint if x['N']==n];replay(record,tests)
        best_source=max(rd['tests'],key=lambda x:x['gain']);best_joint=max((x for x in joint if x['N']==n),key=lambda x:x['gain'])
        summary.append(dict(N=n,source_roots=len(rd['roots']),native_gain=record['tests'][0]['gain'],
                            best_source={k:best_source[k] for k in ('V','norm_bits','gain','local_contact_bits','root_index')},
                            best_joint={k:best_joint[k] for k in ('V','norm_bits','gain','local_contact_bits','root_index','choice')},
                            replayed=len(tests)))
        print(json.dumps(summary[-1]),flush=True)
    counts=decimation()
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,summary=summary,decimation_counts=counts),indent=2)+'\n')
    print('PASS',h.CHECKS,'complete certificates, extended source replay and decimation checks',flush=True)

if __name__=='__main__':main()
