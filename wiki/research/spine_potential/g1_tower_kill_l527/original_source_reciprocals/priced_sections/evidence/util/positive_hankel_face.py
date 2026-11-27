"""Exact first defect-face valuation and full odd-content comparison."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
import json,os
import positive_hankel as h

def parity_det(name,N,a):
    m=N-2
    rows=[sum((1-h.eps(name,a+i+j+1))<<j for j in range(m)) for i in range(m)]
    for j in range(m):
        pivot=next((k for k in range(j,m) if (rows[k]>>j)&1),None)
        if pivot is None:return 0
        rows[j],rows[pivot]=rows[pivot],rows[j]
        for k in range(j+1,m):
            if (rows[k]>>j)&1:rows[k]^=rows[j]
    return 1

def ternary_det(name,N,a):
    rows=[[1-h.eps(name,a+i+j) for j in range(N)] for i in range(N)]
    determinant=1
    for j in range(N):
        pivot=next((k for k in range(j,N) if rows[k][j]%3),None)
        if pivot is None:return 0
        if pivot!=j:
            rows[j],rows[pivot]=rows[pivot],rows[j];determinant=-determinant
        scalar=rows[j][j]%3;determinant=determinant*scalar%3
        inv=pow(scalar,-1,3)
        for k in range(j+1,N):
            c=rows[k][j]*inv%3
            rows[k]=[(x-c*y)%3 for x,y in zip(rows[k],rows[j])]
    return determinant%3

def floor(name,N,a):
    _,E,_=h.sequence(name,a+2*N)
    emax=sum(h.choose2(a+2*i) for i in range(N))
    ediag=sum(E[a+2*i] for i in range(N))
    raw=48*N*N+48*a*N-40*N-15*a-8
    return 10*emax+ediag+11*N+raw

def main():
    rows=[]
    reduced_margin=F(25,6)*F(99,100)**2
    h.require(reduced_margin>4 and
              reduced_margin**3-5*reduced_margin**2+4*reduced_margin-1>0,
              'diagonal spectral subtraction stays above the published threshold')
    for filename in ('positive_hankel.json','positive_hankel_growth.json','positive_hankel_dyadic.json'):
        for row in json.loads((OUTPUT/filename).read_text())['rows']:
            name,N,a=row['name'],row['N'],row['start']
            minimum=floor(name,N,a);parity=parity_det(name,N,a)
            h.require(row['precision']>=minimum,'rank-two leading branches give the universal source floor')
            h.require((row['precision']==minimum)==bool(parity),'first binary defect face decides equality exactly')
            h.require(int(row['polynomial'][-1])%2==1,'leading coefficient attains the full binary content')
            rows.append(dict(name=name,N=N,start=a,floor=minimum,actual=row['precision'],
                             binary_face=parity,ternary_face=ternary_det(name,N,a)))
    content=[]
    for n in (8,12):
        for name in ('constant','thue'):
            row=h.run(name,n,algorithm='bareiss')
            ternary_floor=11*n*(n-1)-sum(h.eps(name,k) for k in range(n,2*n))
            h.require(row['odd_content_v3']>=ternary_floor,'full ternary content floor')
            h.require((row['odd_content_v3']==ternary_floor)==bool(ternary_det(name,n,1)),
                      'ternary defect face decides exact content floor')
            if row['odd_content_v3']==ternary_floor:
                _,E,heads=h.sequence(name,2*n+1)
                exponent=8*sum(h.choose2(1+2*i) for i in range(n))
                exponent+=sum(E[1+2*i] for i in range(n))+22*n*n
                norm=sum(map(int,row['polynomial']))
                d=int(row['other_odd_content'])
                h.require(31**n*3**exponent < 50**n*norm*d and
                          norm*d < 100**n*3**exponent,
                          'derived spectral and Hadamard norm sandwich, full content retained')
            content.append(row)
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows,content=content),indent=2)+'\n')
    print('PASS',h.CHECKS,'first-face and complete-content checks',flush=True)

if __name__=='__main__':main()
