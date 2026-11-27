---
name: theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction
title: "An all-clock obstruction to balanced word edits"
desc: "The terminal charge of 27 excludes every smaller input from balanced mergers and forces any paid affine-slope repair to delete at least 29 odd steps."
tags: []
sources: []
id: L12714
statement: >-
  Under shortcut 3x+1 there are no positive m<27 and t>=0 such
  that T^t(27)=T^t(m) and the two t-letter prefixes have the same
  odd count. More generally, at any merger with m<27, if d is
  donor length minus source length and e is donor odd count minus
  source odd count, then d-2e>=12. If the induced affine slope
  2^d/3^e is at most1, necessarily e<=-29. The first point on the
  orbit of27 that belongs to any smaller positive input's orbit is23
  at clock59; it is reached by the canonical donor15 at clock1.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:28:44Z
---

# An all-clock obstruction to balanced word edits

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction/_proof|_proof]]: The terminal charge of 27 excludes every smaller input from balanced mergers and forces any paid affine-slope repair to delete at least 29 odd steps.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or whole-conjecture conclusion is claimed.

The quantifiers allow arbitrary clocks and every smaller positive
     input. The conclusion refutes balanced price edits, not Collatz or
     the full unequal-clock numerical supplier. All 27 required finite
     trajectories are retained and replayed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/priced_word_selection|The native word-selection sketch states the missing acquisition theorem]]
and explains the role of this result in the full original-priced supplier.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/_index|The shared evidence states its exact finite coverage and retains the required witnesses]].
The proof supplies the unbounded deductions; finite examples alone do not.

## Roadmap

The stated result is complete at author standing. Universal original-priced
merger acquisition remains open in the linked sketch.
