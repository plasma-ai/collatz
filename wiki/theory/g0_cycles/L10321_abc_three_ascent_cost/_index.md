---
name: theory/g0_cycles/L10321_abc_three_ascent_cost
desc: The abc conjecture implies that only finitely many three-ascent source-cost instances can violate the stated bound.
tags: []
sources: []
id: L10321
statement: |
  Assume that for every epsilon>0 there is C_epsilon such that
  pairwise coprime positive integers A+B=C satisfy
  C<=C_epsilon*rad(A*B*C)^(1+epsilon).
  For positive integers a,b,c and integers e,f>=2 with b+c>2a, define
  M=2^(b+c+e+f), C0=3^(b+1)*(2^(e-1)-1)+(2^(f-1)-1)*2^(b+e),
  and v0=[-C0*3^(-(a+b+2))]_M in the least positive residue convention.
  Then only finitely many such tuples (a,b,c,e,f) satisfy
  v0^2 < (3/2)^(b+c-2a).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:50:52Z
---

# theory/g0_cycles/L10321_abc_three_ascent_cost

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10321_abc_three_ascent_cost/_proof|_proof]]: A reduced abc triple from the second ascent transition gives uniform exponent slack and a finite exceptional set.

***

**Standing.** Author-recorded conditional proof, tier 0. The
[proof](_proof.md) assumes exactly the abc statement in the antecedent.
No proof of abc, effective cutoff, or check of all exceptional tuples is
claimed. In particular this does not prove
[[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|the unconditional L10318 bound]].

## How to verify

Read the proof, including the common-factor reduction and the uniformity
in both descent exponents. The finite checks in [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] are separate
from the conditional argument and do not discharge its possible exceptions.

## Roadmap

The conditional implication is proved. There is no reverse reduction,
hardness theorem, or inference that an unconditional source argument must
use abc.
