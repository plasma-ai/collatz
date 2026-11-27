"""Exact finite-contact checks and the endpoint-carry obstruction."""
from .model import *
from itertools import product
from math import gcd,lcm
from sympy import Matrix

def conv(a,b):
    cs=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b): cs[j+k]+=x*y
    return cs

def trim(a):
    while len(a)>1 and a[-1]==0: a.pop()
    return a

def kernel(bits,r):
    degree=2*r
    matrix=Matrix([[bits[j-k] for k in range(degree+1)] for j in range(degree+1,3*r+1)])
    candidates=[]
    for v in matrix.nullspace():
        den=lcm(*(int(x.q) for x in v))
        q=[int(x*den) for x in v]
        g=gcd(*q)
        q=[x//g for x in q]
        candidates.append(q)
    require(bool(candidates),'contact kernel nonempty')
    q=min(candidates,key=lambda a:sum(map(abs,a)))
    p=conv(q,bits)[:degree+1]
    return q,p


def run():
    qvalue=Fraction(N,A)
    data=json.loads((Path(__file__).resolve().parents[1]/"assets/witnesses.json").read_text())
    checks=[]
    for r in range(1,9):
        degree,J=2*r,3*r+1
        length=J+r+1
        patterns=data["contact_patterns"][str(r)]
        for index,bits in enumerate(patterns):
            pair=make_pair(bits,i=11)
            m,states=pair['m'],pair['states']
            Q,P=kernel(bits,r)
            qnorm=sum(map(abs,Q)); snorm=qnorm+sum(map(abs,P))
            require(qnorm< N,'computed small coefficients')
            require(qnorm<=(2*r+1)*(4*r+3),'computed universal norm range')
            rem=conv(Q,bits)
            for j,c in enumerate(P): rem[j]-=c
            require(all(c==0 for c in rem[:J]),'formal contact order')
            qeval,peval=polyval(Q,qvalue),polyval(P,qvalue)
            require(qeval!=0,'small coefficient evaluation nonzero')
            b=beta(m); U,V=-b.numerator,b.denominator
            require(V%2==1,'odd beta denominator')
            integer=A**degree*(U*qeval+V*peval)
            require(integer.denominator==1,'integer form')
            I=integer.numerator
            require(I==0 or vp(I)>=22*J,'complete precision')
            K=max(U,V); S=(2*r+1)*(2*r+2)*(4*r+3)
            require(abs(I)<=K*A**degree*S,'height bound')

            # Correct endpoint error before asking for a zero carry polynomial.
            Ks=[D*x+BS[0] for x in states]
            C=[DELTA*D*e for e in bits]+[0]
            C[0]+=A*Ks[0]; C[-1]-=A*Ks[-1]
            require(polyval(C,qvalue)==0,'endpoint-corrected zero')
            carries=[0]
            for c in C:
                h,rest=divmod(c+A*carries[-1],N)
                require(rest==0,'integral carry')
                carries.append(h)
            require(carries==[0]+Ks[1:]+[0],'carries are actual displacements')
            quotient=Ks[1:]
            require(conv([N,-A],quotient)==C,'exact linear-factor identity')
            require(conv(Q,C)==conv([N,-A],conv(Q,quotient)),'contact multiplication only convolves old carries')
            checks.append({'r':r,'pattern':index,'length':length,'q_norm':qnorm,
                           's_norm':snorm,'I_zero':I==0,'v2_I':None if I==0 else vp(I),
                           'height_margin_passes':K*A**degree*S<N**J,
                           'source_bits':pair['R'].bit_length()})

    # Images of the two native branches are disjoint modulo A.  An initial
    # six-letter-overlap driver is 1 modulo 3 and cannot be such an image.
    images=[b*pow(N,-1,A)%A for b in BS]
    require(images[0]!=images[1] and all(x%3==2 for x in images),'separate images')
    equal_length_tests=0
    for length in range(1,5):
        codes=list(product((0,1),repeat=length))
        constants=[]
        for bits in codes:
            constant=sum(BS[e]*A**(length-1-j)*N**j for j,e in enumerate(bits))
            constants.append(constant)
        for j in range(len(codes)):
            for k in range(j):
                diff=constants[j]-constants[k]
                last=max(t for t in range(length) if codes[j][t]!=codes[k][t])
                require(vp(diff,3)==2+14*(length-1-last),'exact last-difference valuation')
                require(diff%A**length!=0,'no alternate integral same-endpoint input')
                equal_length_tests+=1

    r=723
    S=(2*r+1)*(2*r+2)*(4*r+3)
    require((2*r+1)*(4*r+3)<N<(2*r+3)*(4*r+7),'universal norm cutoff')
    # Conservative all-original range R<=2^h uses K<2^30*R^log_2(3).
    lo,hi=0,20000
    while hi-lo>1:
        mid=(lo+hi)//2
        if 2**30*3**mid*A**(2*r)*S<N**(3*r+1): lo=mid
        else: hi=mid
    json_write('contact_carry.json',{'contact_cases':checks,'image_residues':images,
        'equal_length_tests':equal_length_tests,'max_guaranteed_r':r,
        'finite_initial_range_R_power_two':lo,'lifetime_bound_L_strict':2*r*r+3*r+2})
    print('PASS: 24 contact/carry cases and',equal_length_tests,'code comparisons; finite initial range exponent',lo)
