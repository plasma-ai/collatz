---
name: theory/g2_divergence/gf
desc: |
  The orbit generating-function lane: rational generating functions
  force eventual periodicity (the Bell--Lagarias resolution), and the
  pinning package and Hankel first-order cap, the wall theorems that
  record why the transcendence route to divergence stalls.
tags: []
sources: []
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T20:18:42Z
---

# theory/g2_divergence/gf

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172_rational_genfun_periodicity/]]: L172 (rational genfun periodicity, Lemma A): a rational
forward-orbit generating function forces an eventually periodic
orbit, for every parity-driven affine system (ax+k)/2^sigma with
a >= 3 odd, k odd -- in particular 3x+1, 3x-1, 5x+1, both
normalizations, all integer seeds. Corollaries: exact rationality
biconditional with simple poles at roots of unity; divergent
orbits have irrational GFs; resolves the Bell-Lagarias Acta
Arith. 170 (2015) sec.-7 open problem. Proved.

[[theory/g2_divergence/gf/L174_hankel_first_order_cap/_index|L174_hankel_first_order_cap/]]: L174 (Hankel first-order cap; the H1 dead end): the 2-adic
Hankel-determinant route to a below-radius-1 rationality
criterion is dead as stated. The archimedean gate needs
v_2(D_m^(N)) >= c m^2 with c > log2(lambda); the only general
first-order bound (Smith over Z_2) reduces mod 2 to a PARITY-WORD
functional capped at m -- an order short. The missing theorem is
named, conjecturally false, and insufficient even if true.
Proved; map: 3x+1 / 3x-1 / 5x+1, C-norm and T-norm as stated.

[[theory/g2_divergence/gf/L180_pinning_package/_index|L180_pinning_package/]]: L180 (the pinning package): four unconditional wall theorems on
adelic radii of orbit GFs of (ax+k)/2^sigma. Lemma R: all p-adic
radii of F_n pin at exactly 1 (p not dividing k), so a D2 orbit's
adelic radius product is 1/lambda < 1. Prop W: no finite-window
Z-linear transform escapes the 2-adic pinning. Prop W': the
canonical stream pins at every prime (exact gap law); every
window transform is a faithful rationality proxy. Family C:
radii-only rationality criteria below 1 are false. Proved.

***

The gf family carries the generating-function attack: divergence
forces an irrational orbit generating function (Lemma A and its
biconditional corollaries). The natural next step, upgrading
irrationality to transcendence-grade exclusions, is walled: the
pinning package proves that every p-adic radius of the orbit
generating function, p not dividing k, is pinned at 1 and that radii-only
criteria below radius 1 are false, and the Hankel first-order cap
records why the 2-adic determinant route cannot supply the missing
criterion.
