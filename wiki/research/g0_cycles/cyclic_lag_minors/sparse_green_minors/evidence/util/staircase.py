"""Sparse Green recurrence, exact cofactors, and bordered-degree first tests.

All arithmetic is exact.  The normalized staircase is over Z[1/6] only
for multiplier 3; other multipliers retain their normalization cost.
"""
from fractions import Fraction as F
from math import gcd, lcm, factorial
from pathlib import Path
import argparse
import itertools
import json

from common import cycle_of, rotate_to_min, first_contraction, req
from common import fixtures, norm
from certificates import CASES, context

HERE = Path(__file__).resolve().parent


def det(a):
    """Integer Bareiss, with exact divisions and pivoting."""
    a = [list(row) for row in a]
    n = len(a)
    if not n:
        return 1
    sign, old = 1, 1
    for k in range(n-1):
        if not a[k][k]:
            j = next((j for j in range(k+1,n) if a[j][k]),None)
            if j is None:
                return 0
            a[k],a[j] = a[j],a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q,r=divmod(pivot*a[i][j]-a[i][k]*a[k][j],old)
                req(not r,"exact Bareiss division")
                a[i][j]=q
        for i in range(k+1,n):
            a[i][k]=0
        old=pivot
    return sign*a[-1][-1]


def detq(a):
    n=len(a)
    den=lcm(*(F(v).denominator for row in a for v in row))
    return F(det([[int(v*den) for v in row] for row in a]),den**n)


def stair(word,lo,hi,mu=3):
    """sigma[-1]=0; sigma jumps by 2^B_i/mu^(i+1) at B_i."""
    k=len(word)
    jumps={}
    b,i=0,0
    while b<=hi:
        jumps[b]=F(2)**b/F(mu)**(i+1)
        b+=word[i%k];i+=1
    b,i=0,0
    while b>lo:
        i-=1;b-=word[i%k]
        jumps[b]=F(2)**b/F(mu)**(i+1)
    sigma={-1:F(0)}
    for t in range(0,hi+1):
        sigma[t]=sigma[t-1]+jumps.get(t,F(0))
    for t in range(-2,lo-1,-1):
        sigma[t]=sigma[t+1]-jumps.get(t+1,F(0))
    return sigma,jumps


def cofactor_form(sigma,rows,cols):
    n=len(rows)
    vals=[[sigma[r-c] for c in cols]for r in rows]
    den=lcm(*(x.denominator for row in vals for x in row))
    mat=[[int(x*den)for x in row]for row in vals]
    rect=[[mat[i][j]-mat[i][0]-mat[0][j]+mat[0][0]
           for j in range(1,n)]for i in range(1,n)]
    aa=det(rect)*den
    bb=det(mat)
    content=gcd(aa,bb)
    if not content:
        return dict(a=0,b=0,raw_a=F(0),raw_b=F(0),content=F(0))
    sign=-1 if aa<0 or (not aa and bb<0) else 1
    a,b=sign*aa//content,sign*bb//content
    raw_a,raw_b=F(aa,den**n),F(bb,den**n)
    factor=sign*F(content,den**n)
    req(raw_a==factor*a and raw_b==factor*b,"paid rational coefficient content")
    return dict(a=a,b=b,raw_a=raw_a,raw_b=raw_b,content=factor)


def certificate(form,r,delta,m):
    a,b=form['a'],form['b']
    if a<=0 or b<0:
        return None
    g=gcd(a*r+b,a*delta)
    req(gcd(a,b)==1 and delta%g==0,"primitive fixed divisor divides context modulus")
    cap=F(g-b,a)
    return dict(fixed_divisor=g,cap=cap,cap_decimal=float(cap),
                subunit=cap>m,positive=True,value=a*m+b,norm=norm(a*m+b))


MASKS={
    '306':([0,3,12],[-6,-4,4]),
    'modified306':([0,4,9],[0,1,9]),
    'third306':([0,3,4],[-12,-9,-3]),
}


def words():
    for name,w,mu,c in fixtures():
        if name in CASES:
            yield name,rotate_to_min(list(w))[0]
    yield 'third306',json.loads((HERE.parent/'assets/third_cycle.json').read_text())['word']


