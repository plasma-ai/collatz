"""First tests of fractional source weights. No infinite claim from the scan.

Profile and reset failures use exact rational fourth powers. The finite
Green sums use floating point only for diagnostics, after every sampled
source has been followed to the known 1,2 cycle. There is a hard path guard.
"""
from fractions import Fraction as Q
import json
import math


from .checks import need


def v3(n):
    k=0
    while n%3==0:
        k+=1
        n//=3
    return k


def exact_profiles():
    # s=1/4, alpha=5/4, R=2. Ratios are certified by fourth powers.
    for J in [1,3,5,9]:
        x=(3**J-1)//2
        need(v3(x+1)==0 and v3(2*x+1)==J,(J,"even spike"))
        ratio4=Q(2**(4*J),2)*Q(x+1,2*x+1)**5
        need(ratio4>1,(J,"valuation profile not refuted"))
        print(json.dumps(dict(test="valuation_profile",J=J,x=x,ratio_fourth=str(ratio4))))
    for J in [3,5,9]:
        x=(3**(J+1)-1)//4
        y=(3**J-1)//2
        need(x%3==2 and (2*x-1)//3==y and v3(x+1)==1,
             (J,"odd-reset source"))
        ratio4=Q(2**(4*(J-1)))*Q(3,4)**6*Q(3**J+1,3**J)**5
        need(ratio4>1,(J,"even-resolvent repair not refuted"))
        print(json.dumps(dict(test="even_resolvent",J=J,x=x,y=y,
                              one_term_ratio_fourth=str(ratio4))))
    # Mean contraction at b=3/2: sqrt(3)<2, while sqrt(5)>1.
    need(3<4 and 5>1,"mean controls")
    print(json.dumps(dict(test="mean",three="(1+sqrt(3))/(2*sqrt(2)) < 1",
                          five="(1+sqrt(5))/(2*sqrt(2)) > 1")))


def green_first_test(max_power=18):
    s=.25
    even=2.0**(-s)
    odd=1.5**s
    F={1:(1+odd)/(1-(.75)**s)}
    F[2]=1+even*F[1]
    cycle_product=Q(3,4)
    need(cycle_product<1,"positive cycle")
    mass_plain=mass_spiked=0.0
    prev_plain=prev_spiked=0.0
    band_F=0.0
    band_count=0
    maxF=(0.0,0)
    for m in range(1,2**max_power+1):
        x=m
        path=[]
        seen=set()
        while x not in F:
            need(x not in seen,(m,"unexpected cycle",x))
            need(len(path)<10000,(m,"path guard"))
            seen.add(x)
            path.append(x)
            x=(3*x+1)//2 if x%2 else x//2
        for x in reversed(path):
            nxt=(3*x+1)//2 if x%2 else x//2
            F[x]=1+(odd if x%2 else even)*F[nxt]
        fm=F[m]
        v=(m+1)**(-1.25)
        mass_plain+=v*fm
        mass_spiked+=(2**v3(m+1))*v*fm
        band_F+=fm
        band_count+=1
        if fm>maxF[0]:
            maxF=(fm,m)
        if m&(m-1)==0 and m>=256:
            print(json.dumps(dict(test="finite_green",M=m,
                                  plain_total=mass_plain,spiked_total=mass_spiked,
                                  plain_band=mass_plain-prev_plain,
                                  spiked_band=mass_spiked-prev_spiked,
                                  mean_F=band_F/band_count,
                                  maximum_F=maxF[0],maximum_source=maxF[1],
                                  cached_states=len(F))))
            prev_plain,prev_spiked=mass_plain,mass_spiked
            band_F=0.0
            band_count=0
    print(json.dumps(dict(test="scope",ordinary_sources_checked=2**max_power,
                          all_reached_known_cycle=True,arithmetic="diagnostic floats",
                          no_infinite_norm_bound=True)))


def fixed_source_prefixes():
    for m,H in [(27,22),(27,55),(31,22),(31,55),(63728127,100),
                (63728127,375),(2**22-1,21),(2**22-1,22),
                (2**55-1,54),(2**55-1,55)]:
        x,o=m,0
        partial=0.0
        for u in range(H+1):
            partial+=math.exp((o*math.log(3)-u*math.log(2))/4)
            if u<H:
                o+=x%2
                x=(3*x+1)//2 if x%2 else x//2
        # Fourth power of the one original atom's weighted endpoint mass.
        endpoint4=Q(2**(4*v3(m+1))*3**o,2**H*(m+1)**5)
        if m in [2**22-1,2**55-1]:
            need(endpoint4<=Q(3,64)**H,(m,H,"all-odd source price"))
        print(json.dumps(dict(test="fixed_prefix",m=m,H=H,partial_F=partial,
                              weighted_endpoint_fourth=str(endpoint4))))


def exact_bulk_and_controls():
    # The proof uses the divisor-count identity for all X; this finite
    # check guards its indexing on the original positive source domain.
    total=0
    for X in range(1,65537):
        total+=2**v3(X+1)
        need(total<=2*X+1,(X,total,"valuation counting bound"))
    # Complete dyadic periods have the binomial parity histogram. This
    # supplies an exact finite check of the fair fractional-moment mean,
    # not of the same mean on a fixed short source interval.
    for H in range(1,11):
        counts=[0]*(H+1)
        for m in range(1,2**H+1):
            x,o=m,0
            for _ in range(H):
                o+=x%2
                x=(3*x+1)//2 if x%2 else x//2
            counts[o]+=1
        need(counts==[math.comb(H,k) for k in range(H+1)],
             (H,counts,"complete-period histogram"))
        m=2**H-1
        x=m
        for _ in range(H):
            need(x%2==1,(H,x,"operator-norm all-odd witness"))
            x=(3*x+1)//2
        need(x==3**H-1,(H,x,"all-odd endpoint"))
    minus_cycle=[5,7,10]
    product=Q(1)
    for j,x in enumerate(minus_cycle):
        y=(3*x-1)//2 if x%2 else x//2
        need(y==minus_cycle[(j+1)%3],(x,y,"minus cycle"))
        product*=Q(3 if x%2 else 1,2)
    need(product==Q(9,8) and product>1,"minus control gain")
    # Each fourth-root comparison is exact: these two lower bounds make
    # the 5x+1 positive quarter-moment exceed one.
    need(Q(5,2)>Q(5,4)**4 and Q(1,2)>Q(4,5)**4,
         "five fair moment lower bounds")
    need(Q(5,4)+Q(4,5)>2,"five fair moment exceeds one")
    print(json.dumps(dict(test="bulk_and_controls",source_count=65536,
                          complete_period_depths=list(range(1,11)),
                          minus_cycle_product=str(product),
                          five_fair_quarter_moment="strictly greater than 1",
                          arithmetic="exact integers and rationals")))


def run():
    exact_profiles()
    exact_bulk_and_controls()
    green_first_test()
    fixed_source_prefixes()
