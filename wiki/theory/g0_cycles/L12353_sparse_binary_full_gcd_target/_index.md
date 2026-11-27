---
name: theory/g0_cycles/L12353_sparse_binary_full_gcd_target
desc: "A specified primitive sparse binary source has an exact full-gcd nonbinary target with strict original block rank."
tags: []
sources: []
id: L12353
statement: |
  Take the seventeen-letter block pair and n=80 construction of L12352.
  In both templates replace the shared 22 at zero-based positions 8,9 by13,
  using the same block mask for the target. Source and target are positive
  primitive words with K=220320,A=349920 and the same complete gcd with
  D=2^A-3^K. At the original native forcing c their (A-K,b) ranks are
  (129600,129600) and (129600,116640), respectively. Their minima satisfy
  64c<min(target)<65c<min(source)<66c. The block boundary map is
  H_c(z)=z-4478976c/5077565 and its denominator is paid on this source.
  This is a specified-source statement, not uniform ordinary coverage.
status: proved
tier: 0
depends_on: [L12352]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12353_sparse_binary_full_gcd_target

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12353_sparse_binary_full_gcd_target/_proof|_proof]]: A specified primitive sparse binary source has an exact full-gcd nonbinary target with strict original block rank.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks have not received independent examination. L526 and both ordinary selection gaps remain open.

**Role.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|The complete-source sketch]] states the ordinary binary and nonbinary obligations.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/_index|The shared evidence account]] gives exact inputs, replay commands, coverage and limitations.

## Roadmap

The stated result is complete at author standing. Uniform selection for arbitrary ordinary sources is not claimed.
