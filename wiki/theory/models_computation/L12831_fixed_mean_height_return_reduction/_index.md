---
name: theory/models_computation/L12831_fixed_mean_height_return_reduction
desc: "Complete period-cofactor sources reduce to finitely many height-bounded native starts, with four exact all-period catalogues."
tags: []
sources: []
id: L12831
statement: |
  Let coprime positive k,a satisfy q=2^a-3^k>0. A complete
  positive 3x+1 source with mean exponent a/k, original conductor D,
  D/q dividing an original numerator and minimum greater than one
  corresponds to one integral accelerated 3y+q cycle with minimum an odd
  integer in (q,B], where B is the greatest nonnegative integer satisfying
  (3B+q)^k>=2^a*B^k and B<=k*2^a/3. Exact return tests of those
  finitely many starts classify all period multiples whenever no start
  remains unresolved. For (k,a)=(3,5),(5,8),(7,12),(8,13) every start
  is decided; the exact endpoints B are 28,413,6785,19319 and the
  required-mean primitive cycle-length multiplicities are respectively
  {3:2}, {5:7,15:1}, {7:66,14:4}, {8:99,16:12,24:4}. No uniform
  termination theorem or ordinary-source exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12831_fixed_mean_height_return_reduction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12831_fixed_mean_height_return_reduction/_proof|_proof]]: Complete period-cofactor sources reduce to finitely many height-bounded native starts, with four exact all-period catalogues.

***

The reduction is finite in possible starting minima, not a general
termination result for the native maps. The four exact catalogues include
primitive periods beyond k. For q=13 the complete minimum numerators are
131,211,227,251,259,283,287,319.

On the ordinary component q divides y, and T_q(qn)=q*T_1(n) with the
same halving exponents. Thus the reduction supplies no uniform ordinary
return invariant. [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/height_fibres|The height-fibre analysis states that remaining gap]].


The [proof](_proof.md) retains the exact argument.
Standing is author-recorded tier 0. No independent review or formal
verification is claimed, and ordinary-cycle exclusion is not established.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames complete-source constructions and their limitations]].

## Verification

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/_index|The local exact replay reconstructs the complete sources, finite catalogues and literal witnesses]].
Run its documented command from the repository root. The mathematical
argument states which conclusions use finite checks and which use identities.

## Roadmap

The stated construction has no remaining obligation at author standing.
[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/_index|The retained sketch keeps the ordinary-source strict-fibre supplier open]].
