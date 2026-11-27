---
name: theory/models_computation/weak_proper_interpretations/L5315_block_norm_properness
desc: "Uniform expansion in a second quadratic form over fixed blocks gives uniform properness for any positive quadratic readout."
tags: []
sources: []
id: L5315
statement: |
  Let F,T be real d-by-d matrices, s!=0, H and G positive definite, B>=1 an integer, and lambda>1. If A_u^T G A_u>=lambda G for every binary word u of length B, with A_u in left-to-right state evaluation order, then there are eta,gamma>0 such that V(w)=(A_w s)^T H(A_w s)>=eta gamma lambda^floor(|w|/B) (s^T G s) for every binary word w. Hence V is uniformly proper.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5315_block_norm_properness

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

Every letter is invertible: if one were singular, a length-B product
containing it would be singular, contradicting the positive definite lower
bound. Every shorter product is therefore invertible. There are finitely
many words v with |v|<B, so their positive definite forms have a common
comparison A_v^T G A_v>=gamma G for some gamma>0. Choose eta>0 with H>=eta G.

Partition w into floor(|w|/B) complete blocks and one shorter final block.
Apply the length-B lower bound successively to the state, then the shorter
bound, and finally H>=eta G. This gives the stated uniform estimate.

The certificate uses only finitely many matrix inequalities. It says
nothing about weakness. The observation form H may differ from G, so an
individual letter can decrease V even though products expand in G.

## Two-coordinate normalization

For the two-coordinate, B=2 search one may assume G=I and s=e1 without
loss: whiten G, rotate its transformed nonzero initial vector to the first
axis, and rescale to make it e1. If S is this coordinate change, replace
A by S A S^(-1), and H by S^(-T) H S^(-1). Congruence preserves all
block inequalities. Rescaling H by its positive (1,1) entry further gives
H=((1,h),(h,k)) with k>h^2. A positive minimum margin over the four
conditions P^T P-I positive definite gives some common lambda>1.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
