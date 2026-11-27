"""Exact forced-trit frontier and a rigorous bound for every omitted E tail."""
from collections import defaultdict
from fractions import Fraction

from .core import D, N0


def run(depth, limit, packet_cut=0):
    if depth != 24+2*packet_cut:
        raise ValueError('frontier must consume exactly the forced trits')
    moduli=[3**(depth-b) for b in range(depth+1)]
    root=(9**packet_cut*pow(2,N0+2-3*packet_cut,moduli[0])-4)%moduli[0]
    states={(0,root):1}
    mass=Fraction(0)
    price_candidates=[]
    profiles=[]
    root_weight=Fraction(2**(68+6*packet_cut),D**2*9**(2*packet_cut))
    for length in range(limit+1):
        live=defaultdict(int)
        for (b,h),count in states.items():
            slope_cmp=(2**length*D*9**packet_cut
                       -2**(34+3*packet_cut)*3**b)
            if slope_cmp<=0:
                price_candidates.append(dict(length=length,odds=b,
                    residue=h,count=count,comparison=slope_cmp))
            if b==depth:
                mass+=count*root_weight*Fraction(9**b,4**length)
                continue
            # h=1 modulo 3 is an all-E branch and can never pay later.
            if h%3==1:
                continue
            if length==limit:
                live[b,h]+=count
                continue
            live[b,(2*h-1)%moduli[b]]+=count
            if h%3==0:
                live[b+1,(2*h//3)%moduli[b+1]]+=count
        states=live
        if length%5==0 or length==limit:
            profiles.append(dict(length=length,states=len(states),
                                 frontier_mass=float(mass)))
    # After any state with b<depth, the admissible E run before O is
    # either 0,2,4,... or 1,3,5,... . Its total squared multiplier is
    # <= (9/4)/(1-1/16) = 12/5. Repeating bounds every unexpanded tail.
    remainder=sum((count*root_weight*Fraction(9**b,4**limit)
                   *Fraction(12,5)**(depth-b)
                   for (b,h),count in states.items()),Fraction(0))
    out=dict(depth=depth,limit=limit,packet_cut=packet_cut,frontier_mass=str(mass),
             remainder=str(remainder),upper=str(mass+remainder),
             upper_decimal=float(mass+remainder),
             price_candidates=price_candidates,profiles=profiles)
    expected=dict(length=34+3*packet_cut,odds=23+2*packet_cut,
                  residue=1,count=1,comparison=0)
    if packet_cut in (0,1) and limit>=50:
        if price_candidates!=[expected]:
            raise RuntimeError('the claimed unique source return failed')
        if mass+remainder>=Fraction(32,125):
            raise RuntimeError('the claimed conditioned upper bound failed')
    return out