def rederive(name,word):
    _,_,labels=cycle_of(word)
    m=labels[0];z=CASES[name]
    req(first_contraction(word)[0]==len(word),'seam-only source for sparse height bound')
    rows,cols=MASKS[name]
    low=-sum(z['past']);high=sum(z['future'])-1
    sigma,jumps=stair(word,low,high)
    form=cofactor_form(sigma,rows,cols)
    weight=sum(v for t,v in jumps.items() if low<=t<=high)
    count=sum(low<=t<=high for t in jumps)
    req(weight<=F(count,3),'seam-only sparse jump mass bound')
    req(abs(form['raw_a'])<=2*weight**2 and abs(form['raw_b'])<=6*weight**3,
        'fully charged cubic cofactor real height')
    req((form['a'],form['b'])==(z['a'],z['b']),"independent sparse derivation of cubic coefficients")
    r,delta,_,_=context(z['past'],z['future'])
    cert=certificate(form,r,delta,m)
    req(cert['subunit'],"known cubic first test")
    for c in (1,-1,5,7,19):
        for root in (F(1),F(17),m):
            matrix=[[root+c*sigma[rr-cc]for cc in cols]for rr in rows]
            req(detq(matrix)==c**2*(form['raw_a']*root+c*form['raw_b']),"universal cubic cofactor identity")
    # One-period extension, including both seams, checked against closure.
    a,k=sum(word),len(word)
    ss,_=stair(word,-a-2,a+2)
    lam=F(2**a,3**k)
    for t in range(-a-2,2):
        req(m+ss[t+a]==lam*(m+ss[t]),"closed multiplicative seam")
    return dict(root=m,rows=rows,columns=cols,form=form,certificate=cert,
                jump_count=count,jump_weight=weight,
                interval=[low,high],jumps={str(t):v for t,v in jumps.items() if low<=t<=high})


def borders(name,word):
    base=rederive(name,word)
    rows,cols=MASKS[name];z=CASES[name]
    lo,hi=base['interval'];sigma,_=stair(word,lo,hi)
    r,delta,_,_=context(z['past'],z['future'])
    best=None
    counts=dict(tested=0,zero=0,positive=0,subunit=0,positive_root=0)
    first_root=None
    for nr,nc in itertools.product(range(-6,25),range(-12,13)):
        if nr in rows or nc in cols:
            continue
        rr,cc=sorted(rows+[nr]),sorted(cols+[nc])
        if min(rr)-max(cc)<lo or max(rr)-min(cc)>hi:
            continue
        counts['tested']+=1
        f=cofactor_form(sigma,rr,cc)
        weight=base['jump_weight']
        req(abs(f['raw_a'])<=factorial(3)*weight**3 and
            abs(f['raw_b'])<=factorial(4)*weight**4,
            'bordered sparse-jump real height bound')
        if not f['a'] and not f['b']:
            counts['zero']+=1;continue
        if f['a']>0 and f['b']<0:
            counts['positive_root']+=1
            if first_root is None:
                first_root=dict(rows=rr,columns=cc,form=f,root=F(-f['b'],f['a']))
        cert=certificate(f,r,delta,base['root'])
        if cert is None:
            continue
        counts['positive']+=1
        counts['subunit']+=cert['subunit']
        if best is None or cert['cap']>best['certificate']['cap']:
            best=dict(rows=rr,columns=cc,form=f,certificate=cert)
    if best:
        n=4
        for c in (1,-1,5,7):
            matrix=[[base['root']+c*sigma[rr-cc] for cc in best['columns']]for rr in best['rows']]
            f=best['form']
            req(detq(matrix)==c**(n-1)*(f['raw_a']*base['root']+c*f['raw_b']),"bordered homogeneous identity")
    return base|dict(bordered_counts=counts,best_border=best,first_positive_root=first_root)


