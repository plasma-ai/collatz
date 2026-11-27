---
name: theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer
desc: "Finite correctors with subcritical logarithmic source cost exclude an infinite coefficient survivor without a horizon-uniform coefficient cap."
tags: []
sources: []
id: L7766
statement: |
  For a fixed positive shortcut Collatz source m define x_u, s_u, sigma
  as in L7762, and let L(x) be the binary length of the odd part of x+1.
  Put D_m=1+bit_length(m+1). For each horizon H suppose a real function G_H
  on positive integers and finite A_H,gamma_H>=0 satisfy
  G_H(x)>=-A_H-gamma_H*log L(x) for every positive integer x,
  and every u=0,4,8,... with u+4<=H and u+4<sigma satisfies
  Delta_4 s_u+G_H(x_(u+4))-G_H(x_u)
  <=(1-gamma_H)*log((u+5)/(u+1)).
  Put P_m(H)=G_H(m)+A_H+gamma_H*log D_m, which is nonnegative.
  Then sum_{u<H}1_{sigma>u}*s_u
  <=log(H!)+H*P_m(H)+3*H*log(3/2).
  Under L7756 an infinite survivor would force
  P_m(H)>=log(H!)/(39H)-log Gamma_infinity
  -(40/39)*log 8-3*log(3/2).
  Thus certificates on an unbounded sequence with
  liminf P_m(H)/log H<1/39 imply sigma(m)<infinity.
  If this holds for every positive m, L6001 implies L529.
status: proved
tier: 0
depends_on: [L7756, L6001]
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:10:48Z
---

# theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_proof|_proof]]: Finite correctors with subcritical logarithmic source cost exclude an infinite coefficient survivor without a horizon-uniform coefficient cap.

***

The [proof](_proof.md) pays the actual starting value and every terminal
lower bound before comparing the area with
[[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|L7756's qualified rank lower bound]].
The all-source conclusion uses
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001]].
Both remain author-recorded premises.

The functions, banks and prices may change with $H$. Neither compactness
nor one upper bound on all positive coefficients is needed. A source
cost $o(\log H)$ suffices. The cost estimate itself is unproved.
The [[research/spine_potential/fixed_source_phase_discrepancy/paid_corrector|arithmetic construction]]
instantiates the lower bound with root, integer-evaluation and bounded
binary features, and supplies eight finite rational certificates.

## Verification

Author-recorded, tier 0. The implication has an analytic proof; the
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
tests the concrete class without claiming an unbounded cost bound.

## Roadmap

Construct the source costs below the logarithmic threshold.
The [[theory/models_computation/pair_trace/L7769_sublogarithmic_paid_certificates/_index|finite digit-feature construction]]
is an open sufficient input, with no necessity assertion.
