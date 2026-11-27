"""Exact first tests for endpoint coalescence and the rational packing cone.

Run from the repository root. No verdict uses binary floats or bare asserts.
The Laplace counterexamples include the full omitted ordinary-source tail.
The CDF check is exhaustive for all real t<=20000 and every horizon: once
all retained realizers exceed 20000, monotonicity excludes future entries.
"""
from collections import defaultdict
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Q
from math import comb
import json

from .checks import need
from .laplace import fourth, exp_negative, dec, add, interval, laplace, state


def advance(profile, mult=3, sign=1):
    result={}
    for x,o in profile.items():
        odd=x%2
        y=(mult*x+sign)//2 if odd else x//2
        h=o+odd
        result[y]=max(result.get(y,-1),h)
    return result


def profile(n, cutoff):
    result={m:0 for m in range(1,cutoff+1)}
    for _ in range(n):
        result=advance(result)
    return result


def csum(n,z,cutoff):
    lo=hi=Decimal(0)
    weights={o:fourth(Q(3**o,2**n)) for o in range(n+1)}
    for x,o in profile(n,cutoff).items():
        theta=Q(2**n*x,3**o)
        fl,fh=weights[o]
        if z*theta>=100:
            el,eh=Decimal(0),dec(Q(1,2**100),ROUND_CEILING)
        else:
            el,eh=exp_negative(z*theta)
        with localcontext() as ctx:
            ctx.prec=60
            ctx.rounding=ROUND_FLOOR
            lo+=fl*el
            ctx.rounding=ROUND_CEILING
            hi+=fh*eh
    # max(A union B) <= max(A)+sum(B), fibre by fibre; theta(m)>=m.
    r=1/(1+z)
    tail=dec(Q(3,2)**n*r**(cutoff+1)/(1-r),ROUND_CEILING)
    with localcontext() as ctx:
        ctx.prec=60;ctx.rounding=ROUND_CEILING
        hi+=tail
    return lo,hi


def certify_time_defects():
    alo,ahi=fourth(Q(3,2));blo,bhi=fourth(Q(1,2))
    with localcontext() as ctx:
        ctx.prec=60;ctx.rounding=ROUND_CEILING
        khi=(ahi+bhi)/2
    rows=[]
    for n,K,z in [(16,1,Q(1,100)),(14,48,Q(3,100))]:
        before=csum(n,z,4000);after=csum(n+K,z,4000)
        with localcontext() as ctx:
            ctx.prec=60;ctx.rounding=ROUND_CEILING
            right_hi=khi**K*before[1]
            ctx.rounding=ROUND_FLOOR
            margin=after[0]-right_hi
        need(margin>0,('full coalesced time defect',n,K,z,margin))
        rows.append({'n':n,'K':K,'z':str(z),'after_lower':str(after[0]),
                     'kappaK_before_upper':str(right_hi),'margin_lower':str(margin)})
    print(json.dumps({'full_coalesced_time_defects':rows}),flush=True)


def certify_linear_defects():
    al,ah=fourth(Q(3,2));bl,bh=fourth(Q(1,2))
    # A positive finite subsum alone refutes E<=kappa^n/z.
    low=laplace(50,Q(1,500),4000)[0]
    with localcontext() as ctx:
        ctx.prec=60;ctx.rounding=ROUND_CEILING
        bound=((ah+bh)/2)**50*500
    need(low>bound,('constant-one fair Laplace envelope refuted',low,bound))
    # A literal one-step insertion in front of a 16-step future.
    left=laplace(17,Q(1,100),4000)
    even=laplace(16,Q(1,50),4000)
    odd=laplace(16,Q(1,150),4000)
    with localcontext() as ctx:
        ctx.prec=60;ctx.rounding=ROUND_CEILING
        right=bh*even[1]+ah*odd[1]/3
        ctx.rounding=ROUND_FLOOR
        margin=left[0]-right
    need(margin>0,('full block comparison',margin))
    print(json.dumps({'linear_laplace_certificates':{
        'E50_at_1_over_500_lower':str(low),'kappa50_times_500_upper':str(bound),
        'E17_at_1_over_100_minus_L_E16_lower':str(margin)}}),flush=True)


