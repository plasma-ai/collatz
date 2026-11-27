"""A weighted nonunit first test of the literal bivariate staircase."""
from fractions import Fraction
import json
from flint import fmpz_mat
from .selector_core import need, pair



def run(L):
    n,m=32,25
    D=n-1
    beta=Fraction(1,2)
    depth=lambda i:4+i+(i.bit_count()%2)
    K=n+m
    tokens=[]
    S=E=i=0
    while S<=K:
        r=depth(i+1)//2
        tokens.extend((S,E+t) for t in range(r))
        E+=r
        S+=depth(i+1)
        i+=1
    c=[0]*(K+1)
    for k,e in tokens:
        c[k]+=1<<e
    # Every retained even letter enters once; B has one monomial per column.
    before=0
    for k in range(K+1):
        exponents=[e for kk,e in tokens if kk==k]
        r=len(exponents)
        need(exponents==list(range(before,before+r)), 'complete ordered even ancestry')
        # Coefficients of (u-1)*sum_{e=before}^{before+r-1}u^e.
        diff={}
        for e in exponents:
            diff[e+1]=diff.get(e+1,0)+1
            diff[e]=diff.get(e,0)-1
        diff={e:v for e,v in diff.items() if v}
        want={} if not r else {before:-1,before+r:1}
        need(diff==want, 'full symbolic staircase difference')
        before+=r

    N=(D+1)*(L+1)
    rows={}
    widths=[]
    for k in range(n+1,n+m+1):
        base_exponents=[]
        for s,e in tokens:
            j=k-s
            if 0<=j<=D:
                base=e+j//2
                base_exponents.append(base)
                for a in range(L+1):
                    row=rows.setdefault((k,base+a),[0]*N)
                    row[j*(L+1)+a]+=1
        if base_exponents:
            widths.append(max(base_exponents)-min(base_exponents))
    mat=fmpz_mat(list(rows.values()))
    at=mat.transpose()
    hh,uu=at.hnf(transform=True)
    need(uu*at==hh,'weighted symbolic HNF')
    inds=[i for i in range(N) if all(hh[i,j]==0 for j in range(hh.ncols()))]
    w=[1<<a for j in range(D+1) for a in range(L+1)]
    kr=[[int(uu[i,j])*w[j] for j in range(N)] for i in inds]
    rr=fmpz_mat(kr).lll(delta=0.99)
    vals=[]
    for i in range(rr.nrows()):
        weighted=[int(rr[i,j]) for j in range(N)]
        need(all(x%ww==0 for x,ww in zip(weighted,w)), 'all u weights paid')
        formal=[x//ww for x,ww in zip(weighted,w)]
        need(all(sum(a*b for a,b in zip(row,formal))==0 for row in rows.values()),
             'all weighted formal equations')
        r=[sum(weighted[j*(L+1)+a] for a in range(L+1)) for j in range(D+1)]+[0]
        q=[(1<<(j//2))*r[j] for j in range(n+1)]
        need(all(sum(q[j]*c[k-j] for j in range(n+1))==0 for k in range(n+1,n+m+1)),
             'weighted specialization')
        A,B=pair(c,q)
        if A or B:
            vals.append({'norm1':sum(abs(x) for x in r),'A':A,'B':B,'Q':q})
    rank=0
    if vals:
        a,b=vals[0]['A'],vals[0]['B']
        rank=2 if any(a*v['B']!=b*v['A'] for v in vals) else 1
    head=[v for v in vals if v['A']%3]
    out={'n':n,'m':m,'L':L,'beta':str(beta),'rows':len(rows),'columns':N,
         'max_centered_width':max(widths),'kernel_rank':len(inds),'evaluated_rank':rank,
         'head_unit_count':len(head),
         'least_weighted_l1_bits':min((v['norm1'].bit_length() for v in vals),default=None),
         'least_head_l1_bits':min((v['norm1'].bit_length() for v in head),default=None),
         'best':min(head or vals,key=lambda v:v['norm1']) if vals else None}
    return out
