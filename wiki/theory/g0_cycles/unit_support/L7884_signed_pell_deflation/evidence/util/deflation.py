"""Pell deflation and conditional all-product/deflation closure first tests.

The control indices and displayed identities are checked directly.  The
full-support closure counts explicitly depend on L7856's finite-index
enumeration, and the M17 all-arity conclusion on L7878's conditional list.
"""

from fractions import Fraction
from functools import lru_cache
from math import comb, gcd, isqrt
from pathlib import Path
import importlib.util
import sys

from .exchange import factors, require, square_split


def ratio(m,n,c):
    return Fraction(m*n+c,m*n)


def row(m,r):
    c=r.numerator-r.denominator
    require(c in (-1,1) and r.denominator%m==0, (m,r))
    n=r.denominator//m
    v=r.numerator
    a=0
    while v%2==0:
        a+=1
        v//=2
    require(a>0 and n%2==1 and v%2==1 and gcd(m,n)==1, (m,r))
    require(m*n+c==2**a*v, (m,n,c,a,v))
    return dict(n=n,c=c,a=a,v=v)


@lru_cache(maxsize=None)
def direct_pell(t):
    D=1
    for number in [t,t+1]:
        for p,e in factors(number).items():
            if e%2:
                D*=p
    target=2*t+1
    for u in range(2,target+1):
        q,r=divmod(u*u-1,D)
        if not r and isqrt(q)**2==q:
            v=isqrt(q)
            break
    else:
        raise AssertionError(t)
    x,y,j=1,0,0
    while x<target:
        x,y=x*u+D*y*v,x*v+y*u
        j+=1
    require(x==target,(t,D,u,v,j))
    return D,u,v,j


def deflate(m,r,pell_record=None):
    data=row(m,r)
    t=min(r.numerator,r.denominator)
    D,u,v,j=pell_record if pell_record is not None else direct_pell(t)
    if j==1:
        return None,dict(**data,index=j)
    if j%2==0:
        require(data['c']==1,(m,r,j))
        child=square_split(m,data['n'])
        require(child is not None,(m,r,j))
        answer=ratio(m,child['u'],child['sign'])
    else:
        n0,rem=divmod(u-data['c'],2*m)
        require(rem==0 and n0>0,(m,r,u,j))
        answer=ratio(m,n0,data['c'])
        child=row(m,answer)
        require(child['a']==data['a'] and child['n']<data['n'],(data,child,j))
        left=data['n']//child['n']
        right=data['v']//child['v']
        require(data['n']==child['n']*left and data['v']==child['v']*right,
                (data,child))
        require(isqrt(left)**2==left and isqrt(right)**2==right,(data,child))
    sf=set(factors(r.numerator))|set(factors(r.denominator))
    cf=set(factors(answer.numerator))|set(factors(answer.denominator))
    require(cf<=sf,(m,r,answer))
    return answer,dict(**data,index=j,child=row(m,answer))


def vectors(ratios,S):
    columns=[]
    for r in ratios:
        f,g=factors(r.numerator),factors(r.denominator)
        require(set(f)|set(g)<=set(S),r)
        columns.append([Fraction(f.get(p,0)-g.get(p,0)) for p in S])
    return columns


def coordinates(basis,target,S):
    columns=vectors(basis+[target],S)
    r=len(basis)
    M=[[column[i] for column in columns] for i in range(len(S))]
    pivots=[]
    pivotrow=0
    for col in range(r):
        pivot=next((i for i in range(pivotrow,len(M)) if M[i][col]),None)
        require(pivot is not None,('dependent basis',basis))
        M[pivotrow],M[pivot]=M[pivot],M[pivotrow]
        lead=M[pivotrow][col]
        M[pivotrow]=[z/lead for z in M[pivotrow]]
        for i in range(len(M)):
            if i!=pivotrow and M[i][col]:
                lead=M[i][col]
                M[i]=[a-lead*b for a,b in zip(M[i],M[pivotrow])]
        pivots.append(pivotrow)
        pivotrow+=1
    if any(all(z==0 for z in line[:r]) and line[-1] for line in M):
        return None
    h=[M[i][-1] for i in pivots]
    require(sum(h)==1,('multiplier character',basis,target,h))
    value=Fraction(1)
    if all(x.denominator==1 for x in h):
        for b,e in zip(basis,h):
            value*=b**int(e)
        require(value==target,(basis,target,h))
    return h


