---
name: theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_proof
desc: "A bounded negative-center interval and the ordinary size of the fixed original numerator."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:30:00Z
---

# theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_proof

***

Each OOE or OEO block has affine form (9x+d)/8 with d=5 or7.
For a p-block word its fixed point is minus a weighted average of5
and7, since the positive coefficient weights sum to9^p-8^p. Therefore
5D<=N<=7D. The unreduced denominator9^p-8^p is odd and prime to3,
so its divisor D is also prime to6. In particular

    39D<=A=151D-16N<=71D.

For the fixed positive integer v', the integer

    J=D*3^G*v'-A

is strictly positive because G>=54. Its denominator D*3^G is odd,
so L=v2(v'-beta)=v2(J) is finite. Its ordinary size gives

    2^L <= J < D*3^G*v' <= 2^k*3^G*v'.

Thus 2^(L-k)<3^G*v' and M<=H+floor(log2(3^G*v')). The right
side is fixed before any center is chosen. This proves the claim.

The use of one positive integer is essential: an arbitrary compatible
adic branch has no positive ordinary numerator with this size bound.
The statement bounds the specified certificates, not all genuine
comparisons after M. Centers outside the bounded interval, a changed
forward interface and separately checked successor words are not excluded.
The same elementary height argument creates no false absorption of the
nonterminating positive control cycles.
