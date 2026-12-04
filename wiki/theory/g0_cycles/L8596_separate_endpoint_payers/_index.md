---
name: theory/g0_cycles/L8596_separate_endpoint_payers
desc: "Different active gaps may pay the binary and ternary strictness tails."
tags: []
sources: []
id: "L8596"
statement: "Fix a sufficiently small eta>0. On the mixed source law, strict original members satisfying both of these endpoint conditions are summably rare at all heights: an odd source coefficient has at least eta*J nonclosing steps before the next active label or closing step, and a coefficient prime to three has at least eta*J steps in its incoming active gap. The two gaps may differ. In particular this covers every original member whose consecutive cyclic active gaps all have length at least eta*J."
status: "proved"
tier: 0
depends_on: ["L8581", "L8587", "L8591"]
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8596_separate_endpoint_payers

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8596_separate_endpoint_payers/_proof|_proof]]: Different active gaps may pay the binary and ternary strictness tails.

***

Fix a sufficiently small eta>0. On the mixed source law, strict original members satisfying both of these endpoint conditions are summably rare at all heights: an odd source coefficient has at least eta*J nonclosing steps before the next active label or closing step, and a coefficient prime to three has at least eta*J steps in its incoming active gap. The two gaps may differ. In particular this covers every original member whose consecutive cyclic active gaps all have length at least eta*J.

[[theory/g0_cycles/L8596_separate_endpoint_payers/_proof|The full argument]] retains every constant and exception.
Standing: author-recorded, tier 0. No independent verification or integer-cycle
exclusion is asserted.

## Roadmap

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8587_one_drop_ordinary_size/_index|L8587 supplies ordinary size and the integer constant alternatives]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/_index|The supplier sketch]] states the unproved coverage and close-gap
inputs. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The exact replay]] checks finite algebra and
witnesses, not probability limits or uniform onsets.
