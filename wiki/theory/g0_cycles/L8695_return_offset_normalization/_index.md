---
name: theory/g0_cycles/L8695_return_offset_normalization
desc: "L8695: The actual R_B offset gives an exact integer-anchor criterion and a 43-unit branch, without preserving full valuations."
id: L8695
statement: >-
  For every nonempty word of returns P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), a>=0, read in temporal order, write its map as (3^ell X+C)/2^e and D=2^e-3^ell. Then C+D=258G for a positive integer G. If D>0, its rational fixed anchor X=C/D is an integer exactly when D divides 43G. If the number of returns is odd, this is also equivalent to integrality of the full physical two-sheet orbit defined in Conventions. On such an integer orbit U_i=(X_i+1)/(3*2^(a_i+1)) are positive odd integers satisfying 2^(a_(i+1)+8) U_(i+1)=3^(a_i+4) U_i+43. The property 43 not dividing U_i is phase invariant and equivalent to v_43(G)=v_43(D)-1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8695_return_offset_normalization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8695_return_offset_normalization/_proof|_proof]]: Offset composition, ordinary integrality, and the exact missing-43 normalization.

***

**Conventions.** The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|canonical maps and actual physical matching]] fix the order, phases, and forcing. The proof is [here](_proof.md). The assertion concerns unit status, not preservation of $v_{43}(U_i)$ when it is positive.


**Standing.** Author-recorded, tier 0; no independent review is claimed.

## How to verify

Read the mathematical argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact arithmetic replay]]. Finite checks do not prove an open universal supplier.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|general actual-source supplier]] and L526 remain open.
