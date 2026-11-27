"""Exact degree-preserving original-image projection and paid distortions."""
from fractions import Fraction as F
import math

from util.full_conductor import check, native, normalize, poly_product



def normer(record):
    Q0, Q1 = [[F(x) for x in row] for row in record['quotient_basis']]
    d, source = record['d'], record['source']
    weights = [source*2**j for j in range(d+1)]+[2**j for j in range(d+1)]
    return (lambda u,v: sum(abs(u*x+v*y)*w for x,y,w in zip(Q0,Q1,weights))), Q0, Q1, weights


def distortions(r, s):
    F0,A,B,w = normer(r)
    F1,C,D,_ = normer(s)
    slopes = {F(0)}
    for xs,ys in [(A,B),(C,D)]:
        slopes.update(-y/x for x,y in zip(xs,ys) if x)
    values = [(F0(u,1)/F1(u,1), str(u)) for u in slopes]
    values += [(F0(1,0)/F1(1,0), 'infinity')]
    upper,where = max(values)
    lower,where_low = min(values)
    m,source = r['m'],r['source']
    tau = max(F0(1,F(source,2**m))/source,F0(0,1)/2**m)
    check(tau >= 1 and upper >= lower > 0, 'coercive original-image norms')
    return dict(source=source,map=r['map'],d=r['d'],m=m,
                ordinary_over_normalized_sup=str(upper),maximizer=where,
                normalized_over_ordinary_sup=str(1/lower),reverse_maximizer=where_low,
                all_image_projection_bound=str(tau),tau_bits=math.log2(tau),
                ordinary_mu=r['mu'],normalized_mu=s['mu'])


def project(r,A,B,P):
    source,a,b,d,m=r['source'],*r['map'],r['d'],r['m']
    _,full,_=native(source,a,b,m)
    yy,ff,_=normalize(source,a,b,m)
    ordinary=poly_product(A,full)
    normalized=poly_product(B,ff)
    for k in range(m):
        check(ordinary[k]+normalized[k] == (P[k] if k < len(P) else 0), 'full coupled contact')
        check(normalized[k].denominator == 1, 'integral normalized product')
    alpha=sum(x*2**j for j,x in enumerate(A))+sum(x*2**j for j,x in enumerate(B))
    beta=sum(x*2**j for j,x in enumerate(P))
    value=source*alpha+beta
    check(value and value % (2**m) == 0, 'useful input')
    k=value//(2**m)
    norm,Q0,Q1,weights=normer(r)
    row=[alpha*x+k*y for x,y in zip(Q0,Q1)]
    D=math.lcm(*(x.denominator for x in row))
    check(D%2,'odd degree-transfer clearing')
    out=[int(D*x) for x in row]
    projected_pair=[sum(out[j]*2**j for j in range(d+1)),sum(out[d+1+j]*2**j for j in range(d+1))]
    check(projected_pair == [D*alpha,D*beta], 'unchanged original affine pair')
    g=math.gcd(alpha,beta)
    check(math.gcd(*projected_pair)==D*g, 'complete projection affine content')
    lhs=poly_product(out[:d+1],full)
    check(lhs[:d+1]==list(map(F,out[d+1:])) and all(x==0 for x in lhs[d+1:m]), 'balanced output contact')
    W=source*sum(abs(x)*2**j for j,x in enumerate(A))+source*sum(abs(x)*2**j for j,x in enumerate(B))+sum(abs(x)*2**j for j,x in enumerate(P))
    after=norm(alpha,k)
    tau=max(norm(1,F(source,2**m))/source,norm(0,1)/2**m)
    check(after<=tau*W,'full operator price bound')
    return dict(source=source,map=[a,b],m=m,d=d,input_polynomials=[A,B,P],
                normalized_value=str(source*sum(x*2**j for j,x in enumerate(B))+sum(normalized[j]*2**j for j in range(m))),
                original_pair=list(map(str,[alpha//g,beta//g])),value=str(value//g),
                input_affine_content=str(g),clearing=str(D),output_affine_content=str(D*g),
                output_polynomials=[out[:d+1],out[d+1:]],input_paid_price=str(F(W,g)),
                output_paid_price=str(after/g),price_ratio=str(after/W),tau=str(tau))
