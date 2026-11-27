---
name: theory/g0_cycles/L12662_ordinary_depth_balanced_relations
desc: "Ordinary binary sources force same-depth balanced relations, with following-depth count balance at a larger explicit threshold."
tags: []
sources: []
id: L12662
statement: |
  Let a primitive positive ordinary binary 3x+1 cycle wholly above one
  have K rows, exponent total A and q=2K-A one cuts. At each one cut j let t_j be the number
  of following twos, s_j=t_(j-1)+1, and u_j=(x_j-1)/(2*3^(s_j-1)). Assume
  A log(2)-K log(3)>(2K)^(-14). If K>=4096, there is a nonzero vector
  epsilon in {-1,0,1}^q with sum epsilon_j=sum epsilon_j u_j=0.
  If K>=32768, such a vector can be chosen supported on one class
  s_j=a, with a in {1,2}. If K>=2^26, epsilon may
  also satisfy sum_{j:s_(j+1)=b} epsilon_j=0 for every positive integer b.
  No claim about K<4096 or a useful nonzero carry is included.
status: proved
tier: 0
depends_on: [L12358]
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:32:47Z
---

# theory/g0_cycles/L12662_ordinary_depth_balanced_relations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_proof|_proof]]: Ordinary binary sources force same-depth balanced relations, with following-depth count balance at a larger explicit threshold. Argument and exact scope.

***

The logarithm hypothesis is the explicit consequence used from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition]]. Its statement is claims checked; its proof is not reverified
here. [[theory/g0_cycles/L12358_binary_one_cut_quotients/_index|L12358]]
supplies the source-paid normal form and the ordinary residue floor.
The conditional implication in this card is author-recorded, tier 0.
No independent review or cycle exclusion is asserted.

The [_proof.md](_proof.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The stated conditional relation theorem is complete at author standing.
Selecting a useful carry remains open in the
[[research/g0_cycles/normalized_quotient_coupling/_index|coupling sketch]].
