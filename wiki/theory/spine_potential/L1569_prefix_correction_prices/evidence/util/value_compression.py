"""Whole-value congruence compression with the original source retained."""

from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json
import random
import sys

import prefix_compression as pc

b, c = pc.b, pc.c


def norm(v):
    return sum(x*x for x in v)


def reduced_basis(residue, modulus):
    u, v = [modulus, 0], [residue, 1]
    for _ in range(10000):
        if norm(v) < norm(u):
            u, v = v, u
        dot = sum(x*y for x,y in zip(u,v))
        n = norm(u)
        quotient = (2*dot+n)//(2*n)
        if quotient == 0:
            pc.check(abs(u[0]*v[1]-u[1]*v[0]) == modulus,
                     "arithmetic compression keeps the full lattice determinant")
            pc.check(all((a-residue*den) % modulus == 0 for a,den in [u,v]),
                     "each arithmetic correction keeps full congruence")
            return [u,v]
        v = [x-quotient*y for x,y in zip(v,u)]
    raise RuntimeError("Gauss reduction exceeded its finite iteration bound")


def eval_mod(poly, numerator, denominator, modulus):
    x = numerator*pow(denominator,-1,modulus) % modulus
    z = 0
    for a in reversed(poly):
        z = (z*x+a) % modulus
    return z


def run():
    records=[]
    rng=random.Random(103)
    for t in [2,4,8,16]:
        N=11*t
        patterns={
            'random':[rng.choice([-1,1]) for _ in range(N)],
            'dense_flip':[-b.rs(j) for j in range(N)],
            'single_final':[b.rs(j) if j<N-1 else -b.rs(j) for j in range(N)],
            'negative_fixed': [1]*N,
            'ceil_3_2_source1':[2*x-1 for x in pc.ceil_digits(3,2,1,N)],
        }
        for label,actual in patterns.items():
            E=[s-b.rs(j) for j,s in enumerate(actual)]
            for p,q in [(3,2),(9,8),(243,128),(2187,2048)]:
                beta=F(q,p); W=beta**t; modulus=q**N
                residue=eval_mod(E,q,p,modulus)
                basis=reduced_basis(residue,modulus)
                digits=[(s+1)//2 for s in actual]
                y=(-1 if label=='negative_fixed' else
                   1 if label=='ceil_3_2_source1' and p==3 else c.source(p,q,digits))
                fixed_residue=(-p*(2*y+1)*pow(p-q,-1,modulus)
                               -eval_mod([b.rs(j) for j in range(N)],q,p,modulus)) % modulus
                pc.check(fixed_residue==residue,
                         'evaluated defect residue is determined by the integer source alone')
                states=c.trajectory(p,q,digits,y)
                if label=='negative_fixed':
                    pc.check(all(z==-1 for z in states),'negative fixed control retained')
                transport=c.Aiter(beta,t.bit_length()-1)
                base=c.matmul([[p*(2*y+1),p-q,0]],transport)[0]
                kept=[[c.val(poly,W) for poly in row] for row in pc.P]
                nonzero=[]
                for a,den in basis:
                    h=[den*x for x in base];h[0]+=(p-q)*a
                    det=c.det([h]+kept)
                    integer=det*p**(7*t-1)
                    pc.check(integer.denominator==1,'whole-value correction full odd denominator')
                    if integer:
                        pc.check(c.v2(integer)>=N*c.v2(q),'whole-value correction full contact')
                        nonzero.append((abs(a)+abs(den),integer))
                    H=abs(a)+abs(den)
                    bound=320*(abs(y)+1)*H*p**(7*t)
                    pc.check(abs(integer)<=bound,'whole-value correction complete real price')
                    if integer:
                        pc.check(q**N<=bound,'useful correction pays divisibility')
                pc.check(bool(nonzero),'some lattice basis correction gives a nonzero fixed minor')
                H,integer=min(nonzero,key=lambda z:z[0])
                # q^N < p^(14t): even a square-root-height sufficient estimate loses.
                pc.check(q**N < p**(14*t),'square-root baseline cannot make the exponential comparison')
                records.append(dict(p=p,q=q,t=t,label=label,source_bits=abs(y).bit_length(),
                                    modulus_bits=modulus.bit_length(),useful_height_bits=H.bit_length(),
                                    zero_minors=2-len(nonzero),
                                    shorter_than_sqrt=(H<isqrt(modulus)),
                                    fixed_source_free_margin=(q**N > H*p**(7*t)),
                                    v2=c.v2(integer)))
    nonadmissible=[]
    for p,q in [(9,8),(243,128),(2187,2048)]:
        y=1
        pc.check(all((p*y+(p-q)*digit)%q for digit in [0,1]),
                 'positive control fails the very first allowed binary step')
        for t in [2,4,8,16]:
            N=11*t; modulus=q**N; beta=F(q,p); W=beta**t
            residue=(-p*(2*y+1)*pow(p-q,-1,modulus)
                     -eval_mod([b.rs(j) for j in range(N)],q,p,modulus))%modulus
            lattice=reduced_basis(residue,modulus)
            transport=c.Aiter(beta,t.bit_length()-1)
            base=c.matmul([[p*(2*y+1),p-q,0]],transport)[0]
            kept=[[c.val(poly,W) for poly in row] for row in pc.P]
            nonzero=[]
            for a,den in lattice:
                h=[den*x for x in base];h[0]+=(p-q)*a
                integer=c.det([h]+kept)*p**(7*t-1)
                pc.check(integer.denominator==1,'unconditional source lattice is integral')
                if integer:
                    H=abs(a)+abs(den)
                    pc.check(c.v2(integer)>=N*c.v2(q),'contact without any admissible orbit')
                    pc.check(q**N<=320*(abs(y)+1)*H*p**(7*t),
                             'the height bill also holds without an admissible orbit')
                    nonzero.append(H)
            pc.check(bool(nonzero),'nonadmissible positive source has a useful lattice row')
            nonadmissible.append(dict(p=p,q=q,t=t,y=y,useful_height_bits=min(nonzero).bit_length()))
    return dict(checks=pc.CHECKS,imported_checks=c.CHECKS,records=records,
                nonadmissible_sources=nonadmissible)


if __name__=='__main__':
    result=run()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(checks=result['checks'],imported_checks=result['imported_checks'],
                         cases=len(result['records']),
                         source_free_margins=sum(r['fixed_source_free_margin'] for r in result['records']),
                         zero_minors=sum(r['zero_minors'] for r in result['records']))))
