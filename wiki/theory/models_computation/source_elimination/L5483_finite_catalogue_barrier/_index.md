---
name: theory/models_computation/source_elimination/L5483_finite_catalogue_barrier
desc: "The product-adic points (-5,0) and (-5,3) exclude finite catalogues of smaller-integer literal mergers."
tags: []
sources: []
id: L5483
statement: "For the shortcut 3x+1 map, let w be any finite prefix of (OOE)^infinity and let u be an inverse word, with resulting affine map F(x)=delta*x+beta. Say u is legal at a ternary anchor a if every inverse value starting from T_w(a) is 3-integral. If a=0, then every such pair has delta>=1 and beta>=0. If a=3, no such pair has delta<1 or delta=1 with beta<0. Consequently no finite catalogue of fixed literal word pairs covers all sufficiently large positive integers by endpoints 0<F(n)<n, even when coverage is restricted to v3(n)=1. Moreover a smaller-integer certificate for a positive integer n must have |w|>v2(n+5) or k(u)>q(w)+v3(n), where q and k count odd letters."
status: proved
tier: 0
depends_on: [L5253]
created: 2026-10-26T21:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5483_finite_catalogue_barrier

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_proof|_proof]]: A cycle potential gives a common inverse cut; two finite positive anchor analyses exclude asymptotic contractions.

[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/evidence/_index|evidence/]]: Exact finite basin, phase and multiplier checks used in the all-clock product-adic obstruction.

***

The [proof](_proof.md) is author-recorded, tier 0. The two coordinates
are independent elements of Z_2 and Z_3: -5 supplies the binary word,
and 0 or 3 supplies the inverse integrality tests. Neither pair is a
positive integer. The conclusion is a barrier to a finite catalogue,
not a counterexample to convergence or to an unbounded recursive supplier.

The potential used at the equal-length inverse cut is the cycle correction
in [[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253's reserve obstruction]].
Here the positive-anchor argument decides all subsequent inverse clocks.
The [evidence](evidence/_index.md) checks the finite orbit and phase facts
in the proof; it does not replace the infinite argument by a clock cap.

The [[research/models_computation/recursive_source_guards/_index|recursive guard sketch]]
therefore keeps changing words and meetings. This theorem imposes no
prohibition on an arbitrary well-order, arbitrary weights, or a fixed
source receiving a certificate of unboundedly varying form.

## Roadmap

The stated product-adic barrier against finite catalogues of smaller-integer mergers is closed at author standing (tier 0; no independent review or Lean formalization). Constructing an unbounded recursive selector with changing words and meetings in [[research/models_computation/recursive_source_guards/_index|the recursive source-guard sketch]] remains open.
