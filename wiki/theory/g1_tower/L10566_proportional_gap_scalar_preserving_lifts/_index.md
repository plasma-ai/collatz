---
name: theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts
desc: "Explicit degree-four lifts preserve two positive-margin scalar directions while changing the original inputs and paying their full new prices."
tags: []
sources: []
id: L10566
statement: "At a=3,h=12 in the rational-parameter construction of L10562 there are two degree<=4 integer polynomial tuples satisfying all five formal descent identities, with coefficient bit lengths 555 and 554 and weighted coefficient 1-norm bit lengths 563 and 562. Their new primitive original inputs have weighted bit lengths 723 and 722. After division by the full scalar contents, of bit lengths 581 and 586, the independent primitive scalar pairs have (v2 at the compatible bank, coefficient 1-norm bit length) equal to (2564,2558) and (2561,2555), hence margins 6 and 6. They equal the held h12 scalar pairs up to a common sign in each pair, while neither input is proportional to its corresponding held input. The complete triangle heights after content division are 2571 and 2565. This is a finite simultaneous degree, height and output assertion, not a cofinal supplier."
status: proved
tier: 0
depends_on:
- L3693
- L10562
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:33:44Z
---

# theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts/_proof|_proof]]: Explicit degree-four lifts preserve two positive-margin scalar directions while changing the original inputs and paying their full new prices.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, strict-keystone ruling, fixed-tape exclusion or whole-pillar
conclusion is asserted.

[[theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts/_proof|The proof]] gives the exact construction,
quantifiers and limitations.

## How to verify

Read the proof and its named dependencies. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-fibers-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] describes
all inputs, exact arithmetic, runtime and finite coverage. A successful
replay confers no independent review and no unbounded-order conclusion.

## Roadmap

The two explicit witnesses are fully priced. The next link is a uniform bound on scalar classes and their integral corrections, with the same original-source normalization. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|The research sketch]]
keeps the remaining degree, height and independent-output obligations together.
