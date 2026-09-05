---
name: research/models_computation/negation_pairing_law_l70/doors/refute_the_exceptional_clause
desc: |
  Walled refutation program for L70: the exceptional-class boundary
  is the one place an independent attack ever drew blood in this
  claim family -- a prose clause asserting s = 0 as the UNIQUE fixed
  class of neg_l fell (neg_l fixes {0, 2^(l-1)} at every level); the
  repair survived a full fresh attack program. The catalogued
  surface: clause-level readings, one-point facts, bracket collapse,
  circularity, independent re-implementation.
tags: []
sources: []
status: walled
created: 2026-07-23T18:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/negation_pairing_law_l70/doors/refute_the_exceptional_clause

[[research/models_computation/negation_pairing_law_l70/doors/_index|..]]

***

**Walled (honest-judgment brick, not a theorem).** This claim
family carries the sharpest adversarial history in the area: it is
the one statement an independent verification round ever refuted
outright -- and the refutation was statement-level, not mathematical.
The original clause (II) read "s = 0 is the unique fixed point of
neg_l". That asserts the fixed-point fact of negation on the 2-adic
integers at a finite level, where it is FALSE for every l >= 1:
s === -s mod 2^l iff 2s === 0, so neg_l fixes exactly {0, 2^{l-1}}.
The independent attack that found it also verified the clause was
prose-only -- no proof step of (I)-(IV) consumes a fixed-point
count, and transport at 2^{l-1} holds exhaustively as a generic
s != 0 instance -- and the repaired wording ("unique EXCEPTIONAL
class", exceptional because phi(1,0) = (1,1) moves the s = 0 state,
not because the class is the only one fixed) is what this page's
statement carries.

The repaired form then survived a full recorded attack program:

- **Clause re-derivation**: bridge identity on both branches; affine
  prefix identity at t = -1; the forced exception at s = 0 and the
  elementary fixed-class inventory.
- **One-point facts probed**: the A = 1 computations behind "(1,0)
  only from s = 0" and "(1,1) never a (+) state", with explicit
  probes of the degenerate corner l = 1 and the fixed class 2^{l-1}.
- **Bracket collapse probed**: the reduced pairs (1,0) and (1,1)
  stay distinct mod 2^j for every j >= 1, so the two indicator
  brackets of (IV) never merge.
- **Circularity audit**: line-by-line confirmation that no proof
  step consumes the cited mechanism or context claims -- only
  [[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]'s
  machine and prefix identity plus the inline bridge.
- **Independent re-implementation**: states computed directly from
  raw orbits of representatives (no incremental stepping shared with
  the author's harness) reproduced the set identity, the deviation
  law, and every cell.

**What a fresh attacker should probe.** The boundary is still the
surface: any wording of (II)-(IV) that quantifies over fixed classes,
exceptional classes, or the reduced probes (1,0)/(1,1) is where a
statement-level false clause can hide. The evidence's mutation legs
keep the three sharpest probes permanently armed -- a corrupted
involution, a missing exceptional-class exclusion, and a carry-less
negation are each caught mechanically.
