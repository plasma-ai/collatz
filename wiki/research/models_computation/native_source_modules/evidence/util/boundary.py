"""Exact bounded-boundary, paid determinant and directional-price checks.

The mathematical argument is ../../boundary_compactness.md. All original
states, odd denominators, entire affine contents and nonzero values are paid.
Floating logarithms display costs only; every predicate uses exact arithmetic.
"""
from fractions import Fraction as F
import math
from flint import fmpq, fmpq_mat

from .checks import require
from .lattices import normalize
from .modules import v2
from .full_conductor import quotient, unit_hankel


def check(ok, label):
    require(label, ok)


def mat(rows):
    return fmpq_mat([[fmpq(z.numerator,z.denominator) for z in row] for row in rows])

def det(rows):
    return F(str(mat(rows).det()))

def log2(q):
    q=F(q)
    return math.log2(abs(q.numerator))-math.log2(q.denominator) if q else None

def compact_case(source,a,b,n,ceiling=False):
    m=2*n-1
    if ceiling:
        xs=[source]
        ff=[]
        for j in range(m):
            e=xs[-1]%2
            ff.append(F(e,3**(j+1)))
            xs.append((3*xs[-1]+e)//2)
        odds=list(range(m+1))
        yy=[F(x,3**j) for j,x in enumerate(xs)]
    else:
        yy,ff,odds=normalize(source,a,b,m)
    xs=[int(y*a**o) for y,o in zip(yy,odds)]
    tt=[2**j*y for j,y in enumerate(yy)]
    gg=[2**j*f for j,f in enumerate(ff)]
    ss=[t-source for t in tt]
    check(all(tt[j+1]-tt[j]==gg[j] for j in range(m)),'complete differences')
    check(all(tt[j+1]/tt[j]==1+F(b*(xs[j]%2),a*xs[j]) for j in range(m)),'source product')
    H=[[tt[i+j+1] for j in range(n)] for i in range(n)]
    low=[[gg[i+j] for j in range(n)] for i in range(1,n)]
    A=det([[F(1)]*n]+low)
    B=det([[ss[j+1] for j in range(n)]]+low)
    value=det(H)
    check(value==source*A+B,'affine determinant and full endpoint')
    D=math.lcm(A.denominator,B.denominator)
    check(D%2==1,'actual odd clearing')
    ai,bi=int(D*A),int(D*B)
    content=math.gcd(ai,bi)
    floor=(n-1)**2
    check(ai%(2**floor)==bi%(2**floor)==0,'compulsory primitive content')
    S0=sum(abs(g) for g in gg)
    S1=sum(abs(g) for g in gg[1:])
    # Rank <= k of the part with anti-diagonal indices <= k.
    bounds=[]
    for k in range(n):
        epsilon=sum(abs(g) for g in gg[k+1:])
        bound2=F(n)*(source+S0)**2*S1**(2*k)*epsilon**(2*(n-1-k))
        bounds.append((bound2,k,epsilon))
    bound2,k,epsilon=min(bounds)
    real_bill=source*abs(A)+abs(B)
    check(real_bill**2<=bound2,'compact finite-section singular-value bound')
    # The determinant has n^2 dyadic scaling; use its exact valuation instead.
    unit=bool(value) and v2(value.numerator)==n*n
    result=dict(source=source,map=[a,b],ceiling=ceiling,n=n,m=m,A=str(A),B=str(B),
        D=str(D),content=str(content),value=str(value),unit=unit,
        compact_bound_square=str(bound2),selected_rank=k,tail=str(epsilon),
        t_last=str(tt[-1]),tail_mass=str(S0),raw_real_bill=str(real_bill),
        raw_quadratic_discount_bits=(log2(bound2)/2-n*n if bound2 else None),
        clearing_bits=log2(D),distinct=len(set(xs))==len(xs))
    if content and value:
        pa,pb=ai//content,bi//content
        pv=source*pa+pb
        K=v2(pv)
        paid=source*abs(pa)+abs(pb)
        check(math.gcd(pa,pb)==1,'entire affine gcd')
        check(paid>=2**K,'fully paid primitive floor')
        check((D*D)*bound2>=content*content*(2**(2*K)), 'fully paid compact bound does not exclude valid source')
        result.update(primitive_pair=[str(pa),str(pb)],primitive_value=str(pv),
            K=K,paid=str(paid),paid_excess_bits=log2(paid)-K,
            compact_paid_excess_bits=log2(bound2)/2+log2(D)-log2(content)-K)
    return result

def direction_case(source,d,normalized):
    r=quotient(source,3,1,d,normalized)
    q0,q1=[[F(x) for x in row] for row in r['quotient_basis']]
    weights=[source*2**j for j in range(d+1)]+[2**j for j in range(d+1)]
    value=lambda u: sum(w*abs(u*a+b) for a,b,w in zip(q0,q1,weights))
    breaks=sorted({-b/a for a,b in zip(q0,q1) if a})
    relaxed,u=min((value(u),u) for u in breaks)
    # The odd nearest neighbours certify v=1 minimum by convexity.
    cand={int(2*((x-1)//2)+1)+delta for x in breaks for delta in (0,2)}
    one_value,one_u=min((value(u),u) for u in cand)
    F0=sum(w*abs(x) for x,w in zip(q0,weights))
    mu=F(r['mu'])
    check(relaxed>=2**(2*d),'continuous useful floor')
    check(mu<=one_value<=relaxed+F0,'odd rounding paid by zero-direction norm')
    actual=list(q0)
    # Same-source zero line with full contact, head 1, value 0.
    check(sum(actual[j]*2**j for j in range(d+1))==1,'balanced zero head')
    check(source+sum(actual[d+1+j]*2**j for j in range(d+1))==0,'balanced source-zero value')
    return dict(source=source,d=d,normalized=normalized,mu=str(mu),
        odd_images=[r['u'],r['v']],relaxed=str(relaxed),relaxed_u=str(u),
        v1_minimum=str(one_value),v1_u=one_u,zero_price=str(F0),
        excess=r['excess'],relaxed_excess=log2(relaxed)-2*d,
        zero_relative_bits=log2(F0)-2*d,
        clearing=r['clearing'],primitive_pair=r['original_pair'])


def run():
    compact=[]
    for source in (27,871,63728127):
        for n in range(1,33):
            compact.append(compact_case(source,3,1,n))
    for source,a,b in ((5,3,-1),(17,3,-1),(13,5,1),(17,5,1)):
        for n in range(1,13):
            compact.append(compact_case(source,a,b,n))
    ceiling=[compact_case(1,3,1,n,True) for n in range(1,33)]
    for r in ceiling:
        check(F(r['t_last']) < 2,'one fixed ceiling source bounded boundary')
    directions=[]
    for source in (27,871,63728127):
        yy,_,oo=normalize(source,3,1,64)
        xs=[int(y*3**o) for y,o in zip(yy,oo)]
        for d in (2,4,8,12,16,24,32):
            if unit_hankel(xs,d):
                for norm in (False,True):
                    directions.append(direction_case(source,d,norm))
    check(5**40 < 2**55*3**24 and 3**24 < 2**39 and
          3**40 < 2**79, 'ternary reciprocal counting certificates')
    check(64**40 < 2*63**40, 'reciprocal constant K below 512')
    check((len(compact),len(ceiling),len(directions)) == (144,32,22),
          'complete boundary and directional domains')
    nonzero=[r for r in compact if r.get('paid')]
    apparent=[r for r in nonzero if F(r['compact_bound_square']) < 2**(2*r['n']**2)]
    check((len(nonzero),len(apparent)) == (110,101),
          'nonzero rows and unpaid apparent discounts')
    check([r['n'] for r in ceiling if r['unit']] ==
          [2,3,4,6,7,10,11,13,22,23,25,28,30],
          'fixed positive ceiling-source unit-order control')
    pin=next(r for r in compact if r['source']==27 and r['n']==32)
    bound2=F(pin['compact_bound_square'])
    D,c,K=int(pin['D']),int(pin['content']),pin['K']
    check(pin['unit'] and K==62 and pin['selected_rank']==12,
          'complete source 27 order 32 fixture')
    check(bound2 < 2**(2*(32**2-981)),
          'unpaid compact bound saves more than 981 bits')
    paid2=D*D*bound2/(c*c*2**(2*K))
    check(2**472 < paid2 < 2**474,
          'complete compact bound instead spends between 236 and 237 bits')
    price=F(int(pin['paid']),2**K)
    check(2**91 < price < 2**92,
          'actual primitive scalar price still spends between 91 and 92 bits')
    print('Bounded-boundary tests: 144 native/control determinants, 32 ceiling '
          'controls and 22 useful-direction norms pass.',flush=True)
    return dict(boundary_compactness=compact, boundary_ceiling=ceiling,
                boundary_directions=directions)
