#!/usr/bin/env python3
"""Exact fixed-length startup, with a depth-22 initial word family (Section 8).

Analytic inputs: Sections 6 and 8, and the separately certified depth-22
initial mass >= 89/50.  The depth-22
word family has total valuation at most 60.  Its central-degree rejection
is bounded conditionally, at cost at most 2^22 times a shifted tail.
"""

from bisect import bisect_right
from fractions import Fraction as F

from util import certify_continuous_reference_entropy as entropy
from util.startup_helpers import (
    ceil_div, width, sqrt_upper, physical_tail, E_SCALE)
from util.require import require

D = 385000
P = 33*D//4
Q = P+D
J = 320
H = 1 << 30
GROWTH = F(11,10)
SEED_DEPTH = 22
SEED_MASS = F(89,50)


def check_seed_mass_output(path):
    """Cross-check the independently replayable depth-22 word certificate."""
    lines=path.read_text().splitlines()
    require(lines[0]=='PASS: exact depth-22 joint mass is greater than 89/50.')
    require(lines[1]==('max_total=60 cutoff=3/4 residue=27758094806'))
    fields=dict(item.split('=') for item in lines[2].split())
    num,den=int(fields['numerator']),int(fields['denominator'])
    require(num==580942593925936926324790140478170)
    require(den==1<<108)
    require(F(num,den)>SEED_MASS)
    require(lines[4]=='positive=887246 visited=31390892')
    raw=dict(item.split('=') for item in lines[3].split())
    require(F(int(raw['raw_numerator']),int(raw['raw_denominator']))<3)


def build_tail(xs,ps):
    tail=[0]*(len(xs)+1)
    tail[-1]=ceil_div((1<<96)*E_SCALE,(H-1)**6)
    for i in range(len(xs)-1,-1,-1):
        end=xs[i+1] if i+1<len(xs) else H
        tail[i]=tail[i+1]+ceil_div(2*(end-xs[i])*E_SCALE,ps[i])
    return tail


def information_tail(m,xs,ps,tail):
    if m+1>=H:
        return F(ceil_div((1<<96)*E_SCALE,m**6),E_SCALE)
    i=bisect_right(xs,m+1)-1
    end=xs[i+1] if i+1<len(xs) else H
    return F(tail[i+1]+ceil_div(2*(end-m-1)*E_SCALE,ps[i]),E_SCALE)


def certify(xs,ps):
    require(4*P==33*D and (D,P,Q)==(385000,3176250,3561250))
    # Uniform W(delta)<=delta/25.  On delta in [2^j D,2^(j+1)D),
    # ceil(log2 delta)<=20+j and (20+j)/2^j<=20.
    require(D<2**19 and 16*20*F(51,2)**2<D)
    require(D*(F(1,25)-F(2,51))>1)
    require(F(1,2)<F(3,2)-F(1,25))
    require(width(P)<34000)
    require(F(83,200)*P-width(P)-D-1>8)
    require(F(11,10)-F(83,200)+F(1,25)<F(3,4))
    require(F(3,4)*D+2<D)

    tail=build_tail(xs,ps)
    delta,S,V=D,P,width(P)
    mix=physical=F(0)
    least_gap=None
    for j in range(J):
        nd=delta+ceil_div(delta,10)
        gap=F(83,200)*S-V-F(317,200)*(delta+nd)
        require(gap>8,(j,gap))
        least_gap=gap if least_gap is None else min(gap,least_gap)
        hist=F(97,128)*(2*V+1)
        mix+=sqrt_upper(hist*information_tail(delta,xs,ps,tail))
        physical+=sqrt_upper(hist*physical_tail(delta))
        S+=delta
        V+=width(delta)
        delta=nd

    # The late envelope of Section 8.3.
    require(S>=F(999,100)*delta)
    require((F(999,100)+1)*D>=F(999,100)*(GROWTH*D+1))
    require(V<=F(delta,10))
    require(GROWTH**7<2 and GROWTH**8>2)
    require(F(22,21)**2<GROWTH)
    require(D+10<750**2)
    require(21+F(J,7)<F(J,4))
    require(width(P)**2<2500**2*J)
    require(GROWTH**J>J)
    require(F(97,128)*(2*34001+1)<2**16)
    require((10*34001)**2*J<D**2*GROWTH**J)
    require(F(J+1,J)<GROWTH)
    late_gap=F(83,200)*F(999,100)-F(1,10) \
             -F(317,200)*(1+GROWTH+F(1,D))
    require(late_gap*D>8)

    # H_j <=2^16 sqrt(j) (11/10)^(j/2).
    # With E(m)<=2^96 m^-6, the late mixing coefficient is at most two.
    require(D**6>2**110)
    require(D**19>2**340)
    require(F(40,21)>F(19,10))
    require(F(J+1,J)<F(4,5)**4*GROWTH**11)
    require(F(J+1,J)**5<F(19,20)**20*GROWTH**14)
    require(J<2**12 and J==8*40)
    late=F(5,2**106)+F(20,2**33)
    require(late<F(1,2**28))
    total=mix+physical+late
    require(total<F(13,10),total)

    # In each selected depth-22 cylinder, 22<=A<=60, so |A-44|<=22.
    # The remaining P-22 gaps are independent.  Their rejection tail
    # is at most 2 exp[-(W(P)-22)^2/(12(P-22))] <=2^-40.
    # The normalized raw mass of the selected words is <=rho_22<=2^22.
    shift=width(P)-SEED_DEPTH
    require(shift>0 and SEED_DEPTH==22)
    require(F(shift,6*(P-SEED_DEPTH))<F(1,10))
    require(F(shift**2,12*(P-SEED_DEPTH))>=41*F(7,10))
    initial_mass=SEED_MASS-F(1,2**18)
    require(initial_mass>F(4,3)**2)
    require(F(4,3)-F(13,10)==F(1,30)>F(31,1000))
    # All lifts of one depth-Q cylinder therefore have root mass >.031.
    require(F(317,200)*Q+20<2**23)
    return mix,physical,late,total,least_gap,initial_mass
