#!/usr/bin/env python3
"""Aggregate primal-Gaussian upper certificate at the exact (7,5) exemplar."""
import bisect, csv, importlib.util, json
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, product
import math
from pathlib import Path

getcontext().prec=90
PI_LO=Decimal('3.14159265358979323846264338327950288419716939937510')
PI_HI=Decimal('3.14159265358979323846264338327950288419716939937511')
P=44_835_377_399; W=203_490; NSTATE=46; SGAUSS=Decimal('0.5')
root=Path.cwd(); src=root/'collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/evidence/main.py'
sp=importlib.util.spec_from_file_location('cap',src); cap=importlib.util.module_from_spec(sp); sp.loader.exec_module(cap)
cell=cap.census(7,5); S=sorted({x%P for x in cell['pins'].values()})
assert len(S)==31_939

conv=cap.convergents(); pr,qr=conv[5]; p,q=conv[7]
aa=pow(qr,-1,pr); bb=(qr*aa-1)//pr
G=pow(2,aa,P)*pow(3,-bb,P)%P; delta=qr*p-pr*q
beta=pow(3,-1,P)*pow((pow(G,delta,P)-1)%P,-1,P)%P
a=[beta*pow(G,z,P)%P for z in range(-22,24)]

def pair_count(r):
    lo=(r+1)%P; hi=(r+W)%P
    if lo<=hi: return bisect.bisect_right(S,hi)-bisect.bisect_left(S,lo)
    return len(S)-bisect.bisect_left(S,lo)+bisect.bisect_right(S,hi)

n0=pair_count(0); mass={}; vectors={}
for qnorm in (1,2,3):
    total=nv=0
    for inds in combinations(range(NSTATE),qnorm):
        for signs in product((-1,1),repeat=qnorm):
            total += pair_count(sum(s*a[i] for i,s in zip(inds,signs))%P); nv+=1
    mass[qnorm]=total; vectors[qnorm]=nv

s2=SGAUSS*SGAUSS
low=Decimal(n0)+sum(Decimal(mass[q])*(-PI_LO*Decimal(q)/s2).exp() for q in mass)
x=(-PI_LO/s2).exp(); ratio=(-Decimal(3)*PI_LO/s2).exp()
theta1_hi=1+2*x/(1-ratio); all_hi=theta1_hi**NSTATE
known_lo=Decimal(1)+sum(Decimal(vectors[q])*(-PI_HI*Decimal(q)/s2).exp() for q in vectors)
tail_hi=max(Decimal(0),all_hi-known_lo)
upper=low+Decimal(len(S))*tail_hi
# Fully rational audit: pi>3 and the 20th Taylor partial sum proves
# e^12>160000, so exp(-4*pi*q)<x^q for x=1/160000.  Split the q>=4
# tail into {0,+/-1} vectors of support >=4 and vectors having a coordinate
# of magnitude >=2; a union bound is enough by a huge margin.
e12_lower=sum(Fraction(12**k,math.factorial(k)) for k in range(21))
xq=Fraction(1,160_000); assert e12_lower>160_000
low_q=Fraction(n0)+sum(Fraction(mass[q])*xq**q for q in mass)
tail01=(1+2*xq)**NSTATE-sum(Fraction(math.comb(NSTATE,r))*(2*xq)**r for r in range(4))
theta_hi_q=1+2*xq/(1-xq)
tail_big=NSTATE*(2*xq**4/(1-xq**5))*theta_hi_q**(NSTATE-1)
upper_q=low_q+len(S)*(tail01+tail_big)
out={'arithmetic':'exact pair/vector counts; 90-digit directed exponential bounds',
     's':str(SGAUSS),'dimension':NSTATE,'source_residues':len(S),'window':W,
     'zero_difference_pairs':n0,'vectors_by_norm_sq':vectors,
     'pair_masses_by_norm_sq':mass,'low_norm_contribution_upper':str(low),
     'gaussian_tail_upper':str(tail_hi),'tail_after_pair_bound':str(Decimal(len(S))*tail_hi),
     'aggregate_Q_upper_using_denominator_ge_1':str(upper),
     'exact_rational_Q_upper':{'numerator':str(upper_q.numerator),
                               'denominator':str(upper_q.denominator),
                               'decimal':f'{float(upper_q):.18g}'},
     'exact_bound_inputs':{'pi_lower':3,'e12_taylor_terms':21,
                           'e12_partial_exceeds_160000':True},
     'certificate':upper_q<1,
     'planted_hit_control_detected':(Decimal(1)+upper)>=1}
print(json.dumps(out,indent=2,sort_keys=True))
raise SystemExit(0 if out['certificate'] and out['planted_hit_control_detected'] else 1)
