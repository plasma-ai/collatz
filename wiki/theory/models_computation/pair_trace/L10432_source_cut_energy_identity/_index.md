---
name: theory/models_computation/pair_trace/L10432_source_cut_energy_identity
desc: "A fixed original-source cut has an exact quadratic recurrence, with positive fresh-child leakage and a summable fair upper bound."
tags: []
sources: []
id: L10432
statement: |
  Use L10429 and L10430. For a fixed integer M>=2 let mu_n^[M] be
  mu_n restricted to original sources m<=M, without normalization, and
  E_n^[M]=kappa^{2n} integral F_mu_n^[M] F_mu_n dt/t^3 over (0,1).
  Put nu_n^[M]=J_p^2 mu_n^[M]-mu_{n+2}^[M],
  L_n^[M]=kappa^{2n+4} integral F_nu_n^[M] F_mu_{n+2} dt/t^3,
  g_n^[M]=kappa^{2n+4} integral F_{J^2 mu_n^[M]} F_{J^2 mu_n}dt/t^3
  -kappa^4 E_n^[M], and R_n^[M]=sum_{m in M_n,m<=M}R_n(m).
  Then nu_n^[M] is positive and
  E_{n+2}^[M]-E_n^[M]=R_n^[M]+g_n^[M]-L_n^[M].
  For every n, g_n^[M]<=(15/2)kappa^{2n+4} and
  0<=L_n^[M]<=(15/2)kappa^{2n+4}.
  Each m in the cut contributes the lower bound
  E_n^[M]>=(9/2)h_n(m)^2-kappa^{2n}/2.
status: proved
tier: 0
lean: Collatz.L10432.claim
depends_on: [L10429, L10430, L10427]
created: 2026-10-28T15:30:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/models_computation/pair_trace/L10432_source_cut_energy_identity

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_proof|_proof]]: A fixed original-source cut has an exact quadratic recurrence, with positive fresh-child leakage and a summable fair upper bound.

***

The fixed-source boundary is now explicit. Dropping negative leakage is valid for an upper bound; deleting it from the identity is not.

**Dependency roles.** [[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429 supplies the exact pair kernel and retained terminal boundary]]; [[theory/models_computation/pair_trace/L10430_quadratic_block_transport/_index|L10430 defines the complete signed four-suffix rows]].

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10432.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
statement and proof import the Lean modules of L10429 and L10430. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays at tier 0 and no independent
review is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.

- [ ] The statement sums the rows R_n(m) into R_n^[M] and does not define
  them. L10430 defines those rows in its proof, not in its statement. A
  definition of R_n(m) in a statement field, here or on L10430, would close
  this.
