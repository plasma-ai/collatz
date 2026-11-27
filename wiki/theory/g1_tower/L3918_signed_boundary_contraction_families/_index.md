---
name: theory/g1_tower/L3918_signed_boundary_contraction_families
desc: Explicit one-window and two-window signed-boundary families admit smaller positive sources at their full unequal-clock prices.
tags: []
sources: []
id: L3918
statement: |
  For every integer R>=0, n=11547+4*3^12*R and u=11391+2^21*R
  realize respectively the words 11 and 111111101011111010000 to
  a common value, with 0<u<n and full price 2^19/3^12<1. For every
  integer D>=2, some R>=0 gives v2(n+1)=D. This family uses the
  signed boundary M=15,e=5,i=2.
  For integers D>=1 and E>=2 put k=2D+8 and B=2^(2D+4). Every positive
  m in the simultaneous classes m=-2*B^(-1) mod3^k and
  m=(2^(E+1)-1)*3^(-D) mod2^(E+2) gives
  n=2^D*m-1 and u=2^k*(B*m+2)/3^k-1 with 0<u<n. Their literal words
  1^D 0 11 and 1^k (10)^(D-1) 1 01010000 have the same endpoint.
  The two original window depths are exactly D and E, and the full
  price is (8/9)^(D+4)<1. This family uses M=30,e=6,i=2.
  In both families the original source varies; no admission on a fixed
  infinite H1 orbit, or primitive-head infinitude there, is asserted.
status: proved
tier: 0
depends_on: [L3917]
created: 2026-10-28T06:40:07Z
updated: 2026-10-28T06:47:39Z
---

# theory/g1_tower/L3918_signed_boundary_contraction_families

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3918_signed_boundary_contraction_families/_proof|_proof]]: Explicit one-window and two-window signed-boundary families admit smaller positive sources at their full unequal-clock prices.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at the stated scope, but has not been independently reviewed or formally verified.

**Dependency roles.** [[theory/g1_tower/L3917_signed_inverse_window_boundary/_index|L3917 supplies the signed suffixes and the positive reference across the preceding even]].

These examples show why the signed boundary mass and a large first-excess root do not exclude paid continuations. The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/_index|whole-source sketch]] retains the missing fixed-source implication.

## How to verify

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/evidence/_index|shared exact evidence]] checks literal words, full source equations, finite boundary grammars and native controls. The infinite statements use the written proof, not extrapolation from these tests.

## Roadmap

The stated result is closed at author standing. Admission of a smaller source on one fixed H1 original remains open.
