---
name: theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters
desc: |
  L11480: Exact fixed-count carry tails give quantitative finite-prefix approximations to dyadic source characters.
tags: []
sources: []
id: L11480
statement: |
  For h>1, 1<=k<=h, 1<=m<=h, 0<=d<=m, integer l and 0<alpha<=1,
  take the uniform forced-odd first words with k ones. Define N, mu,
  the inverse carry q, prefix q_m and the finite character Phi(d,l)
  as in the proof. Put p=(k-1)/(h-1) and
  r_alpha=2^alpha*(1-p+p*3^(-alpha)). Then
  E[(q-q_m)^alpha]<=[2^alpha/3^(2alpha)]*sum_{j=m-1}^{h-2}r_alpha^j,
  and abs(mu_hat(l*2^(h-d))/N-Phi(d,l)) is at most (44/7)*abs(l/2^d)^alpha
  times that upper bound. Empty sums are zero. This is a character
  approximation, not a native block-continuation bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:45:52Z
---

# theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters/_proof|_proof]]: A fractional carry moment gives a finite-prefix character approximation; persistent primitive characters delimit its use.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the stated construction and bounds. There is no independent review
or formal verification, and no claim of a proof of Collatz.

**Dependency roles.** The proof derives the source-carry identity and the required elementary symmetric-mean inequality directly. No external distribution theorem is a premise.

**Evidence.** The
[[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared exact construction checker]]
reconstructs the constants, finite native witnesses and controls. Its
floating character and sampled-population outputs are diagnostics only.
The unbounded statements follow from the proof, not from a finite panel.

## Roadmap

The same carry calculation gives persistent primitive characters on an unbounded core count family. A continuation bound must preserve those phases and control integer endpoint guards; small unscaled carry error does not suffice.
The
[[research/moving_height_block_potential/source_carry_phase/prefix_guards|source/carry construction]]
states the failed stronger assertions, tested repairs and remaining input.
CORE2, HIGH, OH, NW32, D16 and convergence remain open.
