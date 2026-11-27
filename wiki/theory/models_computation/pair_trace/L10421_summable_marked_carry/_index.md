---
name: theory/models_computation/pair_trace/L10421_summable_marked_carry
desc: "The complete marked recurrence has summable carry errors and a vanishing excess over the original weighted variation."
tags: []
sources: []
id: L10421
statement: |
  Use L10419 and L10420 on the actual positive shortcut root tree.
  Put rho=487/500, gamma=99/100, tau_{n,k}=Pr(Bin(n,1/7)>k),
  R_n=rho^n sum_{k<n}tau_{n,k}N(eta_{n,k}), and
  H_n^*=sum_{1<=m<=3*2^n}1/m. Let F^ideal=O_0-B and
  xi_{n,k}=(k+1)sigma_{n,k}-k sigma_{n,k-1}, with sigma_{n,-1}=0.
  Define F_n=rho^{n+1}/(n+1) sum_{k=0}^n
  tau_{n+1,k}N(F^ideal xi_{n,k}).
  Then R_0=0 and R_{n+1}<=rho R_n+F_n+C_n, where the literal
  negative odd-child carry cost obeys
  0<=C_n<=(n+1)gamma^{n+1}H_n^*/2, so sum_n C_n is finite.
  Moreover 0<=R_n-rho^n V_n<=rho^n n log(3)/14
  +(n/2)gamma^n H_n^*, where V_n is the original L7799 variation.
  Boundedness of R_n is therefore equivalent to L7799.
  No first-repeat cutoff or L6000 is needed for these assertions.
status: proved
tier: 0
depends_on: [L10419, L10420, L7778, L7795]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:52:28Z
---

# theory/models_computation/pair_trace/L10421_summable_marked_carry

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10421_summable_marked_carry/_proof|_proof]]: The full marked recurrence has a summable carry error and vanishing excess over weighted variation.

***

The arithmetic carry adapter is proved at the original consumer weights. The parity forcing F_n remains unpaid. This equivalence concerns the marked norm, not an unproved converse from a prescribed source sum.

**Dependency roles.** [[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_index|L10419 supplies the complete primitive and ideal isometry]]; [[theory/models_computation/pair_trace/L10420_negative_marked_coefficients/_index|L10420 bounds the actual negative extended-word coefficients]]; [[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778 supplies the ordinary-source bijection and positive affine carry]]; [[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|L7795 identifies the marked means and harmonic loss]].

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.
