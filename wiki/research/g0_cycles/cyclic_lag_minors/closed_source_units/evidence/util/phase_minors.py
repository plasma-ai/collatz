"""Selected minors of the fully charged degree-K height-field matrix.

No maximal-order basis is used. Each entry is a declared dyadic multiple
of one actual label, and the common clearing is retained in the output.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from time import monotonic

from records import data
from sources import SOURCES

OUT = OUTPUT


def core(n,mu=3):
    n=abs(n)
    if n:
        n//=n & -n
    while n and n%mu==0:
        n//=mu
    return n


def det(a):
    if len(a)==2:
        return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def matrix_data(word,mu,c):
    w,D,S,xs,B=data(word,mu,c)
    K,A=len(w),sum(w)
    require((gcd(K,A)==1), 'phase_minors: gcd(K, A) == 1')
    q=xs[0].denominator
    require((all(x.denominator==q for x in xs)), 'phase_minors: all((x.denominator == q for x in xs))')
    nums=[int(q*x) for x in xs]
    powers=[B[t]-(A*t+K-1)//K for t in range(K)]
    H=max(0,-min(powers))
    phase=[None]*K
    cc=[0]*K
    for t in range(K):
        r=(-A*t)%K
        phase[r]=t
        cc[r]=nums[t]*2**(H+powers[t])
    # Full closed-source algebra identity, in the declared power basis.
    from flint import fmpz_poly
    mod=fmpz_poly([-2]+[0]*(K-1)+[1])
    a,r=divmod(A,K)
    rr=[-mu]+[0]*r
    rr[r]+=2**a
    ff=[0]*K
    for t in range(K):
        a,r=divmod(K*B[t]-A*t,K)
        ff[r]+=2**(H+a)
    require(((fmpz_poly(rr)*fmpz_poly(cc))%mod==c*q*fmpz_poly(ff)), 'phase_minors: fmpz_poly(rr) * fmpz_poly(cc) % mod == c * q * fmpz_poly(ff)')
    if D>0 and min(xs)>0 and all(2**B[t]<mu**t for t in range(1,K)):
        require((all(F(cc[r],q*2**H)<=xs[0]+F(c*K,mu) for r in range(K))), 'phase_minors: all((F(cc[r], q * 2 ** H) <= xs[0] + F(c * K, mu) for r in range(K)))')
    def entry(r,s):
        return cc[(r-s)%K]*2**(r<s)
    return w,D,xs,B,q,H,powers,phase,cc,entry


def scan(word,mu=3,c=1):
    K,A=len(word),sum(word)
    if gcd(K,A)!=1:
        return {'coprime':False}
    w,D,xs,B,q,H,powers,phase,cc,entry=matrix_data(word,mu,c)
    out={'K':K,'A':A,'mu':mu,'c':c,'q':str(q),'minimum':str(xs[0]),
         'dyadic_clearing_H':H,'full_row_window':[0,K],
         'change_of_basis_index':1,'power_basis':'theta^K=2; 1,theta,...,theta^(K-1)',
         'phase_of_coefficient':phase,'coefficient_dyadic_exponents':powers}
    for n in (2,3):
        for mode in ('basis','phase'):
            best=None
            nonzero=zero=small=0
            for h,s in product((1,2,3),repeat=2):
                hh,ss=(h,s) if mode=='basis' else ((-A*h)%K,(-A*s)%K)
                rows=[(i*hh)%K for i in range(n)]
                if len(set(rows))!=n:
                    continue
                for j in range(K):
                    cols=[(j+i*ss)%K for i in range(n)]
                    if len(set(cols))!=n:
                        continue
                    raw=det([[entry(r,t) for t in cols] for r in rows])
                    if not raw:
                        zero+=1
                        continue
                    nonzero+=1
                    norm=F(core(raw,mu),core(q,mu)**n)
                    if q==1:
                        require((norm>=1), 'phase_minors: norm >= 1')
                    small+=norm<1
                    if best is None or norm<best[0]:
                        actual_phases=[[phase[(r-t)%K] for t in cols] for r in rows]
                        best=(norm,{'rows':rows,'columns':cols,'actual_phases':actual_phases,
                                    'raw_integer_numerator':str(raw),'degree':n,
                                    'value':str(F(raw,q**n*2**(H*n))),
                                    'norm':str(norm),'norm_approx':float(norm),
                                    'entry_clearing':H,'determinant_clearing_exponent':H*n,
                                    'maximum_dyadic_entry_coefficient':str(2*max(2**(H+e) for e in powers))})
            out[f'{mode}_degree_{n}']={'nonzero':nonzero,'zero':zero,'subunit':small,
                                      'best':None if best is None else best[1]}
    return out


def adaptive(word,mu=3,c=1,L=6):
    from itertools import combinations
    w,D,xs,B,q,H,powers,phase,cc,entry=matrix_data(word,mu,c)
    K,A=len(w),sum(w)
    pairs=list(combinations(range(1,L+1),2))
    zero=nonzero=small=0
    best=None
    qd=core(q,mu)**3
    for u,v in pairs:
        rows=[0,(-A*u)%K,(-A*v)%K]
        for s,t in pairs:
            for j in range(K):
                cols=[j,(j-A*s)%K,(j-A*t)%K]
                raw=det([[entry(r,z) for z in cols] for r in rows])
                if not raw:
                    zero+=1
                    continue
                nonzero+=1
                nn=core(raw,mu)
                small+=nn<qd
                if q==1:
                    require((nn>=qd), 'phase_minors: nn >= qd')
                if best is None or nn<best[0]:
                    best=(nn,{'rows':rows,'columns':cols,'actual_phase_lags':[[0,u,v],[0,s,t]],
                              'actual_phases':[[phase[(r-z)%K] for z in cols] for r in rows],
                              'raw_integer_numerator':str(raw),'degree':3,
                              'entry_clearing_H':H,'determinant_clearing_exponent':3*H,
                              'maximum_dyadic_entry_coefficient':str(2*max(2**(H+e) for e in powers))})
    if best:
        best[1]['norm']=str(F(best[0],qd))
        best[1]['norm_approx']=float(F(best[0],qd))
    return {'K':K,'A':A,'mu':mu,'c':c,'maximum_lag':L,'base_columns':K,
            'row_window':[0,K],'nonzero':nonzero,'zero':zero,'subunit':small,
            'best':None if best is None else best[1]}


def borders(word,selected,mu=3,c=1,L=12):
    from flint import fmpz_mat
    w,D,xs,B,q,H,powers,phase,cc,entry=matrix_data(word,mu,c)
    K,A=len(w),sum(w)
    rows0=selected['rows']
    cols0=selected['columns']
    qd=core(q,mu)**4
    best=None
    zero=nonzero=small=0
    for u in range(L+1):
        r=(-A*u)%K
        if r in rows0:
            continue
        for v in range(L+1):
            col=(cols0[0]-A*v)%K
            if col in cols0:
                continue
            rows=rows0+[r]
            cols=cols0+[col]
            raw=int(fmpz_mat([[entry(i,j) for j in cols] for i in rows]).det())
            if not raw:
                zero+=1
                continue
            nonzero+=1
            nn=core(raw,mu)
            small+=nn<qd
            if q==1:
                require((nn>=qd), 'phase_minors: nn >= qd')
            if best is None or nn<best[0]:
                best=(nn,{'rows':rows,'columns':cols,'added_phase_lags':[u,v],
                          'actual_phases':[[phase[(i-j)%K] for j in cols] for i in rows],
                          'degree':4,'raw_integer_numerator':str(raw),
                          'entry_clearing_H':H,'determinant_clearing_exponent':4*H,
                          'maximum_dyadic_entry_coefficient':str(2*max(2**(H+e) for e in powers))})
    if best:
        best[1]['norm']=str(F(best[0],qd))
        best[1]['norm_approx']=float(F(best[0],qd))
    return {'K':K,'A':A,'mu':mu,'c':c,'maximum_added_lag':L,
            'nonzero':nonzero,'zero':zero,'subunit':small,
            'best':None if best is None else best[1]}


def main():
    cases=[(name,w,mu,c) for name,w,mu,c in SOURCES if name.endswith('306') or len(w)<=7]
    rec=json.loads((OUT/'height_residues.json').read_text())['modular_cancellation']
    cases.append(('929-cancelling 306',rec['word'],3,1))
    out={}
    start=monotonic()
    for name,w,mu,c in cases:
        o=scan(w,mu,c)
        out[name]=o
        print(name,[(k,v['subunit'],None if v['best'] is None else v['best']['norm_approx'])
                    for k,v in o.items() if '_degree_' in k],
              'seconds',round(monotonic()-start,2),flush=True)
    (OUT/'phase_minors.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
