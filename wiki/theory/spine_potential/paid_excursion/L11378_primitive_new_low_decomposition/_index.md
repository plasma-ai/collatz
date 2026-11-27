---
name: theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition
title: "L11378: Primitive words as complete stopping excursions"
desc: "A primitive word splits at new coefficient lows, with exact run, carry and endpoint costs."
tags: []
sources: []
id: L11378
statement: |
  For T(x)=(3x+1)/2 on odd positive integers and x/2 on even ones,
  let sigma(w) be the first coefficient 3^h/2^s below one.
  A nonempty admitted word V:y->z is primitive if its final coefficient
  c>1 is smaller than every proper nonempty prefix coefficient.
  It has a unique decomposition V=1 E(w_1)...E(w_n), where E(w_i)
  is the complete finite coefficient-stopping excursion from w_i,
  w_1=T(y), and w_(i+1)=T^sigma(w_i)(w_i). For n=0, V=1.
  Writing c_i=c(E(w_i)), mu_j for its local coefficients, and
  g_i=sum_(even input j) 1/mu_j, one has
  1/2<=c_i<1, 1/2<g_i<=#even(E(w_i)),
  w_(i+1)+1=c_i(w_i+1+g_i), and
  sum_i -log c_i=log(3/2)-log c<log(3/2).
  L(V)=1+sum_i sigma(w_i) and
  R(V)=[n=0 or w_1 even]+sum_i R(E(w_i)).
  At every new-low boundary w_i, including the last boundary z,
  c(y+1)<=w_i+1<=(3/2)(z+1)/c.
  Also c(y+1)>=z+1-#even(V), strictly iff V has an even letter.
  Every excursion start embeds after a smaller positive original in
  a live primitive word and hence cannot be a strict sigma record.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11378: Primitive words as complete stopping excursions

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition/_proof|_proof]]: A primitive word splits at new coefficient lows, with exact run, carry and endpoint costs.

***

This is an author-recorded conditional or elementary result, tier 0. No independent verification or proof of L529 is claimed.

Read [the complete argument](_proof.md).

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|exact evidence]] tests the
native identities, required finite originals, boundary cases and controls.
From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Finite tests do not verify an ineffective estimate or an infinite quantifier.

## Roadmap

The stated implication has no open proof obligation at author standing; its premises retain their qualifications. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native-interface sketch]] identifies
what this result supplies and the remaining original-source bound.
