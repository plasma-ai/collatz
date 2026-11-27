"""First test of an arithmetic-lattice counterconstruction for all zero-sum tests.

If a primitive positive rational cycle has reduced denominator d and all
numerators congruent to -d modulo M=2**delta-1, with d<=strip23(M), then
all nonzero zero-sum integer combinations have S-norm at least one.
Search only the forced exponent class 1 mod delta. No integer-cycle
height census is asserted to prove anything uniform.
"""
from __future__ import annotations

import math
from fractions import Fraction

from .circuits import cycle, need, norm, strip23


def probe(delta,d,limit):
    M=(1 << delta)-1
    need(math.gcd(d,6*M)==1 and 1<d<=strip23(M),'possible noninteger lattice obstruction')
    settled=set()
    seeds=steps=0
    for start in range(M-d,limit+1,M):
        if start<=d or start%2==0 or math.gcd(start,d)>1 or start in settled:
            continue
        seeds+=1
        path=[]
        indices={}
        n=start
        while n not in settled and n not in indices and n>d:
            indices[n]=len(path)
            path.append(n)
            y=3*n+d
            a=(y&-y).bit_length()-1
            steps+=1
            if a%delta!=1:
                break
            z=(n+d)//(2*M)
            r=(a-1)//delta
            S=((1 << (delta*r))-1)//M
            numerator=3*z+d*S
            need(numerator%(1 << a)==0,'literal projected branch is integral')
            projected=numerator >> a
            n=y >> a
            need((n+d)%M==0 and n%2,'retained branch preserves the exact lattice')
            need(n==2*M*projected-d,'exact conjugacy with the projected partial map')
            need((r==0 and z%2==0 and 2*projected==3*z)
                 or (r>0 and z%2==1 and projected<z),
                 'even growth and strictly contracting retained odd branch')
            if n.bit_length()>256 or len(path)>10000:
                return {'delta':delta,'d':d,'unresolved_start':start,'path_length':len(path)}
        else:
            if n in indices:
                cyc=path[indices[n]:]
                need(len(cyc)>0 and min(cyc)>d,'positive candidate domain')
                return {'delta':delta,'d':d,'counterexample_numerators':cyc,
                        'word':[((3*x+d)&-(3*x+d)).bit_length()-1 for x in cyc]}
        settled.update(path)
    return {'delta':delta,'d':d,'seed_limit':limit,'seeds':seeds,'steps':steps,
            'counterexample':None,'unresolved':False}


def run():
    """Replay the complete finite lattice first test; fail on any unresolved path."""
    # A closed rational control satisfies the literal residue restriction
    # but lies outside the denominator bound needed for norm obstruction.
    numerators = [211, 323, 491, 743, 1121]
    xs, _, _ = cycle([1, 1, 1, 1, 4])
    need(xs == [Fraction(n, 13) for n in numerators], 'literal outside-bound cycle')
    need(all((n+13) % 7 == 0 for n in numerators), 'all phases have the required residue')
    need(math.gcd(13, 6*7) == 1 and 13 > 7, 'the denominator hypothesis fails')
    need(math.gcd(*(n+13 for n in numerators)) == 14, 'specified all-phase gcd')
    need(norm(xs[1]-xs[0]) == Fraction(7, 13), 'a strict pair certificate survives outside the bound')
    rows = []
    for delta in (3, 5, 7):
        M = (1 << delta)-1
        for d in range(5, min(strip23(M), 31)+1, 2):
            if math.gcd(d, 6*M) != 1:
                continue
            row = probe(delta, d, 200000)
            need('counterexample_numerators' not in row, 'no cycle in the stated finite first test')
            need('unresolved_start' not in row, 'no exhausted bounded path')
            rows.append(row)
    need(len(rows) == 20, 'complete stated finite parameter family')
    return rows
