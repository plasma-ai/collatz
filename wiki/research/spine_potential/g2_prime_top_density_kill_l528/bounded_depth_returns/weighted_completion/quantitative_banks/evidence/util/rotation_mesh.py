"""Exact first test of the cofinal-bounded-span minimal-shadow repair.

An 84-periodic pd mask from one fixed coin chunk has a pd time at offset 1.
Its 600 rotation phases form a net with multiplicative mesh below 101/100.
This is a formal availability check, not an original-height estimate.
"""
import json
from fractions import Fraction
from pathlib import Path
from formal_selection import need


def run():
    phases=[]
    p=1
    for j in range(600):
        t=84*j+1; q=2**t
        while p<q: p*=3
        phases.append(Fraction(p,q))
    phases.sort()
    ratios=[b/a for a,b in zip(phases,phases[1:])]
    ratios.append(3*phases[0]/phases[-1])
    mesh=max(ratios)
    need(mesh<Fraction(101,100), 'uniform translated rotation mesh')
    # Every arc wider than log_3(101/100) is hit regardless of initial phase.
    return dict(pd_period=84,offset=1,samples=600,span=84*599,
                mesh_numerator_bits=mesh.numerator.bit_length(),
                mesh_denominator_bits=mesh.denominator.bit_length(),
                mesh_approx=float(mesh),exact_upper_ratio='101/100',
                source_or_refinement_price_bound=False)
