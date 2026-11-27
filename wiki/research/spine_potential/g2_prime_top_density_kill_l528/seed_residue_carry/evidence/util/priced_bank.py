"""Exact weighted-polygon interface for a literal rank-two bank at source 27.

The full integer coefficient lattice is retained. No odd saturation or
unpriced preimage lift is used. Minima concern original price at a prescribed
precision threshold, not maximum primitive image quality at that price.
"""
from fractions import Fraction as F
from math import gcd, log2 as lg
from flint import fmpz_mat
from .checks import require as need
from .counting import floor_sum
from .words import valuation as v2
from itertools import combinations


def price(c0,c1):
    return 8*abs(3*c0+61*c1)+4*abs(2*c0+61*c1)+27*abs(c1)


def odd_sum(V,m,a,b):
    return floor_sum((V+1)//2,m,2*a,a+b) if V>0 else 0


def polygon_count(H,s,cap=None):
    """c1>0 odd, price<=H, 2^s | (97*c0+1973*c1) != 0."""
    q=1<<s;t=(-1973*pow(97,-1,q))%q
    V=3*H//325
    if cap is not None:V=min(V,cap)
    if V<1:return 0
    cut=min(V,H//271)
    upper=odd_sum(V,32*q,-759-32*t,H)
    lower=odd_sum(cut,32*q,-705-32*t,-H-1)
    lower+=odd_sum(V,16*q,-217-16*t,-H-1)-odd_sum(cut,16*q,-217-16*t,-H-1)
    # All source-zero pairs are (-1973*k,97*k); k positive odd.
    zero_limit=min(H//10519,V//97)
    answer=upper-lower-(zero_limit+1)//2
    need(answer>=0,'nonnegative polygon count')
    return answer


def minimum_price(s):
    hi=1
    while not polygon_count(hi,s):hi*=2
    lo=0
    while hi-lo>1:
        mid=(lo+hi)//2
        if polygon_count(mid,s):hi=mid
        else:lo=mid
    H=hi;lo=0;hi=3*H//325
    while hi-lo>1:
        mid=(lo+hi)//2
        if polygon_count(H,s,mid):hi=mid
        else:lo=mid
    c1=hi;need(c1%2==1,'genuine odd coefficient')
    lower=max((-H-705*c1+31)//32,(-H-217*c1+15)//16)
    upper=(H-759*c1)//32
    q=1<<s;t=(-1973*pow(97,-1,q))%q
    c0=t*c1+q*((lower-t*c1+q-1)//q)
    if 97*c0+1973*c1==0:c0+=q
    need(c0<=upper and price(c0,c1)==H,'minimum recovered')
    need(polygon_count(H-1,s)==0,'global minimum certificate')
    u=97*c0+1973*c1;need(u and u%q==0,'selected nonzero precision class')
    A=-34992*c0-710775*c1;B=-13504*c0-301820*c1
    need(A*28+B==-2048*5*u,'same shifted original source')
    g=gcd(A,B);need(g%2==1,'genuine class has odd full content')
    M=11+v2(u);need(v2(A*28+B)==M,'exact original precision')
    aa=A//g;bb=B//g
    need(gcd(aa,bb)==1,'primitive image')
    need(1971*H>=542*abs(u),'exact dual lower bound for the original price')
    return dict(threshold=s,minimum_price=str(H),coordinates=[str(c0),str(c1)],
                first_failure_scalar=str(u),actual_precision=M,full_odd_content=str(g),
                shifted_image=[str(aa),str(bb)],original_n_image=[str(aa),str(aa+bb)],
                shifted_surplus=M-lg(abs(aa)+abs(bb)),
                original_n_surplus=M-lg(abs(aa)+abs(aa+bb)),
                raw_price_surplus=M-lg(H))


def quality_curve(budgets=(119,151,425,1857,4713,10519)):
    """Independent exhaustive first test of joint price/primitive-image quality."""
    maxH=max(budgets);best={H:None for H in budgets};count=0
    det=962979840
    for c1 in range(1,3*maxH//325+1,2):
        low=max((-maxH-705*c1+31)//32,(-maxH-217*c1+15)//16)
        high=(maxH-759*c1)//32
        for c0 in range(low,high+1):
            u=97*c0+1973*c1
            if not u:continue
            H=price(c0,c1);A=-34992*c0-710775*c1;B=-13504*c0-301820*c1
            g=gcd(A,B);coefficient_gcd=gcd(c0,c1)
            need(det%(g//coefficient_gcd)==0,'primitive coefficient image content divides index')
            M=11+v2(u);qz=F(2**M*g,abs(A)+abs(B));qn=F(2**M*g,abs(A)+abs(A+B))
            need(qz<=28 and qn<=27,'both fixed-source image caps')
            count+=1
            for budget in budgets:
                if H>budget:continue
                old=best[budget]
                if old is None or qn>old['quality']:
                    best[budget]=dict(quality=qn,shifted_quality=qz,price=H,
                        coordinates=[c0,c1],full_content=g,precision=M,
                        original_n_image=[A//g,(A+B)//g])
    rows=[]
    need(count==polygon_count(maxH,0),'joint enumeration equals full polygon count')
    for H in budgets:
        item=best[H];need(item is not None,'nonempty joint optimization')
        rows.append(dict(price_budget=H,**{k:(str(v) if isinstance(v,F) else v)
                                          for k,v in item.items()}))
    return dict(exact_candidates=count,rows=rows)


def verify_interface():
    z=28;A=1;B=0;states=[z];prefixes=[(A,B)]
    for t in range(11):
        if z%2==0:A*=3;B*=3;z=3*z//2
        else:B+=2**t;z=(z+1)//2
        need(A*28+B==2**(t+1)*z,'literal shifted orbit prefix')
        states.append(z);prefixes.append((A,B))
    K=[[-3,2,0,0],[-61,61,0,-27]];rho=[8,4,2,1]
    constraints=[states[6+j:10+j] for j in range(2)]
    need(constraints==[[108,162,243,122],[162,243,122,183]],'actual state kernel')
    need(all(sum(x*y for x,y in zip(k,row))==0 for k in K for row in constraints),
         'earlier evaluations vanish')
    minors=[K[0][i]*K[1][j]-K[0][j]*K[1][i] for i,j in combinations(range(4),2)]
    need(gcd(*minors)==1,'integer kernel basis is saturated')
    image=[[sum(rho[t]*k[t]*prefixes[8+t][j] for t in range(4)) for j in range(2)] for k in K]
    need(image==[[-34992,-13504],[-710775,-301820]],'paid original-prefix image')
    need(fmpz_mat(image).hnf().tolist()==[[2187,358604],[0,440320]],'full row HNF')
    # A positive original-n image, with its complete genuine preimage price.
    c0,c1=-9700,461;u=97*c0+1973*c1
    rawA=-34992*c0-710775*c1;rawB=-13504*c0-301820*c1
    g=gcd(rawA,rawB)
    need((rawA//g,rawB//g)==(75,-52) and g==156735,'explicit odd-local target lift')
    need(c1%2 and v2(u)==0 and 75*27+23==2048,'genuine positive image at source 27')
    need(price(c0,c1)==55163,'lift price is fully charged')
    need(all(a+b>=98 for a in range(1,99,2) for b in range(99-a)
             if (27*a+b)%2048==0),'global positive-quadrant target height')
    return dict(shifted_states=states,full_image=image,
                positive_image=[75,23],shifted_image=[75,-52],
                coordinates=[c0,c1],odd_content=g,price=price(c0,c1),
                original_quality='1024/49',precision=11)


def run():
    checks=0
    for H in range(0,801,17):
        for s in range(8):
            direct=0
            for c1 in range(1,3*H//325+1,2):
                for c0 in range(-H-1,H+1):
                    u=97*c0+1973*c1
                    if price(c0,c1)<=H and u and u%(1<<s)==0:direct+=1
            need(direct==polygon_count(H,s),'independent direct polygon enumeration')
            checks+=1
    rows=[minimum_price(s) for s in (0,1,2,3,4,6,8,12,16,24,32,64,128)]
    # The explicit source-zero line appears as soon as H reaches 10519.
    for H in (10518,10519,10520,31556,31557,31558):
        for s in range(4):
            # Independent row-by-row enumeration, without scanning c0.
            q=1<<s;t=(-1973*pow(97,-1,q))%q;direct=0
            for c1 in range(1,3*H//325+1,2):
                lower=max((-H-705*c1+31)//32,(-H-217*c1+15)//16)
                upper=(H-759*c1)//32
                c0=t*c1+q*((lower-t*c1+q-1)//q)
                for x in range(c0,upper+1,q):
                    if 97*x+1973*c1:direct+=1
            need(direct==polygon_count(H,s),'source-zero removal at exact price boundaries')
            checks+=1
    result=dict(original_shifted_source=28,original_source=27,exact_count_checks=checks,
                 price_lower_bound='price >= (542/1971)*abs(97*c0+1973*c1)',rows=rows,
                 joint_quality=quality_curve(),interface=verify_interface())
    return result
