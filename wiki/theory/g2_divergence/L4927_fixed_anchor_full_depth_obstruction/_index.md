---
name: theory/g2_divergence/L4927_fixed_anchor_full_depth_obstruction
title: "A fixed paid anchor does not bound landing full depth"
desc: "One positive original family keeps anchor 1, both entrance clocks and input full depth fixed while the retained source landing depth grows without bound."
tags: []
sources: []
id: L4927
statement: |
  There is a family of positive integers n_j divisible by three,
  j>=10, with one fixed affine original source
  m_j=(334611(n_j+1)+285772)/2097152-1, such that
  J9(m_j)<2^(-16)J9(n_j), J9(1)<J9(n_j)/4,
  D(n_j)=D(T^88(n_j))=6, and, writing X=T^88(n_j)+1,
  Y=T^66(m_j)+1, one has Y=2+34(X+4)/3^12.
  The comparison anchor is always the ordinary integer 1, reached by
  the same 15-step clearing word after the same depth-seven excursion.
  Nevertheless D(T^66(m_j))>=6j-2, while the first clearing relative
  deposit tends to zero. Thus input full D, a fixed paid integer anchor
  and a small first debit do not bound source landing full D uniformly
  over originals. No claim about cofinal H2 of one fixed original follows.
status: proved
tier: 0
depends_on: ["L4924","L4926"]
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T21:00:46Z
---

# A fixed paid anchor does not bound landing full depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4927_fixed_anchor_full_depth_obstruction/_proof|_proof]]: One positive original family keeps anchor 1, both entrance clocks and input full depth fixed while the retained source landing depth grows without bound.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The uniform landing-depth assertion is refuted by a proved positive family at author standing. Later sourcewise exits and the whole L528 supplier remain open.
