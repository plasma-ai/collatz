---
name: theory/spine_potential/L1552_no_fixed_modulus_inverse_selector
title: No fixed-modulus rule selects the maximum-clock inverse edge
desc: Every arithmetic neighborhood of 5 contains arbitrarily large positive endpoints whose maximizing incoming edge is even, while the unique maximizing edge into 5 is odd.
tags: []
sources: []
id: L1552
statement: |
  For shortcut T(n)=n/2 at even n and T(n)=(3n+1)/2 at odd n,
  let kappa(y) be the maximum of 3^p/2^s over all positive integer
  predecessor words of y, including the empty word. At y=5 the
  unique maximizing word is the odd edge from 3, of clock 3/2.
  For every integer M>=1 and every real B>0 there is an integer
  y>B with y=5 modulo M and y=5 modulo 9 such that kappa(y)>3/2
  and every maximizing word ends with an even forward edge.
  Consequently no rule depending only on y modulo one fixed M
  selects a maximizing incoming edge at every positive endpoint y
  with kappa(y)>1.
status: proved
tier: 0
depends_on: [L1543]
created: 2026-10-26T23:25:00Z
updated: 2026-10-26T23:33:09Z
---

# No fixed-modulus rule selects the maximum-clock inverse edge

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1552_no_fixed_modulus_inverse_selector/_proof|_proof]]: A positive one-run construction forces arbitrarily large clocks in the residue of 5 while its odd predecessor remains a multiple of three.

***

The maximum exists by
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|the finite positive inverse-spectrum theorem]].
The [proof](_proof.md) constructs actual positive integer words, with their
whole parity guards. Its varying endpoints do not describe one divergent
orbit. The result defeats a fixed-residue repair of greedy inverse-edge
selection; it does not exclude a selector that uses the whole integer,
unbounded arithmetic precision, a changing source budget, or exceptional
values handled separately. In particular this argument does not establish
an obstruction after deleting a verified finite core: it uses endpoint 5.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/branch_selection|inverse-budget attempt]]
places this obstruction in the minimum-completion proof sketch. That sketch
still needs an improving word at an actual moving endpoint. No divergence,
cycle, or full-conjecture exclusion follows here.

## Verification

Author-recorded, tier 0. The proof supplies all moduli and arbitrarily large
endpoints. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/_index|local executable evidence]]
recomputes eight exact modular calibrations, all intermediate parities and
clocks, together with separate finite inverse-policy witnesses. These are
checks of the formulas, not a finite proof of the quantified assertion.

## Roadmap

The stated obstruction is closed at author standing. The adaptive,
original-source selector remains open in the linked research sketch.
