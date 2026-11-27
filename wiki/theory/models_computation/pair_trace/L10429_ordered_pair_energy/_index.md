---
name: theory/models_computation/pair_trace/L10429_ordered_pair_energy
desc: "The critical cumulative square retains each fixed source diagonal and its terminal boundary, while paying the fair reference."
tags: []
sources: []
id: L10429
statement: |
  For positive shortcut T and s=1/4 put M_n={2,5,...,3*2^n-1},
  x_n(m)=T^n(m), lambda_n=3^{o_n}/2^n with o_n the odd-input count,
  w_n=lambda_n^s, theta_n=x_n/lambda_n, h_n=w_n/theta_n,
  S_n=sum_{m in M_n}h_n(m), t_n=theta_n/(3*2^n),
  kappa=2^{-1/4}(1+3^{1/4})/2, mu_n(m)=3^{o_n/4}/(1+3^{1/4})^n and
  mu_n=sum_{m in M_n}mu_n(m)delta_{t_n(m)}, a measure on (0,1).
  For a measure nu let F_nu(t)=nu((0,t]). Define
  D_n=sum_{m,l in M_n}w_n(m)w_n(l)/max(theta_n(m),theta_n(l))^2,
  E_n=kappa^{2n} integral_0^1 F_mu_n(t)^2 dt/t^3.
  Then E_n=(9/2)D_n-kappa^{2n}/2, and
  D_n=sum_{m,l}h_n(m)h_n(l)exp(-|log theta_n(m)-log theta_n(l)|).
  In particular h_n(m)^2<=D_n<=S_n^2 for m in M_n.
  If H_j=sum_{2^j<=theta_n<2^{j+1}}h_n, then
  (1/2)sum_j H_j^2<=D_n<=5sum_j H_j^2.
  With sigma_n^0=2^{-n}sum_{m in M_n}delta_{t_n(m)}, the actual fair law
  on M_n placed at the points t_n(m), integral_0^1
  (kappa^n F_sigma_n^0)^2 dt/t^3 <=(9/4)kappa^{2n}log(3*2^{n-1})->0.
  Thus the square roots of E_n and the squared norm of
  kappa^n(F_mu_n-F_sigma_n^0) differ by a quantity tending to zero.
status: proved
tier: 0
lean: Collatz.L10429.claim
depends_on: [L10427]
created: 2026-10-28T15:30:00Z
updated: 2026-11-23T16:45:28Z
---

# theory/models_computation/pair_trace/L10429_ordered_pair_energy

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_proof|_proof]]: The critical cumulative square retains each fixed source diagonal and its terminal boundary, while paying the fair reference.

***

The full ordered cumulative square preserves a fixed diagonal. Its fair reference tends to zero explicitly; no conductor normalization or wordwise second moment replaces this energy.

**Dependency role.** [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427 supplies the fixed-finite-set consequence]], following the independently derived kernel identities.

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10429.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
proof imports the orbit vocabulary and lemmas of
[[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427]].
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays at tier 0 and no independent
review is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
