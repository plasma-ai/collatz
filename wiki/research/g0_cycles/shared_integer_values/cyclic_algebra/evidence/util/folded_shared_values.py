"""A literal smaller-cycle supplier from coincident mantissa slots.

For gcd(K,E)=g>1, group indices modulo the reduced slot permutation.
When every forcing coefficient has the same odd core, their ratios are
powers of two and produce positive integer exponents. Shared values are
the exact weighted means, not an independently chosen matching.
"""
import sys
from fractions import Fraction as Q
from math import gcd
import json,time
from common import capped_words,word_data,cycle_values,rotate_capped
from structural_checks import orbit


def two_part(x):
    if x<=0 or x.denominator&(x.denominator-1):raise ValueError('positive dyadic')
    a=x.numerator;v=-(x.denominator.bit_length()-1)
    while a%2==0:a//=2;v+=1
    return a,v


def fold(w,m=3,c=1):
    K,E,ps,D,C=word_data(w,m);g=gcd(K,E)
    if g==1:return dict(g=1)
    k,e=K//g,E//g
    xs=cycle_values(w,m,c);forcing=[Q(0)]*k;shared=[Q(0)]*k
    for j,x in enumerate(xs):
        d=j*e-k*ps[j];level,r=divmod(d,k);weight=Q(2)**(-level)
        forcing[r]+=weight;shared[r]+=weight*x
    for j in range(k):
        r=j*e%k;rr=(j+1)*e%k
        b0=(j+1)*e//k-j*e//k
        if m*shared[r]+c*forcing[r]!=2**b0*shared[rr]:
            raise RuntimeError('unaveraged grouped literal row')
    av=[two_part(x) for x in forcing]
    row=dict(g=g,k=k,e=e,forcing=list(map(str,forcing)),odd_parts=[a for a,v in av])
    if len({a for a,v in av})!=1:return row
    a=av[0][0];fw=[];ys=[]
    for j in range(k):
        r=j*e%k;rr=(j+1)*e%k
        b=(j+1)*e//k-j*e//k+av[rr][1]-av[r][1]
        fw.append(b);ys.append(shared[r]/forcing[r])
    if min(fw)<1 or sum(fw)!=e:raise RuntimeError('fold admissibility')
    for j,y in enumerate(ys):
        if m*y+c!=2**fw[j]*ys[(j+1)%k]:raise RuntimeError('fold literal row')
    if min(ys)<min(xs) or max(ys)>max(xs):raise RuntimeError('positive average')
    if all(x.denominator==1 for x in xs) and gcd(a,2**e-m**k)==1:
        if any(y.denominator!=1 for y in ys):raise RuntimeError('fold integrality')
    row.update(A=a,fold_word=fw,fold_values=list(map(str,ys)),
               coprime_denominators=gcd(a,2**e-m**k)==1,
               source_min=str(min(xs)))
    return row


def primitive(w):
    return not any(len(w)%d==0 and w==w[:d]*(len(w)//d) for d in range(1,len(w)))


def cell(k,e):
    count=0;prim=0;constant=0;unit=0;strict=0;examples=[];fail=[];start=time.monotonic()
    for w in capped_words(k,e):
        count+=1
        if not primitive(w):continue
        prim+=1;row=fold(w)
        if 'fold_word' in row:
            constant+=1
            if row['A']==1:unit+=1
            if row['coprime_denominators']:strict+=1
            if len(examples)<4:
                examples.append(dict(word=w,fold=row))
        elif len(fail)<2:fail.append(dict(word=w,fold=row))
    return dict(K=k,E=e,words=count,primitive_capped=prim,constant_odd=constant,
                pure_two=unit,descent_supplier=strict,examples=examples,
                failed_profiles=fail,seconds=round(time.monotonic()-start,3))


if __name__=='__main__':
    controls=[(3,1,1),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
              (3,5,19),(3,5,23),(3,5,187),(3,59,217),(3,13,131)]
    for m,c,x in controls:
        w,xs=orbit(x,m,c);w=rotate_capped(w)
        print(json.dumps(dict(control=(m,c,x),word=w,fold=fold(w,m,c))),flush=True)
    for pair in sys.argv[1:]:
        print(json.dumps(cell(*map(int,pair.split(',')))),flush=True)
