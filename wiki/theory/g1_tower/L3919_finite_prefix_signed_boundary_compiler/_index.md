---
name: theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler
desc: Every finite prefix ending in 10 admits guarded signed-boundary extensions, but the two explicit terminal families cannot pay cofinally below one source.
tags: []
sources: []
id: L3919
statement: |
  Let w be any finite binary word ending in 10, with length t, s odds
  and shifted carry C defined by F_w(Y)=(3^sY+C)/2^t. For every finite
  binary extension q beginning in 11 there are arbitrarily large ordinary
  positive sources n realizing wq and smaller positive sources u whose
  literal words reach T^(t+2)(n). An explicit construction depends on w
  through integers L>=s and p>=1 with 3 not dividing p. It produces either
  u+1=2^k*(2^L*(n+1)+p+1)/3^k, k=2L+2, or
  u=8^r*(2^L*(n+1)+p+5)/9^r-5, r=6L+6, with full price respectively
  2^L*(2/3)^k<1 or 2^L*(8/9)^r<1. The complete ternary guard is imposed
  by a CRT class for n+1 along with the binary class of wq, and sufficiently
  large members pay the full original source. The incoming terminal words
  are respectively 1^k and (110)^r before the transported suffix.
  On a fixed positive n, any smaller source of these respective forms
  must satisfy 2^k<=n or 8^r<=n+4. Hence neither family supplies paid heads
  cofinally when s tends to infinity. The second family has initial odd
  depth exactly two. No bound on arbitrary mixed incoming words is claimed.
status: proved
tier: 0
depends_on: [L3917]
created: 2026-10-28T06:40:07Z
updated: 2026-10-28T06:47:39Z
---

# theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler/_proof|_proof]]: Every finite prefix ending in 10 admits guarded signed-boundary extensions, but the two explicit terminal families cannot pay cofinally below one source.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at the stated scope, but has not been independently reviewed or formally verified.

**Dependency roles.** [[theory/g1_tower/L3917_signed_inverse_window_boundary/_index|L3917 supplies the M=30 suffix and the positive-reference transport interface]].

Unlike choosing a fresh ordinary CRT realizer, a proof of L527 must retain the same positive source and its occupied congruence class. The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/_index|research sketch]] isolates this missing selection. [[theory/g1_tower/L3913_growing_prefix_guarded_extension/_index|L3913 is a comparison finite-extension construction through isolated-zero prefixes]], not an input to this proof.

## How to verify

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/evidence/_index|shared exact evidence]] checks literal words, full source equations, finite boundary grammars and native controls. The infinite statements use the written proof, not extrapolation from these tests.

## Roadmap

The stated result is closed at author standing. Admission of a smaller source on one fixed H1 original remains open.
