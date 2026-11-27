---
name: theory/models_computation/pair_trace/L6022_word_preserving_transplant
desc: "Reusing a donor word has an invariant full ternary guard; binary diameter forces a bounded donor transplant to be a literal landing at long lengths."
tags: []
sources: []
id: L6022
statement: |
  For the positive shortcut 3x+1 map, let an actual word beta
  of length M, odd count P and carry C send a positive integer
  donor Y to Z. For a positive integer target x put
  z=(2^M*x-C)/3^P=Y+2^M*(x-Z)/3^P.
  Then beta is an actual positive head from z to x exactly when
  z>0 and 3^P divides x-Z. If a negative integer representative -c
  has the same word, write its endpoint as -R. Replacing c by
  c+2^M*k for an integer k, while c stays positive, replaces R by R+3^P*k
  and changes neither z nor the condition 3^P divides x+R.
  For an integral transplant, if 1<=Y,z<=L and 2^M>=L then
  z=Y and x=Z; if Y>L>=z>=1 then 2^M<=Y-1.
  A head clock 3^P/2^M>=A>0 further requires
  M>=min{integer h>=0:(3/2)^h>=A}.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:10:27Z
updated: 2026-10-26T22:18:00Z
---

# theory/models_computation/pair_trace/L6022_word_preserving_transplant

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6022_word_preserving_transplant/_proof|_proof]]: Subtracting two affine word identities proves full-guard invariance and the exact binary-diameter restriction.

[[theory/models_computation/pair_trace/L6022_word_preserving_transplant/evidence/_index|evidence/]]: Exact failed and valid word transplants; the general restriction is proved algebraically.

***

The [proof](_proof.md) separates an auxiliary negative representative
from a positive incoming head. Moving the representative within one
binary word leaves both the candidate source and its full guard
unchanged.

## Verification

Author-recorded, tier 0; no independent review or Lean proof.
The [evidence](evidence/_index.md)
checks a failed donor word under four negative shifts and a valid
large-donor transplant. The proof establishes the general statement.

## Roadmap

The restriction is proved for a fixed donor word. It permits
different words, sufficiently large donors, and literal donor
arrivals. The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/_index|joint-return construction]]
must select a word as well as satisfy its binary and ternary return.
