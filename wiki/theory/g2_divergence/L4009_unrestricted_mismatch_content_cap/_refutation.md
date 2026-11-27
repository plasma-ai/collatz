---
name: theory/g2_divergence/L4009_unrestricted_mismatch_content_cap/_refutation
title: Canonical mismatch alone does not bound prefix content by nine — refutation
desc: |
  Complete author-recorded refutation of L4009, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# Canonical mismatch alone does not bound prefix content by nine — refutation

***

**Verification record.** Author-recorded refutation; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

The factor-nine mismatch rule has no unrestricted extension.

Take binary prefix 1^r and period 1 0^k with k=2*3^(r-1), r>=1.
The last bits mismatch, the local content is one, and

    A=3-2^(k+1), E=2^(k+1)-2,
    gcd(3^r A,2^r E)=3^r,

because v3(2^k-1)=r. Thus canonical mismatch content is unbounded outside
P5. The script checks r=1..7; the displayed valuation proves the family.
