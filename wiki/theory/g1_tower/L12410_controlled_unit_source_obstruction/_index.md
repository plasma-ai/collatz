---
name: theory/g1_tower/L12410_controlled_unit_source_obstruction
desc: One fixed positive integer admits a divergent controlled source with tending pd depths, the literal support and binary orders, finite real mass and integral quotient.
tags: []
sources: []
id: L12410
statement: |
  For every positive C with v2(C)=4, set D_i=i+3 for i>=1,
   u_1=C/16, and recursively choose the least positive residue
   h_i=2^(D_(i+1)+1)-3^D_i u_i mod2^(D_(i+1)+2),
   then u_(i+1)=(3^D_i u_i+h_i)/2^(D_(i+1)+1).
   Each h_i,u_i is a positive odd integer. The trajectory beginning
   at y_1=C and consisting of O(y)=3y/2 repeated D_i times followed
   by E_i(y)=(y+h_i)/2 has stage starts y_i=2^D_i u_i and tends
   to infinity. Define pd for its depth sequence by attainment at
   the present time of max_(j>=0)(3v2(y_(time+j))-2j). Its pd
   offsets in stage i are exactly 0<=r<=floor((2D_i-1)/5), so all
   sufficiently late pd depths tend to infinity.
   Its integral source has c_(k_i)=2^(i-1)h_i, k_i=i(i+7)/2,
   with all other coefficients zero. It satisfies C=-F(2/3) in Z_2,
   F(2/3)<infinity over R, and (C+F)/(2-3z) in Z_>0⟦z⟧.
   Its support and all binary coefficient orders agree with the
   literal O^4 E O^5 E O^6 E ... source, whose h_i are all 1.
   Nevertheless every nonzero primitive aX+b with a,b>=0 has
   v2(aC+b)-log2(a+b)<=log2 C. This is a countermodel only to
   hypotheses omitting exact literal odd units: its even branch
   is generally not Collatz, and no actual-H1 counterexample is claimed.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T11:37:48Z
---

# theory/g1_tower/L12410_controlled_unit_source_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12410_controlled_unit_source_obstruction/_proof|_proof]]: One fixed positive integer admits a divergent controlled source with tending pd depths, the literal support and binary orders, finite real mass and integral quotient.

***

Author-recorded proof, tier 0. No independent review or formal verification is asserted. The complete argument is in [_proof.md](_proof.md).

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the arithmetic exclusion of parity schedules]].



The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/_index|whole-source argument]] explains how this result is used and identifies the unproved actual-H1 supplier. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/_index|shared executable evidence]] states its exact finite domain and reconstructs the original lifts from deterministic inputs. Finite checks confer no independent tier.

## How to verify

Read the statement and proof, then run the shared evidence command from its evidence page. The proof, rather than a success log, warrants the general conclusion. The finite arithmetic and every normalization are checked with explicit failure paths.

## Roadmap

The stated result is complete at author scope. A cofinal original-source supplier for arbitrary actual H1 remains open in the linked argument.
