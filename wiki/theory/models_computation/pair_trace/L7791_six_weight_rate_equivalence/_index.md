---
name: theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence
desc: "The uniform subcritical six-weight rate is equivalent to no divergence at the finite-prefix reciprocal premise, with quantitative excursion implications."
tags: []
sources: []
id: L7791
statement: |
  For the positive shortcut Collatz map put lambda_n(m)=3^{o_n(m)}/2^n,
  theta_n(m)=T^n(m)/lambda_n(m), alpha=log_3 6, and
  N_n(h)=sum_{m>=1}6^{o_n(m)-h}(1-T^n(m)/R)_+,
  where 0<=h<=n, U=3^h/2^n>1, j=ceil(log_2 U), R=jU.
  At the finite-prefix reciprocal bound of L6000, no positive orbit
  diverges if and only if sup_{windows of scale j} N_n(h)/j^alpha
  tends to zero as j tends to infinity (empty suprema are zero).
  If N_n(h)<=C j^beta for some C>0 and 0<=beta<alpha, then
  lambda_n(m)<=max(2^{L_0},2^{(A theta_n(m))^{alpha/(alpha-beta)}})
  for constants L_0(C,beta) and A=12(2^{1+beta}C)^{1/alpha}.
  At L6000 this implies sup_n T^n(m)<=exp(D m^{alpha/(alpha-beta)})
  for some D independent of m. Conversely, an excursion bound
  sup_n T^n(m)<=m 2^{D m^a}, D,a>0, implies
  N_n(h)<=C_1+C_2 j^{alpha-(alpha-1)/a}.
  For a fixed finite nonempty source set I, boundedness of every orbit
  in I is equivalent, at L6000, to boundedness of its restricted window
  sums; in that case they tend uniformly to zero as j tends to infinity.
status: proved
tier: 0
depends_on: [L6000, L7787]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:52:04Z
---

# theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_proof|_proof]]: Proof of L7791 with the exact quantifiers and source qualifications retained.

***

The [proof](_proof.md) identifies the exact strength of a relaxed window
supplier. It does not prove that supplier or the numerical budget
$N_n(h)<1/2$. The implications from a divergent orbit, and the conversion
of a coefficient rate into an excursion rate, retain
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|the author-recorded finite-prefix reciprocal bound]].
The proof uses
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|the ordinary-source tail]]
to justify uniform truncation and to convert an excursion bound into a
window rate. All conclusions are author-recorded, tier 0.

## Verification

The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|exact evidence]]
checks the integer window construction on its declared finite domain and
replays the fixed-source and signed-map controls. The all-order rate
statements use the analytic proof, not these samples. No independent
verification or solution of L529 is claimed.

## Roadmap

The equivalence and conditional rates are closed at their stated premises.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|ordered source-payment argument]] still needs a
uniform estimate at growing scale. Equivalence and positivity do not
exclude a signed arithmetic proof of that estimate.
