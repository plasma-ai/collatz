---
name: theory/g0_cycles/L1135_simultaneous_modulus_descent
desc: >-
  Two proposed simultaneous-modulus ranks fail on exact positive rational words. Their all-weight pair-free hypotheses retain explicit published logarithm premises.
tags: []
sources: []
id: L1135
statement: >-
  For every primitive accelerated word e of positive integers with at least
  three entries greater than one, A=sum(e), K=len(e), D=2^A-3^K>0,
  rho_i=sum_(j<K)3^(K-1-j)2^(e_i+...+e_(i+j-1)), and x_i=rho_i/D,
  suppose all nonzero x_i-epsilon*2^u*3^v*x_j have H>=1, for all phases,
  integers u,v and epsilon in {-1,1}, where H(z)=|z||z|_2|z|_3.
  For M=2^a*3^b let F(a,b) be the minimum of the positive four-sum divided
  by M over phase multisets whose sum is zero modulo M, with infinity for
  an empty set. At every nonnegative cell with 1<=F(a,b)<infinity, each
  of the following two selection rules has an eligible neighbor within
  Chebyshev distance one: strictly smaller F; and strictly smaller
  lexicographic rank (floor(F),-M). A neighbor must have nonnegative
  coordinates and finite F.
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:09:18Z
---

# theory/g0_cycles/L1135_simultaneous_modulus_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1135_simultaneous_modulus_descent/_refutation|_refutation]]: Exact eight-neighbor minima, optimal escape barriers, enlarged-spread source reductions, and the failure point of an integer-height repair.

[[theory/g0_cycles/L1135_simultaneous_modulus_descent/evidence/_index|evidence/]]: Recompute both exact scale traps, their optimal barriers and complete source-qualified weighted-pair absence.

***

**Refuted, tier 0, conditional on the stated published logarithm bounds.**
The double-swap word $J$ defeats the scalar rank for all eight simultaneous
neighbor moves. The triple-swap word $V$ defeats both that rule and the
integer-part repair: its central rank has $1<F<2$, whereas all eight
neighbors have $F>2$. The [refutation](_refutation.md) gives exact inputs,
minimum escape barriers, and the enlarged-spread logarithm specialization.
The finite traps and positive-sum escapes use only exact arithmetic.

This strengthens the specific rank failures recorded by
[[theory/g0_cycles/L1134_adjacent_modulus_descent/_index|L1134's adjacent-move obstruction]].
It does not refute the pair-or-positive-four-sum supplier: both words
have positive certificates. Integer-cycle exclusion remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's open target]].

**Verification record.** Author-recorded exact argument and executable
remainder only. Bugeaud–Laurent Theorem 3 and Matveev Corollary 2.3 retain
their explicit source-premise role. Their proofs are not reconstructed
here; no independent tier is claimed. The canonical word and consumed
source specialization come from
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation|L1057's refutation]],
not from its false universal assertion.

## Roadmap

Both named local ranks are refuted. A repair needs a different rank,
a controlled temporary increase, a larger justified exchange, or a new
literal-unit integer-height consequence. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|residue-height construction]]
retains that missing uniform selection step. No bound obtained for a
single word supplies it.
