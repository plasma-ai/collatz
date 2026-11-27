---
name: theory/g0_cycles/L2359_common_reversal_relocation
desc: "Automatic relocation of a common reversal fails the complete ordinary difference conductor even while preserving the sum and primitive rank."
tags: []
sources: []
id: L2359
statement: |
  For every complete positive ordinary constant-height 3x+f source,
  f positive odd, whose primitive sum word gamma is repeated twice,
  suppose both copies have a common interior reversal at j and the
  flags at a later group end e differ. Delete the two reversals at j
  and toggle both flags at e. If the resulting literal exponent word
  has the same primitive rank, then with the same H, f and normalized
  exponent word the unique closed paired trajectory remains ordinary
  at every phase.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2359_common_reversal_relocation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2359_common_reversal_relocation/_refutation|_refutation]]: Automatic relocation of a common reversal fails the complete ordinary difference conductor even while preserving the sum and primitive rank. Exact argument and scope.

***

**Significance.** The common-reversal branch needs a conductor-preserving
operation or a direct signed-mean bound. Preserving the linear return
and complete sum alone does not preserve integrality.

**Dependency roles.** The refutation directly composes both complete
paired returns. [[theory/g0_cycles/L2350_two_copy_mean_exchange/_index|L2350 leaves common-reversal exchange groups as an open branch]];
that motivation is not a premise of the counterexample.

## Roadmap

The universal changed-forcing relocation is refuted. A forcing-one
selection theorem retaining both complete conductors, every inverse
phase and original rank remains open. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/closure_failures|The source-sensitive failure point]] is retained with the padding failure.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/_index|The evidence contract]] distinguishes the conditional proof, exact fixtures and absent full-source conclusions.
