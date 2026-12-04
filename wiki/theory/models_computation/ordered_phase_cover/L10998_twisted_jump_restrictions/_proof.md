---
name: theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_proof

***

## The level polynomial and the one-jump case

Coprimality makes q=Aj mod r a permutation of the residues.
In the twisted polynomial ring Y^r=1/2 put P(Y)=sum_q 2^{-n_q}Y^q.
The coefficients of (Y-1)P are exactly kappa.
Modulo |D|>1, choose sr+vA=1 and Y=(2^s3^v)^{-1}; then
Y^r=1/2, Y^A=1/3, Y-1 is a unit, and C_0=3^{r-1}P(Y).
A cyclic shift of time translates exponents Aj-rP_j by a common integer
and changes P by a unit dyadic multiple of a monomial. It moves the jump
positions but preserves their number. Move a single jump to the seam.
All levels away from the seam are equal; normalizing them to zero gives
a_j=floor((j+1)A/r)-floor(jA/r). For this word,
(Y-1)P=Y^r-1=-1/2, a unit, so gcd(D,C_0)=1.
If |D|=1 this gcd conclusion holds directly.

## Two jumps are incompatible with positive native letters

Move one jump to the seam and write the other at v, 1<=v<r.
Normalize n_q=0 for q<v and n_q=d for q>=v. Both jumps being present
means d differs from 0 and -1. Set t=A-r, so 1<=t<r.
The native letter at rank q is b(q)+n_q-n_{q+t mod r}, where b(q)=1
on a nonwrapping edge and b(q)=2 on a wrapping edge.

If d>=1, the integer interval
[max(0,v-t), min(v,r-t)) is nonempty. An edge there crosses upward
from level zero to d without wrapping and has a=1-d<=0.
If d<=-2, the interval [max(v,r-t), min(r,r+v-t)) is nonempty.
An edge there wraps from level d to zero and has a=2+d<=0.
Both contradict positive native letters. These two cases exhaust d.

## Ordinary narrow band

Suppose h>2, M<=2h+1 in an ordinary primitive cycle. An exponent at least
three gives a successor at most (6h+4)/8<h, impossible. Thus a=1 or 2.
An exponent-one input is at most (2M-1)/3<=(4h+1)/3; an exponent-two input
is at least (4h-1)/3. The possible overlap has width 2/3, less than the
spacing two of distinct odd integers. All exponent-one inputs therefore
precede all exponent-two inputs in original order.
Similarly exponent-one outputs are at least (3h+1)/2 while exponent-two
outputs are at most (6h+4)/4; their possible overlap has width 1/2.
All exponent-two outputs precede all exponent-one outputs. Both branches
are increasing. Thus the original successor is a fixed cyclic shift, its
primitive binary word is mechanical, and gcd(D,C_0)=1.
Here D>0. For r>=2 it cannot equal one: if A>=3 then D=1 would imply
3^r=7 modulo 8, whereas its residues are 1 or 3; if A<=2, 2^A<3^r.
So the profile is not integral. A one-phase ordinary positive cycle solves
(2^a-3)x=1 and is only x=1,a=2. The terminal cycle remains allowed.

## Controls

The narrow ordering uses odd integer spacing. The final exclusion uses
D=2^A-3^r>0, not |D| for arbitrary signed-offset maps. The 3x-1 cycle
(5,7) has mechanical word (1,2) and D=-1 and is preserved.
For multiplier five, the unit-ring identities change and no conclusion
about its native cycles follows. The shared evidence reconstructs all
specified controls and all 32737 positive binary profiles of lengths 2--16.
