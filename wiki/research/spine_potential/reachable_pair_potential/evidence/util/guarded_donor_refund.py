"""A first-tested paid record potential using unbounded, guarded free donors.

For k=v3(4z+1), reverse two even steps from z to 4z and then j odd
steps.  Lift u_j=2^j*(4z+1)/3^j-1 by the least power of 2 reaching 4z.
Every accepted lift, and all its dyadic ancestors, reaches z without
setting a new record.  Hence its auxiliary discount is exactly one.
The rational donor lower bound Rstar(z) is paid for every noncyclic
odd predecessor.  Its values are unbounded; no coercivity is asserted.
"""
from fractions import Fraction as F
from .clipped_records import forest, require, v3
from .free_donor_probe import donors



def guarded_donors(z):
    k=v3(4*z+1)
    lower=F(4,3)
    terms=[]
    oddparts=set()
    for j in range(1,k+1):
        u=(1<<j)*((4*z+1)//(3**j))-1
        m=0
        y=u
        while y<4*z:
            y*=2
            m+=1
        # Actual full chronological word 0^m 1^j 00, not a volume estimate.
        bits=[0]*m+[1]*j+[0,0]
        x=y
        b=0
        o=0
        hit_early=False
        for t,bit in enumerate(bits):
            require((x&1)==bit, 'complete source parity guard')
            if x==z:
                hit_early=True
            if bit:
                b=3*b+(1<<t)
                o+=1
                x=(3*x+1)//2
            else:
                x//=2
            require(x<=y, 'source-conditioned physical interval')
        require(x==z, 'guarded donor has required endpoint')
        require((1<<len(bits))*z==3**o*y+b, 'full affine donor identity')
        if hit_early:
            continue
        require(u not in oddparts, 'different original dyadic source families')
        oddparts.add(u)
        h2=F(3**(2*j),1<<(2*(m+j+2)))
        lower+=F(4,3)*h2
        terms.append({'j':j,'source':y,'oddpart':u,'halvings':m,
                      'odd_count':j,'length':len(bits),'carry':b,
                      'clock_square':str(h2),'physical_maximum':y})
    return lower,terms,k


def completes_at_one(n, limit=20000):
    x=n
    seen=set()
    for t in range(limit):
        if x==1:
            return t
        if x in seen:
            return None
        seen.add(x)
        x=(3*x+1)//2 if x&1 else x//2
    return None


def certificate():
    family=[]
    for k in (6,12,24,46,60,120):
        z=(3**k-1)//4
        lower,terms,kk=guarded_donors(z)
        require(kk==k and len(terms)>=k-1, 'all but at most one first-hit family')
        analytic=F(4,3)+F(k-1,48)*(1-F(1,1<<k))**2
        require(lower>=analytic, 'explicit unbounded donor lower bound')
        if k>=46:
            require(analytic>F(9,4), 'critical budget exceeded by actual free sources')
        x=(2*z-1)//3
        family.append({'valuation':k,'endpoint':z,'odd_predecessor':x,
                       'donor_families':len(terms),'lower':str(lower),
                       'lower_decimal':float(lower),'analytic_lower':str(analytic),
                       'steps_to_one_of_predecessor':completes_at_one(x)})
    powers=[]
    for k in range(3,9):
        exponent=3**(k-1)-2
        z=1<<exponent
        lower,terms,kk=guarded_donors(z)
        require(kk==k, 'arbitrary valuation at a noncyclic power-of-two endpoint')
        require(len(terms)>=k-1, 'guarded power-of-two donor families')
        powers.append({'valuation':k,'power_two_exponent':exponent,
                       'donor_families':len(terms),'lower':str(lower)})
    N=8192
    edges=forest(N)
    incoming=[F(0) for _ in range(N+1)]
    W=[F(1) for _ in range(N+1)]
    lambdas=[F(1) for _ in range(N+1)]
    caps={}
    resets=[]
    for z in range(1,N+1):
        if z%3==2:
            R,terms,k=guarded_donors(z)
            caps[z]=R
            g6=F(2*z-1,2*z)**6
            A=incoming[z]
            W[z]=1+max(F(0),g6*A-R)
            lambdas[z]=max(F(0),g6-R/A) if A else F(0)
            removed=A-(W[z]-1)
            require(removed<=R+(1-g6)*A, 'exact donor plus charged-own-slack budget')
            if lambdas[z]==0:
                resets.append(z)
        if edges[z] and edges[z][0]<=N:
            v,o,m,b=edges[z]
            incoming[v]+=F(3**(2*o),1<<(2*m))*W[z]
    # Compare the explicit donor families against the independently enumerated
    # complete no-record donor census, including its omitted-source enclosure.
    for z in range(2, 129, 3):
        row = donors(z, 262144)
        require(row['below_critical'], 'complete small-endpoint donor enclosure')
        z=row['endpoint']
        require(caps[z]<=F(row['upper']), 'explicit donors inside complete upper enclosure')
    # The same 011 family also defeats the proposed one-valuation induction
    # for this stronger paid recurrence, not just for the constant-cap model.
    qn=F(63)*F(3,2)**2
    qz=F(72)*F(3,2)**2
    comparison_excess=F(141,142)**6*F(81,64)*qn+1-caps[71]-qz
    require(comparison_excess>0, 'one-valuation majorant fails guarded donor recurrence')
    M=1024
    marked={z:{} for z in range(1,M+1)}
    marked_count=0
    for z in range(1,M+1):
        old=marked[z]
        total=sum((h*h*q for h,q in old.values()),F(0))
        require(total==incoming[z], 'complete marked arrival family')
        lam=lambdas[z]
        new={y:(h,q*lam) for y,(h,q) in old.items()}
        new[z]=(F(1),F(1))
        require(sum((h*h*q for h,q in new.values()),F(0))==W[z],
                'source-preserving discount realizes the paid recurrence')
        marked_count+=len(new)
        if edges[z] and edges[z][0]<=M:
            v,o,m,b=edges[z]
            hstep=F(3**o,1<<m)
            for y,(h,q) in new.items():
                require(y not in marked[v], 'one record contribution per source')
                marked[v][y]=(h*hstep,q)
    # An arbitrary-length actual odd-record run misses the high-donor
    # congruences after its first edge. This tests the naive forcing repair.
    avoidance=[]
    for m in (4,8,16,32,64):
        n=(1<<m)-1
        x=n
        for j in range(1,m+1):
            require(x&1, 'actual all-odd prefix')
            x=(3*x+1)//2
            if j>=2:
                R,terms,k=guarded_donors(x)
                require(k==1 and R==F(265,192), 'long guarded runs avoid rich-side class')
        avoidance.append({'odd_run_length':m,'source':n,'endpoint':x,
                          'low_donor_records':m-1})
    rows=[]
    lo=1
    while 2*lo-1<=N:
        z=max(range(lo,2*lo),key=lambda x:W[x]/(x*x))
        rows.append({'interval':[lo,2*lo-1],'max_at':z,
                     'max_W_over_z2':str(W[z]/(z*z)),
                     'decimal':float(W[z]/(z*z))})
        lo*=2
    # Complete fixed-source phase-zero ledger on the actual 27 record chain.
    spine=[]
    n=27
    P=F(1)
    sides=F(0)
    donations=F(0)
    while edges[n] is not None and edges[n][0]<=N:
        z,o,m,b=edges[n]
        kappa2=F(3**(2*o),1<<(2*m))
        g6=F(2*z-1,2*z)**6
        E=incoming[z]-kappa2*W[n]
        require(E>=0,'exact other-source record arrivals')
        Pnext=P*g6*kappa2
        reflected=max(1/Pnext,W[n]/P+(g6*E+1-caps[z])/Pnext)
        require(reflected==W[z]/Pnext,'complete fixed-source reflected budget')
        sides+=g6*E/Pnext
        donations+=(caps[z]-1)/Pnext
        spine.append({'record':z,'W_over_P':str(W[z]/Pnext),
                      'side_total':str(sides),'donor_total':str(donations),
                      'side_total_decimal':float(sides),
                      'donor_total_decimal':float(donations)})
        n,P=z,Pnext
    out={'N':N,'unbounded_guarded_family':family,'noncyclic_power_two_family':powers,
         'marked_coefficients':marked_count,'reset_endpoints':resets,
         'guarded_recurrence_Q1_excess_at_62_71':str(comparison_excess),
         'source_27_reflected_budget':spine,
         'arbitrarily_long_low_donor_runs':avoidance,'shells':rows}
    return out
