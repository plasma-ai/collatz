---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence
desc: "Re-runnable exact gaps, polynomial resets, endpoint payers and controls."
tags: []
sources: []
created: "2026-10-28T07:11:11Z"
updated: 2026-10-28T07:11:11Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/main.py
```

The default rebuilds every declared domain, including the diagnostic census.
`--quick` omits only that census. Expected runtime is several minutes.
All obligations remain active under `python -O`; a failed obligation raises
an exception and the entry point exits nonzero. Fresh runtime products go
only to ignored `output/`. No cached success record is accepted.

The input `assets/literal_words.json` retains the complete K=15601,E=24727
words with seeds 10,27,2473. Both retained source constructors must reproduce
them exactly. `assets/invariance_witnesses.json` retains the complete small
words, labels, gaps and permutation blocks for the two false-cutoff examples.
The remaining small words and complete fibers are specified in the helpers. Helpers import only retained repository
code. Mathematical obligations use integers and rationals. Floating scores
in `gap_source.certificate` are diagnostics on realized values, not
conditional probability certificates.

The finite domains are:

- 3280 independently reconstructed complementary-arc constants, 2334
  checks of the corrected invariance rule, and the two explicit false-cutoff
  witnesses with binary values [11,10,9,8] and ternary values [2,3,3,3].
- The complete 256-completion decoder and height-recipe fibers; 387 exact
  pullback denominators, 810 local shifts and binary resets, 300 cases within
  the stated geometry, and 775 conditioned-word residue thresholds.
- All 26214 declared crossing presentations: 25674 bounded and 540 canonical.
  Primitive polynomial gcds have degrees zero, one and two in 24883,1232,99
  cases. The full constants and exact resultant identities survive both
  nonzero-reset and zero-reset branches. No numerical epsilon is certified.
- 5874 endpoint presentations and 40984 exact congruences; 3993 fully
  separated cases, 296 needing different prime payers, and 1165 original
  inactive-anchor pairs with both actual carriers checked.
- The 6996-form cluster diagnostic, including 55 actual/local carrier
  mismatches; the retained local-shift alias; generic aligned integer
  vectors distinguished from original members; all four native control cycles.

The full corrected diagnostic has 120725 presentations, 324 strict and
678 weak-score cases. Of the latter, 318 have log2|T|>60; all 324 strict
presentations lie among the 360 remaining small cases. These are finite
diagnostic counts, not a full-family probability bound. Weak records are
not truncated. Corrected fiber cutoffs and conservative split-bin endpoints
are retained; observed ordinary size is never a conditional hypothesis in
the mathematical proofs.