def certify_hinge():
    n=44;t=Q(187);poly=[Q(0)]*4
    # Compute (Hmax-Hfair)/b^n, a polynomial in c=3^(1/4).
    for x,o in profile(n,187).items():
        theta=Q(2**n*x,3**o)
        if theta<t:
            add(poly,o,t-theta)
    for o in range(n+1):
        h=Q(2**n,3**o);K=int(t//h)
        add(poly,o,-Q(comb(n,o),3**o)*(K*t-h*K*(K+1)/2))
    lo,hi=interval(poly)
    need(lo>0,('coalesced hinge order',lo,hi))
    print(json.dumps({'coalesced_hinge_counterexample':{'n':n,'t':str(t),
                     'normalized_lower':str(lo),'normalized_upper':str(hi),
                     'polynomial':[str(v) for v in poly]}}),flush=True)


def cdf_exhaustive(cutoff=20000):
    # c=4/3, s=log_3(4/3). Suppress 2^(-sn): the assertion is
    # sum_{theta<=t} (4/3)^o <= (7/6)^n t.
    current={m:0 for m in range(1,cutoff+1)}
    n=0;checked=0;max_after_one=Q(0);max_witness=None
    while current:
        current={x:o for x,o in current.items() if 2**n*x<=cutoff*3**o}
        if not current:
            break
        O=max(current.values())
        events=defaultdict(int)
        for x,o in current.items():
            key=x*3**(O-o)
            events[key]+=4**o*3**(O-o)
        cumulative=0
        for key,weight in sorted(events.items()):
            cumulative+=weight
            left=cumulative*3**n;right=7**n*key
            need(left<=right,('rational cumulative cone',n,key,O,left,right))
            checked+=1
            if n>=2 and left*max_after_one.denominator>right*max_after_one.numerator:
                max_after_one=Q(left,right)
                max_witness=[n,str(Q(2**n*key,3**O))]
        current=advance(current);n+=1
        need(n<=1000,'unexpectedly long finite test')
    print(json.dumps({'rational_cdf_exhaustive':{'cutoff':cutoff,
          'empty_at_horizon':n,'breakpoints_checked':checked,
          'max_ratio_for_n_ge_2':str(max_after_one),'max_witness':max_witness}}),flush=True)
    # A generic one-atom profile can satisfy the cumulative cone at time two
    # and violate it at time three. It is NOT a literal positive prefix.
    need(Q(144,147)<1 and Q(1728,1715)>1,'generic cone counterexample')
    need((4*3-5)%9!=0,'the atom must not be called an ordinary Collatz path')
    print(json.dumps({'generic_cone_failure':{'n':2,'x':3,'o':2,
                     'before_ratio':'144/147','after_ratio':'1728/1715',
                     'formal_source':'7/9','scope':'nonliteral profile only'}}),flush=True)


def direct_consistency():
    for sources in [list(range(17,33)),[27,31,703,63728127],
                    [2**H-1 for H in [10,22,55]]]:
        for mult,sign in [(3,1),(3,-1),(5,1)]:
            xs=sources[:];os=[0]*len(xs);p={m:0 for m in sources}
            for n in range(121):
                expect={}
                for x,o in zip(xs,os):expect[x]=max(expect.get(x,-1),o)
                need(p==expect,('coalesced profile versus original trajectories',sources,mult,sign,n))
                p=advance(p,mult,sign)
                for j,x in enumerate(xs):
                    odd=x%2;os[j]+=odd
                    xs[j]=(mult*x+sign)//2 if odd else x//2
    print('literal original-source max recurrence: all three maps, I16, named starts and moving all-odd sources pass',flush=True)


def full_periods(max_n=8):
    previous=[0]
    rows=[]
    for n in range(1,max_n+1):
        q=3**n;qp=q//3
        heights=[]
        for r in range(q):
            h=previous[(2*r)%qp]
            if r%3==2:
                h=max(h,1+previous[((2*r-1)//3)%qp])
            heights.append(h)
        events=defaultdict(int)
        period_mass=0
        for r in range(1,q+1):
            h=heights[r%q]
            weight=4**h*3**(n-h)
            for j in range(3**h):
                key=(r+j*q)*3**(n-h)
                events[key]+=weight
            period_mass+=4**h
        cumulative=0
        for key,weight in sorted(events.items()):
            cumulative+=weight
            need(cumulative*q<=7**n*key,('full-period rational packing',n,key))
        need(period_mass<=7**n,('period mass bound',n,period_mass))
        need(cumulative==q*period_mass,'completed period mass')
        # The signed point measure repeats over t-period 6^n. Its deficit
        # increases by 7^n-period_mass after normalization; this check
        # proves the inequality for every real t>=0 at this fixed n.
        rows.append({'n':n,'realizer_period':6**n,'breakpoints':len(events),
                     'mass_numerator':period_mass,'fair_numerator':7**n})
        previous=heights
    print(json.dumps({'rational_cdf_all_real_t_at_finite_depth':rows}),flush=True)


def controls():
    need(432**7>5*343**7,'minus cycle defeats rational packing at n=21')
    for H in [10,22,55]:
        theta=Q(2**H)-Q(2,3)**H
        ratio=Q(8,7)**H/theta
        need(ratio==Q(4,7)**H/(1-Q(1,3)**H) and ratio<1,
             ('moving all-odd retains its original source price',H))
    # n=1 all-t proof: positive jumps occur only at these points in [0,6].
    c=Q(4,3)
    gaps=[]
    for t in [Q(0),Q(4,3),Q(2),Q(10,3),Q(16,3),Q(6)]:
        odd=int(t/2+Q(1,3))
        even=int(t/6)+int((t+4)/6)
        gap=Q(7,6)*t-c*odd-even
        need(gap>=0,('n=1 exact full-period gap',t,gap))
        gaps.append([str(t),str(gap)])
    print(json.dumps({'controls':{'minus_single_atom_ratio_at_n21':str(Q(432,343)**7/5),
                                 'n1_rational_packing_deficits':gaps}}),flush=True)


def integrated_counterexamples():
    """Exact quartic signs; all potentially contributing sources are included."""
    rows = []
    for n, t, residue, actual_sign in [(16, Q(1245), True, -1),
                                        (50, Q(1500), False, 1)]:
        polynomial = [Q(0)] * 4
        share = Q(1, 3) if residue else Q(-1)
        for o in range(n+1):
            spacing = Q(2**n, 3**o)
            count = int(t // spacing)
            add(polynomial, o, share * Q(comb(n, o), 3**o)
                * (count*t-spacing*count*(count+1)/2))
        for m in range(2 if residue else 1, int(t)+1, 3 if residue else 1):
            o, theta = state(m, n)
            if theta < t:
                add(polynomial, o, actual_sign*(t-theta))
        lower, upper = interval(polynomial)
        need(upper < Q(-6356135, 1000) if residue else lower > 871240922,
             ('integrated domination counterexample', n, t, lower, upper))
        rows.append({'n': n, 't': str(t), 'residue_two': residue,
                     'polynomial': list(map(str, polynomial)),
                     'lower': str(lower), 'upper': str(upper)})
    print(json.dumps({'integrated_counterexamples': rows}), flush=True)


def run():
    direct_consistency()
    integrated_counterexamples()
    certify_linear_defects()
    certify_time_defects()
    certify_hinge()
    cdf_exhaustive()
    full_periods()
    controls()
