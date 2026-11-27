---
name: theory/g1_tower/pointwise_slack/L8836_chronological_compression
desc: |
  A positive chronological block retains at most its last toll deficit.
tags: []
sources: []
id: L8836
statement: |
  For a positive integer affine path 2^K_i m_(i+1)=3^D_i m_i+C_i,
  let B_j=sum_(i<j)K_i and E_j=sum_(i<j)D_i. The composed toll on [s,t)
  is C_[s,t)=sum_(i=s)^(t-1) 2^(B_i-B_s)3^(E_t-E_(i+1))C_i.
  Then (B_t-B_s)-log2 C_[s,t)<=K_(t-1)-log2 C_(t-1).
  Consequently a partition into r chronological blocks has total
  source-and-toll deficit at most r K_max-log2 M, where m_0=M.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8836_chronological_compression

[[theory/g1_tower/pointwise_slack/_index|..]]

***

## Statement and standing

Positivity makes the final summand of C_[s,t) equal to
2^(B_(t-1)-B_s)C_(t-1), so the whole sum is at least this term.
Taking logarithms proves the first inequality. Sum it over the r
blocks and use C_i>=1 to prove the second. This is a complete
elementary proof, author-recorded at tier 0.

If r K_max=o(N), the compressed deficit is o(N), while
delta log(2^N m_n)>=delta N for every fixed delta>0. Thus these
compressed rows cannot yield a fixed-dimensional exceptional-row
contradiction at that tolerance. This conclusion concerns this
chronological compression argument, not arbitrary signed forms or
trees with separately controlled gcds.

[[research/spine_potential/pointwise_slack/failures|The failure analysis]]
explains the distinction from a uniform estimate on the original row.

## How to verify

The displayed positive-summand proof is complete. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|finite checks]] replay
the formula on all blocks of the retained 256-edge path.

## Roadmap

No open obligation remains for the stated inequality. A replacement
compression must retain enough of the discarded individual deficits.
