---
name: theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs
desc: "Fifty live labels admit an E4 mask and expanding block pairs."
tags: []
sources: []
id: L1204
statement: |
  In prefix-mod-16 T7, classify a dynamic copy as forced-hit when its fixed
  parity window contains 111: the window has length 5 for f_q R, whose source
  is 2q modulo 32, and length 7 for an odd suffix s in {1,3,5}, whose source
  is 8q+s modulo 128. Exactly 14 of the 64 copies are forced-hit and 50 are
  live. All forced-hit sources belong to E4={n: T^i(n)=7 modulo 8 for some
  0<=i<=4}. Retaining A, all B and all 50 live copies simulates every guarded
  canonical step with both endpoints outside E4, beyond the small numeral
  exceptions. Masking a nonnegative value weak on these steps by the complement
  of E4 makes it weak on all sufficiently large guarded steps.
  For each live window w, set U=10110110, W=10110110110, E=00w00,
  X=UEW^L, Y=WEW^L, with L>=1 sufficiently large. Both affine parity maps
  expand, every X/Y concatenation avoids 111 and visits the target copy at
  least once per block, and the swap numerator gamma_XY-gamma_YX has 2-adic valuation 8.
  [map: shortcut T; live means finite-window admissible, not an infinite orbit]
status: proved
tier: 0
lean: Collatz.L1204.claim
depends_on: ["L1200"]
created: 2026-10-24T11:22:40Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_proof|_proof]]: Exact forced parity windows and noncommuting expanding pairs through each live copy.

***

The [proof](_proof.md) lists every label and derives the universal swap
formula. It constructs positive finite realizations, without asserting that
a live symbolic window extends to a nonconvergent positive orbit.

## Dependency roles

[[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|L1200 supplies the labelled canonical simulation]].
The remaining-rule hypothesis makes the mask precise; merely preserving
the seven-copy U/W family is insufficient.

## Standing

Author-recorded, tier 0. The written argument is the warrant for the quantified statement. Finite exact checks test the stated constructions; they are not an independent proof review. The finite table is exhaustively checked over all 64 dynamic
copies. The existence and noncommutation of expanding block pairs are
proved for every live window. The declaration named in the `lean:` field,
`Collatz.L1204.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded.

## How to verify

Read the mask argument and the identity with odd factor after 2^8.
From the repository root run `uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.  The checker rebuilds all 64 rows, checks all 50 pairs by exact integer
arithmetic and compares them with the retained table.

## Roadmap

The construction and mask have no open obligation at their stated scope.
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|The natural small-value comparison]] supplies the
input to an induction through natural B/D stages retaining the live rules.
