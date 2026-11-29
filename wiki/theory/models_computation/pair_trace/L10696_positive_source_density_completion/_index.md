---
name: theory/models_computation/pair_trace/L10696_positive_source_density_completion
desc: "Positive-source completion preserves the original cut, pays its terminal costs, and gives exact coupled density recursions."
tags: []
sources: []
id: L10696
statement: |
  For shortcut 3x+1 let s=1/4, a=(3/2)^s, b=2^(-s), kappa=(a+b)/2,
  lambda_n(j)=3^o_n(j)/2^n, theta_n(j)=T^n(j)/lambda_n(j), w_n(j)=lambda_n(j)^s.
  Define A_n^(r,q)(z)=sum_(j>=1,j=r modq,theta_n(j)<=z)w_n(j) and
  F_n^(r,q)(z)=sum_(j>=1,j=r modq)w_n(j)/max(z,theta_n(j))^2, for odd q and z>0.
  With e=(2^(-1)r modq,q), o=(2^(-1)(3r+1) mod3q,3q),
  A_(n+1)=b A_n^e(z/2)+a A_n^o(3z/2), and
  F_(n+1)=(b/4)F_n^e(z/2)+(9a/4)F_n^o(3z/2).
  The errors Delta=A-kappa^n z/q and G=z^2(F-2kappa^n/(qz)) obey the same
  signed b,a recursion at these scales. For the root (2,3) and the born
  first sources i<=M in the finite canonical law, W_n=sum_i w_n(i),
  delta_n=W_n kappa^n/2^(n+1), the actual cut energy satisfies
  E_n^[M]=(9/2)sum_i w_n(i)F_n(theta_n(i))-delta_n-epsilon_n,
  where 0<=epsilon_n<=2delta_n. Moreover sup_z A_n(z)/z<=sup_z zF_n(z)
  <=2sup_z A_n(z)/z. A finite uniform bound in either root norm implies L529;
  a bound only at each fixed canonical source's actual centers, with a
  source-dependent constant, also suffices for the direct orbit consumer.
status: proved
tier: 0
lean: Collatz.L10696.claim
depends_on: [L7778, L10427, L10429, L10692, L10430, L10432, L6000, L529]
created: 2026-10-28T19:10:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/pair_trace/L10696_positive_source_density_completion

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10696_positive_source_density_completion/_proof|_proof]]: Positive-source completion preserves the original cut, pays its terminal costs, and gives exact coupled density recursions.

***

The [proof](_proof.md) gives the complete argument.

**Dependency roles.** [[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778 supplies canonical phase bounds and periodic lifts]]; [[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429 supplies the exact finite pair kernel]]; [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427 converts bounded fixed-source h into bounded orbits]]; [[theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_index|L10692 converts bounded cut energy into the corrected time supplier]].

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10696.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and no independent review is asserted, so the tier
stays as recorded. The Lean proof uses the Lean-backed claims L7778, L10427,
L10429, L10430 and L10432, and the statements of L6000 and L529. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
