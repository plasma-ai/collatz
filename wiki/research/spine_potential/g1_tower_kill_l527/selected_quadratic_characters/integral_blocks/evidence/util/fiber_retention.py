"""Search-free exact certificates for complete quadratic fibers and controls.

All required witnesses are owner-relative assets. Arithmetic is integer or
rational, including square-root upper bounds, Smith saturation and Gram pivots.
The infinite arguments are on L12580--L12585; no finite run proves H1 for an
ordinary infinite orbit. The imported common.need survives Python -O.
"""
import itertools
import json
import math
import sys
from fractions import Fraction as Q

from flint import fmpq_mat, fmpz_mat, fmpz_poly

from .common import ASSETS, need
from .fiber_families import evaluate, long_window, point, source, two_point
from .lattice import I_value, RHO, Source, combo, conv, flat, integer_kernel, normal_basis, wnorm
from .literal_words import literal


def read(name):
    return json.loads((ASSETS/name).read_text())


def form_check(A,c,m,extra=0):
    need(len(A)==3 and all(len(p)==m for p in A),'three complete native coefficient arrays')
    need(all(type(x) is int for p in A for x in p),'ordinary integer coefficients')
    need(A[1][-1]==A[2][-1]==0,'native degree caps')
    need(not any(Source(c,None).series(A,2*m-2+extra)),'all native contact rows, including convolution tails')


def matrix(B):
    return fmpz_mat([[x for p in A for x in p] for A in B])


def saturated(B,rank):
    need(len(B)==rank,'entire rational kernel dimension retained')
    if not B:
        return
    S=matrix(B).snf()
    need(all(S[i,i]==1 for i in range(rank)),'kernel basis is saturated in the ambient coefficient integers')


def square(p,q,m):
    return [conv(p,p,m),[-2*x for x in conv(p,q,m)],conv(q,q,m)]


def rounding_certificates():
    labels=('joint_critical_33','joint_critical_45','joint_critical_60','joint_seed2_37','joint_x27_56',
            'selected_x4098_4','selected_x27_56','selected_two_point_48')
    for label in labels:
        row=read('fiber_'+label+'.json')
        m=row['m'];N=2*m-2;scale=3**(m-1)
        prefix='joint' if row['image_type']=='point' else 'selected'
        need(label==f"{prefix}_{row['kind']}_{m}" and row['image_type'] in ('point','source'),
             'retained fiber has exactly the declared family, order and image type')
        c,C=source(row['kind'])
        need(C==row['C'] and c[:N]==row['coefficients'],'complete coefficients match the declared fixed source or formal generator')
        c=c[:N]
        A=row['form'];cert=row['certificate'];L=cert['lift'];Z=cert['kernel']
        D=int(cert['denominator']);nums=[int(x) for x in cert['correction_numerators']]
        need(D>0 and len(nums)==len(Z) and all(0<=x<D for x in nums),'exact fractional kernel corrections')
        for P in [A,L]+Z:
            form_check(P,c,m)
        full=normal_basis(Source(c,C),m)
        if row['image_type']=='point':
            image=lambda P:[int(v*scale) for v in point(P)]
            need(image(A)==row['image'] and min(image(A))>=0 and any(image(A)),'nonzero positive image retained')
        else:
            need(C is not None,'one ordinary C defines the entire source fiber')
            image=lambda P:[I_value(P,C,m)]
            g=math.gcd(*(I_value(P,C,m) for P in full))
            need(g==int(row['primitive_value']),'full ordinary source image content from a saturated native basis')
            need(I_value(A,C,m)==int(row['value'])>0,'unchanged positive original source value')
            if row['kind']=='two_point':
                need(Q(g,scale*C*C)>Q(row['allowance']),'entire nonliteral selected class exceeds the bare allowance')
        need(image(A)==image(L) and all(not any(image(P)) for P in Z),'original lift and whole kernel use exactly the chosen image')
        rank=fmpz_mat([image(P) for P in full]).rank()
        saturated(Z,len(full)-rank)
        Zi=[flat(P,m) for P in Z];Li=flat(L,m)
        means=[D*Li[j]+sum(nums[i]*Zi[i][j] for i in range(len(Z))) for j in range(3*m)]
        need(all(sum(x*y for x,y in zip(means,z))==0 for z in Zi),'exact weighted orthogonal real representative')
        factors=[n*(D-n) for n in nums]
        squares=[means[j]**2+sum(factors[i]*Zi[i][j]**2 for i in range(len(Z))) for j in range(3*m)]
        roots=[math.isqrt(x) for x in squares]
        roots=[r+(r*r!=x) for r,x in zip(roots,squares)]
        bound=Q(sum(roots),D*scale)
        need(bound==Q(row['bound']),'exact full-price second-moment rounding certificate')
        need(wnorm(A)==Q(row['price'])<=bound,'constructed integer lift pays its entire coefficient price')
        allowance=(1+evaluate(c[:m-1]))**2*Q(4,3)**sum(bool(x) for x in c)
        need(allowance==Q(row['allowance']),'unchanged half-prefix mass and complete deposit allowance')
        need((wnorm(A)<=allowance)==(row['kind']!='two_point'),
             'each stated affordable construction, and the nonliteral failure, has its claimed price comparison')
        need((bound<=allowance)==(label not in ('joint_critical_60','selected_two_point_48')),
             'the sufficient rounding bound passes exactly the stated bare allowances')
        if C is not None:
            I=I_value(A,C,m)
            need(I>0 and I%2**N==0 and wnorm(A)>=Q(2**N,scale*C*C),'ordinary original integer consumer')
            if row['image_type']=='source':
                need(I//int(row['primitive_value'])==(8198 if C==4099 else 1),
                     'the stated jointly chosen ordinary source multiple is retained')
    print('eight complete fiber certificates, including saturation and all original prices',flush=True)


