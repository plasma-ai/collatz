---
name: theory/models_computation/pair_trace/L10422_coalesced_forcing_transport
desc: "Coalesced source currents have exact pole comparison and one- and two-step recurrences with summable carry errors."
tags: []
sources: []
id: L10422
statement: |
  On the actual positive shortcut root tree let s=1/4, b=2^{-s},
  c=3^s, kappa=b(1+c)/2, p=(c-1)/(c+1),
  sigma_n^p(w)=c^{h(w)}/(1+c)^n and sigma_n^0(w)=2^{-n}.
  Put zeta_n=sigma_n^p-sigma_n^0, Q_n=kappa^n N(zeta_n),
  J=(E+O)/2, F=(O-E)/2, J_p=J+pF, and
  S_n=sum_{m=2 mod 3,1<=m<3*2^n}lambda_n(m)^{5/4}/x_n(m).
  With H_n^* and ell_n as in L10421,
  0<=3S_n-Q_n<=kappa^n(1+3H_n^*) tends to zero.
  Define Phi_n=p kappa^{n+1}N(F sigma_n^p) and
  B_n=kappa^{n+2}N((J_p^2-J^2)sigma_n^p).
  Then Q_{n+1}<=kappa Q_n+Phi_n+kappa^{n+1}ell_n/2 and
  Q_{n+2}<=kappa^2 Q_n+B_n+kappa^{n+2}(ell_n+ell_{n+1})/2.
  Both displayed error sequences are summable.
  A uniform bound on either Phi_n or B_n bounds Q_n and S_n.
status: proved
tier: 0
depends_on: [L10419, L10421, L7778, L7795]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T15:43:20Z
---

# theory/models_computation/pair_trace/L10422_coalesced_forcing_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_proof|_proof]]: Exact source pole comparison and complete one- and two-step forcing recurrences.

***

The implication from bounded source sums to L529 follows from [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|the elementary integer consumer]] without L6000. The transport identities do not settle the forcing bound; [[theory/models_computation/pair_trace/L10428_block_source_bound_equivalence/_index|the block/source equivalence]] identifies its precise boundedness obligation. An older liminf-only consumer remains L6000-qualified.

**Dependency roles.** [[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_index|L10419 supplies the fair transport law]]; [[theory/models_computation/pair_trace/L10421_summable_marked_carry/_index|L10421 bounds the fair harmonic carry unconditionally]]; [[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778 identifies the exact positive source pole sum]]; [[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|L7795 supplies the finite mark mixture and logarithmic boundary]].

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.