def nullspace(columns):
    n=len(columns)
    M=[[Fraction(col[i]) for col in columns] for i in range(len(columns[0]))]
    pivots=[]
    leadrow=0
    for col in range(n):
        pivot=next((i for i in range(leadrow,len(M)) if M[i][col]),None)
        if pivot is None:
            continue
        M[leadrow],M[pivot]=M[pivot],M[leadrow]
        a=M[leadrow][col]
        M[leadrow]=[z/a for z in M[leadrow]]
        for i in range(len(M)):
            if i!=leadrow and M[i][col]:
                a=M[i][col]
                M[i]=[x-a*y for x,y in zip(M[i],M[leadrow])]
        pivots.append(col)
        leadrow+=1
    answer=[]
    for free in range(n):
        if free in pivots:
            continue
        h=[Fraction(0)]*n
        h[free]=1
        for i,col in enumerate(pivots):
            h[col]=-M[i][free]
        require(all(sum(h[j]*columns[j][i] for j in range(n))==0
                    for i in range(len(columns[0]))),h)
        answer.append(h)
    return answer


def mean_test(name,m,original,augmented):
    rs=original+augmented
    S=sorted(set().union(*(set(factors(r.numerator))|set(factors(r.denominator))
                           for r in rs))-{2,m})
    B=vectors(rs,S+[2,m])
    B=[column[:len(S)] for column in B]
    K=nullspace(B)
    aa=[row(m,r)['a'] for r in rs]
    k,A=len(original),sum(aa[:len(original)])
    records=[dict(h=h,length=sum(h),exponent=sum(x*a for x,a in zip(h,aa)),
                  defect=k*sum(x*a for x,a in zip(h,aa))-A*sum(h)) for h in K]
    return dict(name=name,S=S,rank=len(rs)-len(K),kernel=records,
                all_same_mean=all(rec['defect']==0 for rec in records))


def lost_prime_tests():
    """Direct polynomial checks, independent of the conditional enumerator.

    We strip the base endpoint primes instead of factoring enormous odd-index
    lifts.  A residual >1 certifies a prime absent from the smaller endpoint.
    """
    records=[]
    for n0 in range(1,102,2):
        if n0%3==0:
            continue
        base=ratio(3,n0,1)
        D,u,v,index=direct_pell(3*n0)
        if index!=1:
            continue
        data=row(3,base)
        for j in (5,7,11,13):
            r=(j-1)//2
            t=3*n0
            F=sum(comb(j,2*h+1)*(t+1)**(r-h)*t**h for h in range(r+1))
            G=sum(comb(j,2*h)*(t+1)**(r-h)*t**h for h in range(r+1))
            n=n0*F*F
            successor=data['v']*G*G
            require(3*n+1==2**data['a']*successor,(n0,j,F,G))
            require(F%6 in (1,5) and G%6 in (1,5),(n0,j,F,G))
            residuals=[]
            for root,multiplier in ((n0,F),(data['v'],G)):
                residual=multiplier
                for p in factors(root):
                    require(p>=5,(n0,root,p))
                    e=0
                    while residual%p==0:
                        residual//=p
                        e+=1
                    z=j
                    predicted=0
                    while z%p==0:
                        z//=p
                        predicted+=1
                    require(e==predicted,(n0,j,p,e,predicted))
                require(residual>1 and multiplier>j,(n0,j,root,multiplier))
                residuals.append(residual)
            records.append(dict(base=n0,index=j,F=F,G=G,
                                missing_prime_residuals=residuals))
    return records