def window_controls():
    word,ends,us=long_window()
    c=literal(word)
    for i,(U,newU) in enumerate(zip(us,us[1:]),1):
        m=U//2+1;newm=newU//2+1;delta=newm-m
        E=ends[i-1]-U
        q=[1,0,-2];p=conv(c[:U],q,U+1);p[U]+=2**E
        A=square(p,q,newm)
        form_check(A,c, newm)
        need(min(point(A))>=0 and any(point(A)) and A[2][0]==1,'fresh positive form retains its nonzero head')
        need(newU==5*U+2*i+4 and delta==2*U+i+2,'exact successive endpoint recurrence')
        residual=[x-y for x,y in zip(conv(q,c,3*U+3),p+[0]*(2*U+2))]
        need(not any(residual[:3*U+2]) and residual[3*U+2]!=0,'exact rational-agreement order')
        need(2*U<=newm-1 and U+2<=newm-2,'fresh square fits every native cap')
        if i<=2:
            need(not normal_basis(Source(c,None),m,extra=delta),'entire old-cap transfer lattice is zero')
    c,_=source('seed2')
    cases=read('fiber_transfer_windows.json')
    need([(r['m'],r['newm']) for r in cases]==[(10,23),(23,37),(37,57),(57,76)],
         'all four stated transfer windows are present exactly once')
    for row in cases:
        m=row['m'];newm=row['newm'];delta=newm-m;K=row['kernel']
        need(row['coefficients']==c[:2*m-2+delta],'window uses the same complete literal coefficients')
        full=normal_basis(Source(c,None),m,extra=delta)
        for P in K:
            form_check(P,c,m,delta)
        saturated(K,len(full))
        for key,n in [('old',m),('new',newm)]:
            P=row[key+'_form'];form_check(P,c,n)
            need(min(point(P))>=0 and any(point(P)) and wnorm(P)==Q(row[key+'_price']),'complete endpoint cone upper witness')
        if not K:
            need(row['lower_squared'] is None,'empty transfer minimum retained as infinity')
            continue
        T=fmpz_mat([flat(P,m) for P in K]);G=fmpq_mat(T*T.transpose());pivots=[]
        for i in range(len(K)):
            p=G[i,i];need(p>0,'positive exact Gram-Schmidt pivot')
            pivots.append(Q(int(p.numerator),int(p.denominator)))
            for j in range(i+1,len(K)):
                for k in range(j,len(K)):
                    value=G[j,k]-G[j,i]*G[i,k]/p
                    G[j,k]=G[k,j]=value
        low=min(pivots)/scale_at(m)**2
        need(low==Q(row['lower_squared']),'full-module all-nonzero rational lower certificate')
        need((low/Q(row['old_price'])**2>2**(2*delta))==row['acquisition_exceeds_one'],'acquisition comparison uses a lower bound and an actual old upper witness')
        need(row['acquisition_exceeds_one']==(m in (23,37)),
             'both stated greater-than-one-bit window exclusions hold')
    print('cofinal zero-transfer construction and four complete finite window certificates',flush=True)


