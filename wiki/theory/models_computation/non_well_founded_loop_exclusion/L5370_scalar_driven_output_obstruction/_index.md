---
name: theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction
desc: "A nonnegative accumulator driven by one positive scalar digit product has constant output under both weak Collatz comparisons."
tags: []
sources: []
id: L5370
statement: |
  Fix f,t>0, k0,k1,c>=0, y1 real, and z1>0. Define Y(1)=y1,
  Z(1)=z1, Y(2n+b)=Y(n)+kb Z(n), and Z(2n+b)=rho_b Z(n),
  where rho_0=f and rho_1=t. Put H(n)=Y(n)+c Z(n).
  If H(2n)>=H(n) and H(2n+1)>=H(3n+2) for every n>=1,
  then H is constant on the positive integers. Consequently a matrix
  certificate under the coefficient conditions of proof Section 6, with
  F=((P,u),(0,f)), T=((Q,v),(0,t)), u,v>=0, and nonnegative output
  r=(ell,c) with ell P=ell Q=ell, cannot have a strict
  dynamic parity. This covers a cyclic permutation P and any permutation Q,
  because the certificate's even row forces ell to be constant on P's cycle.
status: proved
tier: 0
lean: Collatz.L5370.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction/_proof|_proof]]: Alternating-digit comparisons, critical limits, and a scalar projection exclude all positive driven rates.

***

The [proof](_proof.md) treats every positive pair f,t, including unequal
rates, critical rates, and expansion. Two explicit odd integer families
compare alternating digits with almost constant digits. A continuous
mantissa limit handles the case f,t<1. No ternary invertibility or
coefficient bound is imposed.

The matrix consequence projects a phase component with a common
invariant output row onto a scalar accumulator. In the cyclic
permutation case, that output condition follows from the even dynamic
inequality. This closes the corresponding family in the
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|coupled-certificate construction]].
Several driven coordinates, or a phase output without a common
invariant row, remain outside this argument.

## Standing and verification

Author-recorded, tier 0. The proof is analytic and has no computational
premise. Its integer families and growth comparisons are stated
explicitly. No independent review or cycle-exclusion conclusion for
Collatz is asserted. The declaration named in the `lean:` field,
`Collatz.L5370.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). It states the scalar theorem, the matrix projection and
the permutation family, defines the canonical states by the binary
recursion, and replaces the mantissa limit and its Fourier step by the
odd step 3 -> 5, the steps 11 -> 17 and 41 -> 62 when f = 1, and the
second integer family in the limit of long words when f < 1. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.

## Roadmap

The stated scalar-driven class is closed. The remaining construction
needs more than one driven coordinate, a phase action escaping the
common-output projection, or a different interpretation domain.
