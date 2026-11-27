---
name: theory/models_computation/moving_scale_hubs/L8717_uniform_pair_norm_four
title: Universal pair-resolvent norm of four
desc: Eighteen actual boundary labels merge at the next scale, refuting a norm bound for arbitrary masses.
id: L8717
statement: For every dyadic A>=8 in shortcut 3x+1 and every nonnegative vector v on its nonzero complete first-exit labels, let G_(A,j) transport each label to its complete first value at least 2^j A, discarding only absorption below that cutoff, with G_(A,0) the identity. Then sum_(j>=0)(5/12)^j ||G_(A,j)v||_2^2 <= 4||v||_2^2.
status: refuted
tier: 0
depends_on:
- L8713
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Universal pair-resolvent norm of four

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8717_uniform_pair_norm_four/_refutation|_refutation]]: A positive vector on actual exits has first-two-term quadratic ratio 17/2.

***

The [counterexample](_refutation.md) uses actual return labels at \(A=512\),
but assigns unit masses. It refutes the universal statement as written,
not an eventual estimate restricted to the actual full source vector.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|L8713 supplies the complete pair-resolvent interpretation]].
The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
retains and checks the witness in its pairs-only mode.

**Standing.** Author-recorded refutation, tier 0; no independent verification.

## Roadmap

No gap remains in the counterexample.
[[theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound/_index|The actual-source heavy-pair supplier]]
is outside this universal-vector assertion and remains open.