def scale_at(m):
    return 3**(m-1)


def critical_squares():
    c,_=source('critical')
    cases=read('fiber_critical_clock.json')
    need([(r['m'],r['U']) for r in cases]==list(zip(
        [7,10,14,18,22,27,33,39,45,52,60],
        [13,19,26,34,43,53,64,76,89,103,118])),
        'all eleven stated critical-clock endpoints are present exactly once')
    for row in cases:
        m=row['m'];A=row['form'];form_check(A,c,m)
        need(row['D']==sum(bool(x) for x in c[:2*m-2]),'complete critical-clock deposit count')
        need(min(point(A))>=0 and any(point(A)) and wnorm(A)==Q(row['price']),'critical-clock full quadratic upper witness')
        allowance=(1+evaluate(c[:m-1]))**2*Q(4,3)**row['D']
        need(wnorm(A)<=allowance,'the critical-clock full quadratic witness is affordable')
        dp=(m-1)//2;dq=min((m-2)//2,m-2-dp)
        rows=[[c[k-a] if k>=a else 0 for a in range(dq+1)] for k in range(dp+1,m-1)]
        K=integer_kernel(rows,dq+1)
        need(len(K)==row['square_space_rank']==1,'complete saturated linear square family is a single line')
        q=K[0];p=conv(q,c,dp+1);S=square(p,q,m)
        form_check(S,c,m)
        need(math.gcd(*(p+q))==1,'primitive linear generator has full integer content one')
        need(S==row['square_form'] and wnorm(S)==Q(row['square_price']),'exact primitive square-family price')
        if m in (14,27,33,39,45,52,60):
            need(wnorm(S)>allowance,'the stated primitive-square restriction exceeds the bare allowance')
    print('critical-clock full witnesses and primitive square-family comparisons',flush=True)


def resultant(A,B):
    c,b,a=[fmpz_poly(p) for p in A]
    f,e,d=[fmpz_poly(p) for p in B]
    return (a*f-c*d)**2-(a*e-b*d)*(b*f-c*e)


def two_point_pairs():
    c=two_point(350)
    cases=read('fiber_two_point_pairs.json')
    need([r['m'] for r in cases]==[48,56],'both stated captured-pair orders are present')
    for row in cases:
        m=row['m'];pair=row['pair']
        need(len(pair)==len(row['pair_prices'])==len(row['second_values'])==2,
             'each captured-pair witness retains both full forms and both prices')
        for P,price,second in zip(pair,row['pair_prices'],row['second_values']):
            form_check(P,c,m)
            need(wnorm(P)==Q(price)<Q(4,3)**(m-1)/9,'entire captured quadratic is below the ordinary floor')
            need(I_value(P,3,m)==0,'capture at the unchanged ordinary source C3')
            need(sum(P[0])-sum(P[1])+sum(P[2])==second!=0,'unit evaluation is not silently an exact root')
        R=resultant(*pair)
        need(bool(R),'captured pair has nonzero resultant over Q(z)')
        need(R.degree()==row['resultant_degree'] and next(i for i,x in enumerate(R) if x)==row['resultant_order'],'exact resultant degree and order')
        need(row['resultant_degree']==4*m-6 and row['resultant_order']==2*m-2,
             'both captured pairs have precisely the displayed order and degree')
        need(evaluate([int(x) for x in R])==0,'resultant has the required point root but is not zero')
    print('two-point recurrence and two coprime captured quadratic pairs',flush=True)


