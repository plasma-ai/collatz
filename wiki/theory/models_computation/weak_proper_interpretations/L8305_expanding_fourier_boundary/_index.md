---
name: theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary
desc: "A positive Perron form with explicit twisted Fourier decay supplies the actual-offset expanding boundary and forces its radius at most two."
tags: []
sources: []
id: L8305
statement: |
  Let X(1)=s!=0 and X(2m+b)=B_b X(m), with finite-dimensional real B_b
  invertible on the actual reached span V. Suppose Q is positive definite on V,
  (B_0^T Q B_0+B_1^T Q B_1)/2=rho Q with rho>1, and q is a quadratic
  readout comparable above and below to Q on V. Assume, for every C=3^o
  and every nonzero k mod C, that the product of the twisted operators
  L(theta)(Z)=(B_0^T Z B_0+exp(i theta)B_1^T Z B_1)/(2rho),
  at phases theta_i=2*pi*k*2^i/C for 0<=i<K in the order specified in
  the proof, sends Q to zero as K tends to infinity.
  Then for every fixed C=3^o, o>=0, and d>=0, the expectation
  rho^(-K) E_m Q(X(Cm+d)), with m uniform in [2^K,2^(K+1)),
  converges to C^(-1) sum_(C<=t<2C) Q(X(t)), which is bounded below by
  c C^(log_2 rho) with c>0 independent of C,d. If
  W(n)=floor(log_2 n)+q(X(n)) is weak on every native shortcut edge n>=3,
  then rho<=2 and the suffix product bounds stated in the proof hold.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary/_proof|_proof]]: Explicit Fourier decay and invertibility control the arithmetic boundary; suffix averaging restricts the Perron radius.

***

The [proof](_proof.md) makes twisted Fourier decay a separate
hypothesis. Ordinary fair-word growth and a positive Perron form alone do
not justify the required arithmetic limit. Invertibility controls the
exceptional actual-prefix boundary inputs.

Standing is author-recorded, tier 0. The result is conditional and leaves
1<rho<=2 open. No all-modulus Fourier decay is asserted from finite numerical
tests. The [[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|continuation page]] retains exact periodic and observability counterexamples
and their executable evidence.

## Roadmap

The theorem under its stated hypotheses has an author proof. Constructing
maps satisfying all weak slacks, or proving a rigidity theorem that removes
the residual expanding interval, remains open.