def controls():
    out=[]
    for name,word,mu,c in fixtures():
        if name in ('306','modified306'):
            continue
        word,m=rotate_to_min(list(word),mu,c)
        a,k=sum(word),len(word)
        sigma,_=stair(word,-a,a,mu)
        examples=[]
        for rows,cols in itertools.product(itertools.combinations(range(min(a,5)),3),repeat=2):
            theta=detq([[m+c*sigma[r-s]for s in cols]for r in rows])
            if not theta:continue
            # Exact transformation to the native multiplication matrix.
            factor=F(mu**(k*3))*F(2)**(sum(cols)-sum(rows)-3)
            raw=factor*theta
            if m.denominator==1:
                req(raw.denominator==1 and norm(raw)>=1,"native actual-label determinant floor")
            if mu==3:
                req(norm(theta)==norm(raw),"only 2,3 normalization is free")
            if len(examples)<2 or norm(theta)<1:
                examples.append(dict(rows=rows,cols=cols,theta=theta,norm_theta=norm(theta),
                                     raw=raw,norm_raw=norm(raw),factor=factor))
            if mu==5 and norm(theta)<1:break
        out.append(dict(name=name,word=word,m=m,mu=mu,c=c,examples=examples[:3]))
    return out


def small_sign_test():
    # Explicit counterexample to a nonuniform ordered-mask positivity rule,
    # not to source-conditioned selection among masks.
    for k in range(2,8):
        for w in itertools.product((1,2,3),repeat=k):
            if 2**sum(w)<=3**k:continue
            w,m=rotate_to_min(list(w))
            if m<=1:continue
            sigma,_=stair(w,-6,8)
            for rows in ((0,1,3),(0,2,3),(0,1,4),(0,3,4)):
                for cols in ((0,1,3),(0,2,3),(0,1,4),(0,3,4)):
                    f=cofactor_form(sigma,rows,cols)
                    if f['a']>0 and f['b']<0:
                        return dict(word=w,m=m,rows=rows,cols=cols,form=f,
                                    polynomial_root=F(-f['b'],f['a']))
    return None


def canonical_test():
    import sympy as sp
    m,c,mu=sp.symbols('m c mu')
    s0=1/mu;s1=(mu+2)/mu**2
    out=[]
    for first_two_ones in (True,False):
        s2=(mu**2+2*mu+4)/mu**3 if first_two_ones else s1
        mat=sp.Matrix([[m+c*s0,m,m],[m+c*s1,m+c*s0,m],
                       [m+c*s2,m+c*s1,m+c*s0]])
        wanted=(c*c*((mu-2)*m+c)/mu**3 if first_two_ones else
                c*c*((mu**2-2*mu+4)*m+mu*c)/mu**4)
        req(sp.cancel(mat.det()-wanted)==0,'canonical cubic symbolic identity')
        out.append(dict(first_two_ones=first_two_ones,formula=str(wanted)))
    for e2 in (1,2,3):
        x1=(3*m+c)/2;x2=(9*m+5*c)/4;x3=(27*m+19*c)/2**(e2+2)
        raw=sp.Matrix([[18*x1,27*m,27*m],[12*x2,18*x1,27*m],
                       [2**(e2+2)*x3,12*x2,18*x1]])
        req(sp.expand(raw.det()-729*c*c*(m+c))==0,'integer actual-label canonical minor')
    x1=(3*m+c)/2;x2=(9*m+5*c)/8
    raw=sp.Matrix([[18*x1,27*m,27*m],[24*x2,18*x1,27*m],[24*x2,24*x2,18*x1]])
    req(sp.expand(raw.det()-243*c*c*(7*m+3*c))==0,'second integer actual-label canonical minor')
    checks=[]
    for name,w,mu,c in fixtures():
        w,m=rotate_to_min(list(w),mu,c)
        if mu==3 and c>0 and m>c:
            req(w[0]==1 and w[-1]>=2 and w[1%len(w)]in(1,2),
                'minimum-rooted local exponent constraints')
        if w[0]!=1 or w[-1]<2:
            continue
        ss,_=stair(w,-2,2,mu)
        value=detq([[m+c*ss[r-s]for s in range(3)]for r in range(3)])
        expected=(c*c*((mu-2)*m+c)/mu**3 if w[1%len(w)]==1 else
                  c*c*((mu**2-2*mu+4)*m+mu*c)/mu**4)
        req(value==expected,'native canonical source identity')
        if mu==3 and c>0 and m>c:
            req(value>0,'uniform nonvanishing at positive minimum')
        if mu==3 and m.denominator==1:
            req(not value or norm(value)>=1,'canonical ordinary norm floor')
        checks.append(dict(name=name,word_start=w[:2],word_last=w[-1],root=m,
                           mu=mu,c=c,value=value,norm=norm(value)))
    return dict(symbolic=out,checks=checks)