def odd_images():
    for r in range(1,13):
        H=2**r;a=H-1;b=H*a;d=H*H*a;c=[a,0,b,0,0,d]
        raw=[[[0,0,0,0],[0,0,-b,0],[1,0,0,0]],
             [[0,0,a*b,0],[-a,0,0,0],[0,1,0,0]],
             [[0,0,0,0],[0,0,0,0],[0,0,1,0]],
             [[0,0,0,-b],[0,1,0,0],[0,0,0,0]]]
        B=[[[p0[k]-a*p1[k]+a*a*p2[k] for k in range(4)],
            [p1[k]-2*a*p2[k] for k in range(4)],p2] for p0,p1,p2 in raw]
        for P in B:
            form_check(P,c,4)
        full=normal_basis(Source(c,None),4)
        need(matrix(B).hnf()==matrix(full).hnf(),'symbolic odd-index basis is the entire integral lattice')
        rows=[]
        for P in B:
            v=[int(27*x) for x in point(P)]
            need(v[1]%3==v[2]%3==0,'normalized native image is integral')
            rows.append([v[0],v[1]//3,v[2]//3])
        minors=[int(fmpz_mat([rows[i] for i in ix]).det()) for ix in itertools.combinations(range(4),3)]
        need(math.gcd(*minors)==2**(6+2*r)*(2**r-1)**2,'full normalized point-image index, including odd part')
        need(wnorm(B[2])==RHO**2*H**2 and min(point(B[2]))>=0,'odd index does not destroy the cheap positive square')
    print('twelve exact literal odd-index controls',flush=True)


def image_indices():
    cases=read('fiber_image_indices.json')
    need([(r['kind'],r['m']) for r in cases]==[
        ('critical',14),('critical',27),('critical',33),('critical',45),
        ('x27',12),('x27',20),('x27',33),('x27',56)],
        'all eight stated full image-index cases are present exactly once')
    for row in cases:
        c,C=source(row['kind']);m=row['m'];B=normal_basis(Source(c,C),m)
        rows=[]
        for A in B:
            v=[int(x*3**(m-1)) for x in point(A)]
            need(v[1]%3==v[2]%3==0,'native image normalization')
            rows.append([v[0],v[1]//3,v[2]//3])
        H=fmpz_mat(rows).hnf();need(H.rank()==3,'tested point image has full rank')
        h=fmpz_mat([[int(H[i,j]) for j in range(3)] for i in range(3)])
        need(abs(int(h.det()))==int(row['index']),'full finite point-image index')
        S=h.snf();need([str(S[i,i]) for i in range(3)]==row['smith'],'finite image Smith factors')
        b=row['binary_index'];modulus=2**b
        need(int(row['index'])==modulus and row['odd_index']==1 and row['one_congruence'],
             'the tested congruence has exactly the entire image index')
        root=(-sum(c[j]*2**j*pow(3,-j,modulus) for j in range(b)))%modulus
        need(all((int(h[i,0])+3*root*int(h[i,1])+3*root*root*int(h[i,2]))%modulus==0 for i in range(3)),'entire image satisfies the finite scalar congruence')
        if C is not None:
            need(root==C%modulus,'finite residue uses the unchanged ordinary source')
    for m,b in [(33,81),(56,141)]:
        c,C=source('x27')
        K=normal_basis(Source(c,C),m-1,extra=2)
        g=math.gcd(*(I_value(P,C,m-1) for P in K))
        need(g==2**b,'complete divided-source content in the uniform-cover lower bound')
    print('eight complete scalar-congruence image controls and two covering contents',flush=True)


def selected_cycle():
    c,C=source('x4098');m=4;full=normal_basis(Source(c,C),m)
    need(c[:6]==[2**j for j in range(6)] and C==4099,'ordinary prefix is unchanged')
    need(all(sum(point(A)[j]*3**j for j in range(3))==0 for A in full),'whole point image vanishes at the negative cycle root')
    need(math.gcd(*(I_value(A,C,m) for A in full))==3*2**12,'entire ordinary selected-value image')
    best=None;primitive=None
    for a,b,c0,d in itertools.product(range(-2,3),range(-3,4),range(-2,3),range(-6,7)):
        A=[[-a,-b,0,0],[a-c0,b-2*a-d,-2*b,0],[c0,d-2*c0,-2*d,0]]
        price=wnorm(A);v=3*a+2*b-C*(3*c0+2*d)
        if not v or price>Q(50,9):
            continue
        form_check(A,c,4)
        need(I_value(A,C,4)==3*2**12*v,'complete symbolic cycle-factor source formula')
        best=price if best is None else min(best,price)
        if abs(v)==1:
            primitive=price if primitive is None else min(primitive,price)
    need(best==Q(20,9) and primitive==Q(50,9),'exact selected versus primitive minimum within the proved exhaustive box')
    print('ordinary empty-cone control: selected20/9, primitive50/9',flush=True)


def source_kernels():
    for kind,m in [('x4098',4),('x27',12),('two_point',20)]:
        c,C=source(kind);N=2*m-2;c=c[:N];G=[]
        for j,cj in enumerate(c):
            numerator=cj+(C if j==0 else 3*G[-1])
            need(numerator%2==0,'positive source quotient divides integrally')
            G.append(numerator//2)
            need(G[-1]>0 and RHO**j*G[-1]==(C+evaluate(c[:j+1]))/2,'exact positive source quotient coefficients')
        mass=(N*C+sum((N-j)*RHO**j*cj for j,cj in enumerate(c)))/2
        need(evaluate(G)==mass<=N*(C+evaluate(c))/2,'polynomial weighted source-quotient mass identity')
        GF=conv(G,c,N)
        rows=[[v[k-a] if k>=a else 0 for v in (G,GF) for a in range(m-1)] for k in range(m-1,N)]
        K=integer_kernel(rows,2*(m-1));S=[]
        for row in K:
            D0=row[:m-1];D1=row[m-1:]
            B=[x+y for x,y in zip(conv(D0,G,m-1),conv(D1,GF,m-1))]
            P0=[C*(D0[a] if a<m-1 else 0)-2*(B[a] if a<m-1 else 0)+3*(B[a-1] if a else 0) for a in range(m)]
            A=[P0,[x+C*y for x,y in zip(D0,D1)]+[0],D1+[0]]
            form_check(A,c,m);need(I_value(A,C,m)==0,'source-kernel parametrization retains original capture')
            S.append(A)
        full=normal_basis(Source(c,C),m)
        H,U=fmpz_mat([[I_value(A,C,m)] for A in full]).hnf(transform=True)
        actual=[combo(full,[int(U[i,j]) for j in range(len(full))]) for i in range(H.rank(),len(full))]
        need(matrix(S).hnf()==matrix(actual).hnf(),'entire source-quotient kernel equals the ordinary HNF zero kernel')
    print('three complete positive-source kernel reconstructions',flush=True)


def main():
    sys.set_int_max_str_digits(0)
    window_controls()
    critical_squares()
    two_point_pairs()
    odd_images()
    image_indices()
    selected_cycle()
    source_kernels()
    rounding_certificates()
