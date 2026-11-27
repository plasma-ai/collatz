---
name: theory/g0_cycles/L12354_common_count_integer_contraction
desc: "A common-count narrow numerator band forces every macro boundary to coincide at unit forcing."
tags: []
sources: []
id: L12354
statement: |
  Let a complete positive odd 3x+c cycle, c>0 odd, be a concatenation of
  blocks with common length k and exponent total a, with X=2^a>Y=3^k.
  If their numerators lie in [n_min,n_max], every actual block boundary
  B_i lies in [c*n_min/(X-Y),c*n_max/(X-Y)] and
  abs(B_(i+1)-B_i)<=c*(n_max-n_min)/X.
  If n_max-n_min<2X and c=1, all boundaries coincide and each block is
  an actual return. In particular no ordinary positive cycle is any nonempty
  cyclic concatenation of V=11112121222222122 and W=11121121222222122.
  For the word of2pq such blocks choosing W at j=0 mod2p or j=1 mod2q
  and V elsewhere, the initial normalized state lies strictly between65
  and66 for every p,q>=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12354_common_count_integer_contraction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12354_common_count_integer_contraction/_proof|_proof]]: A common-count narrow numerator band forces every macro boundary to coincide at unit forcing.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks have not received independent examination. L526 and both ordinary selection gaps remain open.

**Role.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|The complete-source sketch]] states the ordinary binary and nonbinary obligations.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/_index|The shared evidence account]] gives exact inputs, replay commands, coverage and limitations.

## Roadmap

The stated result is complete at author standing. Uniform selection for arbitrary ordinary sources is not claimed.
