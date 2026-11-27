---
name: theory/g1_tower/L3228_convex_folded_contact_image
desc: "Scalar convex block contacts have an exact rank-two image at the actual dyadic source."
tags: []
sources: []
id: L3228
statement: |
  Let F(X)=sum_(k>=0)a_k X^k, a_0=1, with rational coefficients
  integral at two, and let w_k=v2(a_k), w_0=0, have positive strictly
  increasing increments. For m>=1, p>=m and L>=1 set s_r=p+1+(r-1)L.
  In the complete Z_2 coefficient kernel of the m-1 contacts
  sum_(t=s_r..s_r+L-1)[BF]_t=0, 1<=r<m, with deg B<=m,
  evaluate U=B(1), V=-[BF]_(<=p)(1). Its image is exactly
  {(U,V) in Z_2^2: U F(1)+V=0 mod 2^P}, where
  P=w_(s_m-m)+sum_(r=1..m-1)(w_(s_r-r)-w_(s_r-r-1)).
  It has rank two, an odd-U direction, and actual value ideal 2^P Z_2.
  No ordinary height or prime-to-two image index is asserted.
status: proved
tier: 0
depends_on: [L3221]
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:00Z
---

# theory/g1_tower/L3228_convex_folded_contact_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3228_convex_folded_contact_image/_proof|_proof]]: Telescoping block boundaries, extreme matchings and an explicit integral kernel basis identify the source image.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) separates
the determinant calculation from identification of the actual source.

**Dependency role.**
[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_index|L3221 supplies the saturated-kernel image determinant identity]],
localized at two. The block-boundary determinant and source valuations
are proved here.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence/_index|48 exact scalar image reconstructions and independent original-source checks]].
Finite tests check instances; the all-order assertion relies on the proof.

## Roadmap

Rank and precision are closed under the stated convexity hypothesis.
The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/_index|cofinal paid-height estimate and simultaneous arbitrary-H1 grouping remain open]].
Shallow bursts need not satisfy this convexity hypothesis.
