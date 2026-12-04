"""Exact rational endpoint-independent guard for a first power crossing."""
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
import json

from .log_bounds import ln_bounds
from .floor_windows import require


def farey_neighbors(value,N):
    """Neighbors of a rational value in the Farey tessellation of order N."""
    p0,q0,p1,q1=0,1,1,0
    n,d=value.numerator,value.denominator
    while d:
        a=n//d
        q2=q0+a*q1
        if q2>N:
            break
        p0,q0,p1,q1=p1,q1,p0+a*p1,q2
        n,d=d,n-a*d
    require(d!=0,'input exact denominator must exceed N')
    k=(N-q0)//q1
    a=F(p0+k*p1,q0+k*q1)
    b=F(p1,q1)
    lower,upper=sorted((a,b))
    require(lower.denominator+upper.denominator>N,'neighbor denominator sum')
    require(upper.numerator*lower.denominator-lower.numerator*upper.denominator==1,
            'adjacent unimodular fractions')
    require(lower<value<upper,'strict rational enclosure')
    return lower,upper


def clock_bound(h,J):
    K=h+1
    total=0
    for _ in range(J):
        total+=K
        K=-(-(8*K)//5)
    return total


def main():
    l2,u2=ln_bounds(F(2),N=160)
    l3,u3=ln_bounds(F(3),N=160)
    alpha_lo,alpha_hi=l3/u2,u3/l2
    midpoint=(alpha_lo+alpha_hi)/2
    rows=[]
    Hstar=1<<41
    for hmin,hmax in ((40,128),(128,Hstar)):
        N=clock_bound(hmax,16)
        lower,upper=farey_neighbors(midpoint,N)
        require(lower<alpha_lo<alpha_hi<upper,'certified actual logarithm enclosure')
        delta=upper-alpha_hi
        # At a first 3^T/2^A<1 crossing, q<=T/3.  Then
        # n>=x forces x<=1/(3 delta log(2)).
        cap=1/(3*delta*l2)
        cap_integer=-(-cap.numerator//cap.denominator)
        certified=(1<<hmin)>cap
        rows.append(dict(hmin=hmin,hmax=hmax,J=16,Tmax=N,
                         farey_lower=[lower.numerator,lower.denominator],
                         farey_upper=[upper.numerator,upper.denominator],
                         original_cap_ceiling=cap_integer,
                         binade_lower_exceeds_cap=certified))
        print(rows[-1],flush=True)
    require(all(r['binade_lower_exceeds_cap'] for r in rows),'finite height-range guard')
    boundary_rows=[]
    for hmin,hmax in ((64,256),(256,Hstar)):
        N=clock_bound(hmax,16)
        lower,upper=farey_neighbors(midpoint,N)
        require(lower<alpha_lo<alpha_hi<upper,'boundary logarithm enclosure')
        delta=upper-alpha_hi
        X=1<<hmin
        L=1
        while 3**L<X+2:
            L+=1
        lambda_lower=L*delta*l2
        lambda_upper=16*(F(1,3*X)+F(4,3*(1<<L)))
        require(lambda_lower>lambda_upper,'all endpoint/carry guards on height interval')
        ratio=lambda_lower/lambda_upper
        boundary_rows.append(dict(hmin=hmin,hmax=hmax,J=16,Tmax=N,
                                  min_native_odd_count=L,
                                  farey_lower=[lower.numerator,lower.denominator],
                                  farey_upper=[upper.numerator,upper.denominator],
                                  exclusion_margin_floor=ratio.__floor__(),
                                  exclusion_margin_thousandths=(1000*ratio).__floor__()))
        print('boundary guard',boundary_rows[-1],flush=True)
    # Matveev (2000), Corollary 2.3: n=2, D=1, A_1=1, A_2=2,
    # C_1(2)<=2^32. Thus log|Lambda| > -2^33 (1+log B*).
    Kmat=1<<33
    require(12000*(Hstar+1)<1<<56,'coefficient logarithm base bound')
    require(4000*(Hstar+1)<3*(1<<53),'ordinary logarithm base bound')
    require(F(5*Hstar,16)-5>57*Kmat,'boundary large-height base inequality')
    require(Hstar+1>F(16*Kmat,5),'boundary large-height monotonicity')
    require(F(Hstar,2)>53+57*Kmat,'ordinary large-height base inequality')
    require(Hstar+1>2*(Kmat+1),'ordinary large-height monotonicity')
    r=F(8,5)
    require(sum(r**i for i in range(16))<3073,'rational clock coefficient')
    require(F(3073*10,8)<4000,'clock N(h)<4000(h+1) for h>=7')
    require(3**5<2**8 and 32**16<16*27**16,'native reserve inequalities')
    # Direct small exact check of the Farey separation property.
    for N in (5,10,30,100,1000):
        lower,upper=farey_neighbors(midpoint,N)
        for T in range(1,N+1):
            A=(T*alpha_hi).__ceil__()
            require(F(A,T)>=upper,'all tested upper count slopes outside interval')
    result=dict(log_series_terms=160,rows=rows,boundary_rows=boundary_rows,
                matveev_tail=dict(Hstar=Hstar,Kmat=Kmat,
                                 source='Matveev (2000), Corollary 2.3, printed page 1219'),
                first_crossing_guard='q <= T/3; x <= 1/(3 delta log(2)) if no descent',
                ordinary_consequence='For h>=40, first power crossing within sixteen native blocks pays ordinary descent.',
                boundary_consequence='For h>=64, the first boundary with 3^T<2^A through boundary sixteen is the first descending boundary.')
    (OUT/'power_crossing_guard.json').write_text(json.dumps(result,indent=2)+'\n')
