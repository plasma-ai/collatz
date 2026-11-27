---
name: theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion
title: "Priced negative power exits cannot match 719 affinely"
desc: "The complete charge minimum below canonical rank 320 bounds any extracted negative-exponent prelude by three clocks, excluding every such priced match."
tags: []
sources: []
id: L12444
statement: >-
  Let m>=1 and follow the unique native rational shortcut-Collatz orbit
  of 3^(-m)-1 to its first integer p_m at time tau. There is no common
  clock i at which this orbit and that of 719 have the same positive
  value with odd counts b,a satisfying -m+b=6+a, and for which
  p_m>0 has extracted canonical rank Q=(u+1)(2/3)^v<320, where
  p_m=2^e u, u odd, and v=v3(u+1). Thus every such matched negative
  power suffix fails this extracted original price R=320.
status: proved
tier: 0
depends_on: [L12435]
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:25:54Z
---

# Priced negative power exits cannot match 719 affinely

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/_proof|_proof]]: The complete charge minimum below canonical rank 320 bounds any extracted negative-exponent prelude by three clocks, excluding every such priced match.

[[theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/evidence/_index|evidence/]]: Replays all 106 canonical heads below 320 and the complete residual negative-exponent prelude domain.

***

## Standing and scope

The statement has an author-recorded proof, tier 0. No independent
adversarial review or formal verification is claimed. The full Collatz
conjecture and selection of a cheaper native donor for every fixed
ordinary source remain open. The proof states which clauses of each
dependency are used and which mathematical restrictions remain.

## Roadmap

The [complete argument](_proof.md) has no open obligation inside its stated
scope. Its role, tested failures and remaining ordinary selection gap are
developed in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_conditioned_completion|the source-conditioned completion argument]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/evidence/main.py
```

The evidence page states exactly which finite interfaces or certificates
this checks. Successful execution is not an independent proof review.