def load_pell():
    root=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
    source=root/Path('wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util')
    name='_deflation_pell_premise'
    spec=importlib.util.spec_from_file_location(name,source/'__init__.py',
                                               submodule_search_locations=[str(source)])
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    spec.loader.exec_module(module)
    spec=importlib.util.spec_from_file_location(name+'.pell_count',source/'pell_count.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def close_conditional(name,m,inputs,pell):
    basis=[ratio(m,n,1) for n in inputs]
    S=sorted(set().union(*(set(factors(r.numerator))|set(factors(r.denominator))
                           for r in basis)))
    allpairs=pell.enumerate_support(S)
    certificates={}
    for cert in allpairs['certificates']:
        if cert.get('excluded'):
            continue
        for j,t in cert['hits']:
            certificates[t]=(cert['D'],cert['u'],cert['v'],j)
    candidates=[]
    for t in allpairs['values']:
        for c in (-1,1):
            den=t if c==1 else t+1
            if den%m==0 and den%2 and den%(m*m):
                r=Fraction(den+c,den)
                row(m,r)
                candidates.append(r)
    snapshots=[]
    while True:
        accepted=[]
        for r in candidates:
            h=coordinates(basis,r,S)
            if h is not None and all(x.denominator==1 for x in h):
                accepted.append(r)
        snapshots.append(dict(rank=len(basis),accepted=[row(m,r) for r in accepted]))
        added=[]
        for r in accepted:
            child,record=deflate(m,r,certificates[min(r.numerator,r.denominator)])
            if child is None:
                continue
            h=coordinates(basis,child,S)
            if h is None:
                basis.append(child)
                added.append(dict(parent=row(m,r),child=row(m,child),index=record['index']))
            else:
                require(all(x.denominator==1 for x in h),
                        ('integer lattice refinement needed',name,child,h))
        snapshots[-1]['new_deflations']=added
        if not added:
            break
        require(len(basis)<=len(S), (name,basis,S))
    return dict(name=name,S=S,full_neighbors=allpairs['count'],full_eligible=len(candidates),
                snapshots=snapshots,basis=basis,
                standing='all-height completeness conditional on L7856 section 3')


def run():
    witnesses=[]
    tested=0
    for m in [3,5]:
        for n in range(1,502,2):
            if n%m==0:
                continue
            for c in [-1,1]:
                r=ratio(m,n,c)
                child,rec=deflate(m,r)
                if child is not None and rec['index']%2:
                    witnesses.append(dict(m=m,**rec))
                tested+=1
    large=ratio(3,391757527,1)
    child,large_record=deflate(3,large)
    require(child==Fraction(22,21) and large_record['index']==5,large_record)
    print('direct cases',tested,'nonfundamental odd examples',witnesses)
    print('index-five literal',large_record)
    m17=[ratio(3,n,-1) for n in [17,25,37,55,41,61,91,125,407,1517,3355]]
    m17+=[ratio(3,n,1) for n in [121,4961]]
    m17_records=[]
    for r in m17:
        child,rec=deflate(3,r)
        require(child is None or child in m17,(r,child))
        m17_records.append(rec)
    print('M17 conditional coset deflations',m17_records)
    mean_tests=[
        mean_test('T1_plus_root',3,[ratio(3,1,1)],[ratio(3,1,-1)]),
        mean_test('F1_plus_root',5,[ratio(5,1,1),ratio(5,3,1)],[ratio(5,1,-1)]),
        mean_test('M17_plus_deflated_row',3,m17[:7],[ratio(3,41,-1)]),
        mean_test('M17_plus_one_M5_row',3,m17[:7],[ratio(3,5,-1)]),
        mean_test('M17_plus_both_M5_rows',3,m17[:7],
                  [ratio(3,5,-1),ratio(3,7,-1)]),
    ]
    require(not mean_tests[0]['all_same_mean'] and not mean_tests[1]['all_same_mean']
            and mean_tests[2]['all_same_mean'],mean_tests)
    require(mean_tests[3]['all_same_mean'] and not mean_tests[4]['all_same_mean'],
            mean_tests)
    for test in mean_tests:
        print('exact mean kernel',test)
    mixed_n=391757527*(3*391757527+2)
    mixed_root=square_split(3,mixed_n)
    require(mixed_root['u']==391757527 and mixed_root['sign']==1,mixed_root)
    mixed_chain=dict(n=mixed_n,first=mixed_root,second=large_record)
    print('mixed square/odd chain',mixed_chain)
    lost=lost_prime_tests()
    print('direct odd-lift lost-prime cases',len(lost),'first',lost[0])
    pell=load_pell()
    closures=[close_conditional(name,m,inputs,pell) for name,m,inputs in
              [('T1',3,[1]),('F1',5,[1,3]),('P65_two',3,[65,49]),
               ('P85_one',3,[85]),('P13_two',3,[13,5]),
               ('P31_three',3,[31,47,71]),('F13',5,[13,33,83]),
               ('F17',5,[17,43,27])]]
    for closure in closures:
        print('conditional closure',closure)
    return dict(direct_cases=tested,odd_witnesses=witnesses,large=large_record,
                mixed_chain=mixed_chain,mean_tests=mean_tests,
                m17=m17_records,lost_prime_tests=lost,closures=closures)
