---
name: theory/models_computation/pair_trace/L7755_selected_quadratic_sign
desc: "The quadratic correction to the selected coefficient-survival energy can be positive."
tags: []
sources: []
id: L7755
statement: |
  Use the shortcut map, coefficient stopping sigma, first actual descent
  tau, and fixed-source cuts defined in the refutation. For every N=2^k,
  k>=0, and H>t=k+2, let R* be the sources m in (N,2N] with
  tau_m>t, tau_m>q_m and sigma_m>q_m. Put
  M_u(m)=1_{sigma_m>u}*P0_{H-u}(o_u(m),u), where P0 is the fair
  coefficient survival probability including the initial coefficient
  state. Put d_u=M_{u+1}-M_u. The proposed assertion is
  sum_{m in R*} sum_{u=q_m}^{H-1}(1-2*M_u(m))*d_u(m)<=0.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T08:43:54Z
updated: 2026-10-27T08:43:54Z
---

# theory/models_computation/pair_trace/L7755_selected_quadratic_sign

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7755_selected_quadratic_sign/_refutation|_refutation]]: The original interval and unequal return cuts give a positive exact quadratic correction at horizon 55.

***

At $N=16,H=55$, the displayed correction is the positive rational

$$
\frac{1672445723270650983672236123}
     {2475880078570760549798248448}.
$$

This defeats the proposed concavity-only sign correction in the
[[research/spine_potential/fixed_source_phase_discrepancy/phase_corrector|energy argument]].
It does not refute a source-dependent constant multiplying the killed
fair mass.

## Verification

Author-recorded finite refutation, tier 0.
The [refutation](_refutation.md) specifies every cut and probability.
The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|retained checker]]
recomputes the exact rational using integer counts and fractions.

## Roadmap

The stated sign is refuted. A further ordered correction must use more
arithmetic information than the scalar value $M_u$ and concavity.
