---
name: theory/models_computation/non_well_founded_loop_exclusion/L5371_detector_scalar_clock_obstruction
desc: "A power-of-two detector with one contracting scalar clock has at most two weak Collatz potential values and cannot give a strict parity."
tags: []
sources: []
id: L5371
statement: |
  Let 0<f,t<1, d>0 and b,c,e,h,u,v>=0. Set
  F=((1,0,b),(0,1,c),(0,0,f)), T=((0,d,e),(0,1,h),(0,0,t)).
  For a>0 define X(1)=a and X(2n)=FX(n), X(2n+1)=TX(n), and
  H(n)=(1,u,v)X(n). If H(2n)>=H(n) and H(2n+1)>=H(3n+2)
  for all n>=1, then H is constant on the powers of two and constant
  on their complement. In particular every even step is equality and
  3->5 is equality, so neither whole dynamic parity can be strict.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:30:16Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5371_detector_scalar_clock_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5371_detector_scalar_clock_obstruction/_proof|_proof]]: Boundary rotation and long even tails force the two scalar deficit coefficients to vanish.

***

The [proof](_proof.md) treats an observed source whose odd binary row
has zero diagonal. This is outside the rate-one and common-output
hypotheses used in the preceding constructions. Its weak potential
need not be constant on all integers: the power-of-two detector is a
genuine two-value example.

The restriction to one scalar contracting clock is substantive. A
vector clock or noncontracting remainder needs a separate argument in
the [[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|remaining coupled construction]].

## Standing and verification

Author-recorded, tier 0. The proof uses a continuous limit for the
middle accumulator, exact expressions after the last binary one, and
the actual odd preimages of 5 times powers of four. It has no
computational premise. No independent review or Lean proof is asserted.

## Roadmap

The stated scalar-clock repair cannot give a strict parity. Multiple
clock coordinates or a different binary action remain open.
