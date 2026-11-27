"""First tests of endpoint-coalesced ordered exchange currents.

The domain is every full word at each depth n<=16. Integer interval arithmetic
pays harmonic-series tails. No all-depth bound is inferred.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

BASE = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
spec = importlib.util.spec_from_file_location('projected', BASE / 'projected.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
SCALE = p.SCALE


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def interval_mul(a, lo, hi):
    return (a * lo, a * hi) if a >= 0 else (a * hi, a * lo)


def u_interval(r,q):
    lo=hi=0
    for j in range(1,17):
        den=j*(j*q+r)
        lo += SCALE*r//den
        hi += p.ceildiv(SCALE*r,den)
    # The decreasing summand tail is enclosed by its integrals from 17
    # and 16. Alternating log(1+y) bounds are rational.
    y=Fraction(r,17*q)
    lo += (SCALE*(y-y*y/2)).__floor__()
    y=Fraction(r,16*q)
    hi += (SCALE*(y-y*y/2+y*y*y/3)).__ceil__()
    return lo,hi


def positive_hinge_integral(q,r,s,slope,intercept):
    """2q integral_r^s max(slope*x+intercept,0)/x^3 dx."""
    r,s=Fraction(r),Fraction(s)
    left=slope*r+intercept
    right=slope*s+intercept
    if left<=0 and right<=0:
        return Fraction(0)
    if left<0:
        r=Fraction(-intercept,slope)
    if right<0:
        s=Fraction(-intercept,slope)
    return 2*q*(slope*(1/r-1/s)+Fraction(intercept,2)*(1/r**2-1/s**2))


def states(n):
    layer = [(2, 3, 0, -1)]
    for depth in range(n):
        nxt = []
        for r, q, h, first in layer:
            for bit in (0, 1):
                if bit:
                    qq = 3*q
                    rr = (3*r + 1 + qq*(1-r%2))//2
                else:
                    qq = q
                    rr = (r + q*(r%2))//2
                nxt.append((rr, qq, h+bit, bit if depth == 0 else first))
        layer = nxt
    return layer


def common_conductor_budget(n,fibers):
    """Combine the complete marked difference, including its first boundary,
    on R=3^(n+1) BEFORE taking a positive primitive.
    """
    R=3**(n+1)
    rows=sorted((r*3**(n-h),h,sum(count))
                for h,items in fibers.items() for r,count in items.items())
    abel_l=abel_u=hinge_l=hinge_u=Fraction(0)
    for k in range(n):
        den=(n-k)*comb(n,k)*2**(n-k)
        mass=moment=oddmoment=0
        pos_l=pos_u=hp_l=hp_u=reg_l=reg_u=0
        for j,(r,h,num) in enumerate(rows):
            mu=num*choose(h,k)*(2*h-n-k)
            mass += mu
            moment += mu*r
            oddmoment += mu*(h+1)
            s=rows[j+1][0] if j+1<len(rows) else R
            ulo,uhi=u_interval(r,R)
            rl,ru=interval_mul(-mu,ulo,uhi)
            reg_l += rl
            reg_u += ru
            if mass>0:
                gl=SCALE*R*(s-r)//(r*s)
                gu=p.ceildiv(SCALE*R*(s-r),r*s)+p.ceildiv(2*SCALE*(s-r),R)
                pos_l += mass*gl
                pos_u += mass*gu
            val=positive_hinge_integral(R,r,s,mass,-moment)
            hp_l += (SCALE*val).__floor__()
            hp_u += (SCALE*val).__ceil__()
        if mass != 0 or 2*oddmoment != den:
            raise AssertionError(('common-conductor masses',n,k,mass,oddmoment,den))
        boundary=Fraction(-SCALE*moment,R)
        hpl=hp_l+boundary.__floor__()+reg_l
        hpu=hp_u+boundary.__ceil__()+reg_u
        tail=Fraction(sum(comb(n,j)*6**(n-j) for j in range(k+1,n+1)),7**n)
        abel_l += tail*max(0,Fraction(pos_l,den*SCALE)-p.LOG3[1]/2)
        abel_u += tail*max(0,Fraction(pos_u,den*SCALE)-p.LOG3[0]/2)
        hinge_l += tail*max(0,Fraction(hpl,den*SCALE)-p.LOG3[1]/2)
        hinge_u += tail*max(0,Fraction(hpu,den*SCALE)-p.LOG3[0]/2)
    if n<=16 and abel_u != 0:
        raise AssertionError(('finite common primitive budget',n,str(abel_u)))
    return dict(common_abel=[float(abel_l),float(abel_u)],
                exact_common_abel_upper=str(abel_u),
                common_hinge=[float(hinge_l),float(hinge_u)],
                normalized_common_hinge=[float(Fraction(487,500)**n*hinge_l),
                                         float(Fraction(487,500)**n*hinge_u)])


def run(n):
    fibers = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for r, q, h, bit in states(n):
        fibers[h][r][bit] += 1
    e = [[0, 0] for _ in range(n+1)]
    o = [[0, 0] for _ in range(n+1)]
    cur = []
    positive = []
    hinge_positive = []
    cdf_mixed = []
    for h in range(n+1):
        q = 3**(h+1)
        values = sorted(fibers[h])
        mass = moment = 0
        c_lo = c_hi = pos_lo = pos_hi = 0
        hinge_lo = hinge_hi = regular_lo = regular_hi = 0
        cdf_lo = cdf_hi = 0
        for j, r in enumerate(values):
            ne, no = fibers[h][r]
            flo, fhi = p.phi_interval(r, q, h)
            e[h][0] += ne*flo
            e[h][1] += ne*fhi
            o[h][0] += no*flo
            o[h][1] += no*fhi
            mu = h*ne - (n-h)*no
            mass += mu
            moment += mu*r
            ul,uu=u_interval(r,q)
            rl,ru=interval_mul(-mu,ul,uu)
            regular_lo += rl
            regular_hi += ru
            cdf_lo = min(cdf_lo, mass)
            cdf_hi = max(cdf_hi, mass)
            s = values[j+1] if j+1 < len(values) else q
            integral=positive_hinge_integral(q,r,s,mass,-moment)
            hinge_lo += (SCALE*integral).__floor__()
            hinge_hi += (SCALE*integral).__ceil__()
            if j+1 == len(values):
                continue
            # L(r/q)-L(s/q)=q(1/r-1/s)+U(s/q)-U(r/q).
            # 0 <= U'(x)=sum_{k>=1}(k+x)^(-2) <= 2.
            gap_lo = SCALE*q*(s-r)//(r*s)
            gap_hi = p.ceildiv(SCALE*q*(s-r), r*s) + p.ceildiv(2*SCALE*(s-r), q)
            dl, du = interval_mul(mass, gap_lo, gap_hi)
            c_lo += dl
            c_hi += du
            if mass > 0:
                pos_lo += mass*gap_lo
                pos_hi += mass*gap_hi
        if mass != 0:
            raise AssertionError(('zero current mass', n, h, mass))
        direct_lo = h*e[h][0] - (n-h)*o[h][1]
        direct_hi = h*e[h][1] - (n-h)*o[h][0]
        if max(c_lo, direct_lo) > min(c_hi, direct_hi):
            raise AssertionError(('Abel current mismatch', n, h))
        cur.append([max(c_lo,direct_lo), min(c_hi,direct_hi)])
        positive.append([pos_lo,pos_hi])
        # Q(q)=-sum_r mu(r)*r. The terminal boundary is signed.
        terminal=Fraction(-SCALE*moment,q)
        hinge_positive.append([hinge_lo+terminal.__floor__()+regular_lo,
                               hinge_hi+terminal.__ceil__()+regular_hi])
        if cdf_lo < 0 < cdf_hi:
            cdf_mixed.append(h)
    v_lo = v_hi = budget_lo = budget_hi = second_lo = second_hi = Fraction(0)
    direct_rows = []
    for k in range(n):
        denom = 2*comb(n-1,k)*2**(n-1-k)
        bl = sum(choose(h-1,k)*o[h][0] - choose(h,k)*e[h][1] for h in range(n+1))
        bu = sum(choose(h-1,k)*o[h][1] - choose(h,k)*e[h][0] for h in range(n+1))
        cl = sum((2*choose(h-1,k)+choose(h-1,k-1))*cur[h][0] for h in range(n+1))
        cu = sum((2*choose(h-1,k)+choose(h-1,k-1))*cur[h][1] for h in range(n+1))
        pl = sum((2*choose(h-1,k)+choose(h-1,k-1))*positive[h][0] for h in range(n+1))
        pu = sum((2*choose(h-1,k)+choose(h-1,k-1))*positive[h][1] for h in range(n+1))
        sl = sum((2*choose(h-1,k)+choose(h-1,k-1))*hinge_positive[h][0] for h in range(n+1))
        su = sum((2*choose(h-1,k)+choose(h-1,k-1))*hinge_positive[h][1] for h in range(n+1))
        dl = Fraction(n*bl+cl,n*denom*SCALE)
        du = Fraction(n*bu+cu,n*denom*SCALE)
        # Independent terminal odd-count expression for d_(n,k).
        dl2 = du2 = 0
        for h in range(n+1):
            coef = 2*(k+1)*choose(h,k+1)-(n-k)*choose(h,k)
            term_l,term_u = interval_mul(coef,e[h][0]+o[h][0],e[h][1]+o[h][1])
            dl2 += term_l
            du2 += term_u
        den2 = (n-k)*comb(n,k)*2**(n-k)*SCALE
        dl2,du2 = Fraction(dl2,den2),Fraction(du2,den2)
        if max(dl,dl2)>min(du,du2):
            raise AssertionError(('commutator identity',n,k))
        dl,du=max(dl,dl2),min(du,du2)
        tail=Fraction(sum(comb(n,j)*6**(n-j) for j in range(k+1,n+1)),7**n)
        v_lo += tail*max(0,dl)
        v_hi += tail*max(0,du)
        budget_lo += tail*max(0,Fraction(n*bl+pl,n*denom*SCALE))
        budget_hi += tail*max(0,Fraction(n*bu+pu,n*denom*SCALE))
        second_lo += tail*max(0,Fraction(n*bl+sl,n*denom*SCALE))
        second_hi += tail*max(0,Fraction(n*bu+su,n*denom*SCALE))
        direct_rows.append([float(dl),float(du)])
    result=dict(n=n, distinct_endpoints=sum(map(len,fibers.values())), words=2**n,
                current_cdf_mixed_h=cdf_mixed,V=[float(v_lo),float(v_hi)],
                abel_budget=[float(budget_lo),float(budget_hi)],
                normalized_budget=[float(Fraction(487,500)**n*budget_lo),float(Fraction(487,500)**n*budget_hi)],
                hinge_budget=[float(second_lo),float(second_hi)],
                normalized_hinge=[float(Fraction(487,500)**n*second_lo),float(Fraction(487,500)**n*second_hi)],
                differences=direct_rows)
    if n==16 and not (Fraction(9,20)<budget_lo<=budget_hi<Fraction(53,100)):
        raise AssertionError('positive first primitive witness at16')
    if n==16 and not (Fraction(37,100)<second_lo<=second_hi<Fraction(451,1000)):
        raise AssertionError('positive second primitive witness at16')
    result.update(common_conductor_budget(n,fibers))
    return result


if __name__ == '__main__':
    for n in range(1,17):
        print(json.dumps(run(n)),flush=True)
