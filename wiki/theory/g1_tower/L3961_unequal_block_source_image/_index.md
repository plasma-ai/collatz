---
name: theory/g1_tower/L3961_unequal_block_source_image
desc: "Unequal complete block contacts have the exact convex dyadic source image."
tags: []
sources: []
id: L3961
statement: |
  Let F(X)=sum_(k>=0)a_k X^k, a_0=1, with rational coefficients integral
  at two. Suppose w_k=v2(a_k), w_0=0, has positive strictly increasing
  increments. Choose m>=1 and integers m+1<=s1<...<sm, and set p=s1-1.
  For deg B<=m impose the m-1 complete contacts
  sum_(k=s_r..s_(r+1)-1)[BF]_k=0. The image of the complete Z_2
  coefficient kernel under U=B(1), V=-[BF]_(<=p)(1) is exactly
  {(U,V): UF(1)+V=0 mod 2^P}, where
  P=sum_(r=1..m)w_(s_r-r)-sum_(r=1..m-1)w_(s_r-r-1).
  It has rank two, odd-U directions, and actual value ideal 2^P Z_2.
  No height estimate or arbitrary-H1 convexity is asserted.
status: proved
tier: 0
depends_on: [L3221]
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:51:32Z
---

# theory/g1_tower/L3961_unequal_block_source_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3961_unequal_block_source_image/_proof|_proof]]: Unequal complete block contacts have the exact convex dyadic source image.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) allows
arbitrary positive interval lengths while retaining every contact term.
It independently gives the boundary determinant and source calculation.

**Dependency role.**
[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_index|L3221 supplies the saturated-kernel determinant identity]],
localized at two. The equally spaced specialization is
[[theory/g1_tower/L3228_convex_folded_contact_image/_index|L3228]].

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/_index|seventeen unequal-block image and actual-source reconstructions]].

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/selection|Modular boundary recurrence works without repeated exact patterns]],
but neither convex rank nor this precision formula controls height.
Raw shallow bursts in arbitrary H1 need not satisfy the hypothesis.
