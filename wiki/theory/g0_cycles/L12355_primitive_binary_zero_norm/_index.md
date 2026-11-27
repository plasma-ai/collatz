---
name: theory/g0_cycles/L12355_primitive_binary_zero_norm
desc: "The full cyclic algebra has primitive binary zero-norm source words."
tags: []
sources: []
id: L12355
statement: |
  For either block pair and every two-mask primitive word w of L12352,
  with K=kd,A=ad, multiplication by P_w(z)=sum_i 2^S_i z^(K-1-i)
  in Q[z]/(z^K-2^A) has determinant zero. Thus zero full-algebra norm is
  not confined to repeated presentations. The small exact fixture uses
  V=122,W=212,p=2,q=3,K=36,A=60. No assertion about a coprime-count
  field norm is made.
status: proved
tier: 0
depends_on: [L12352]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12355_primitive_binary_zero_norm

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12355_primitive_binary_zero_norm/_proof|_proof]]: The full cyclic algebra has primitive binary zero-norm source words.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks have not received independent examination. L526 and both ordinary selection gaps remain open.

**Role.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|The complete-source sketch]] states the ordinary binary and nonbinary obligations.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/_index|The shared evidence account]] gives exact inputs, replay commands, coverage and limitations.

## Roadmap

The stated result is complete at author standing. Uniform selection for arbitrary ordinary sources is not claimed.
