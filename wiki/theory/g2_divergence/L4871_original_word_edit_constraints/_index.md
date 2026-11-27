---
name: theory/g2_divergence/L4871_original_word_edit_constraints
title: "Whole-original constraints on equal-weight parity edits"
desc: "Exact common-future prices force an early changed bit and an even final displacement; a signature excludes every same-clock same-weight descent from 27."
tags: []
sources: []
id: L4871
statement: |
  For shortcut 3x+1, let a positive ordinary n have a length-L parity
  word w with s ones at k_1<...<k_s, positions starting at zero.
  For another length-L weight-s word w_prime at positions k_prime_i,
  the unique rational source with the same endpoint is
  m=n-sum_i((2^k_prime_i-2^k_i)/3^i).
  If m is positive integral, its actual word is w_prime and its L-step
  endpoint equals that of n. If the words differ and m is integral,
  the largest moved odd index has an even displacement; hence an edit
  whose nonzero displacements are all +1 or -1 is nonintegral.
  Any smaller positive integer original sharing the first j parity bits
  with n must satisfy 2^j<n, regardless of later clocks or weights.
  There is no m with 0<m<27 having an equal-length, equal-weight
  common-future prefix with 27, at any length. In contrast, 23547 and
  256 have length-40 weight-16 prefixes meeting at 1, with all sixteen
  ones of the second word strictly later than their counterparts.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# Whole-original constraints on equal-weight parity edits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4871_original_word_edit_constraints/_proof|_proof]]: Exact edit formulas, early-prefix and final-digit constraints, and complete-history controls.

[[theory/g2_divergence/L4871_original_word_edit_constraints/evidence/_index|evidence/]]: Deterministic finite domains, exact controls and limits of the mathematical checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated result at its explicit hypotheses. No independent examination or L528 proof is claimed.

**Dependency roles.** The proof uses only the exact finite-word affine formula and the retained complete histories of the integers 1 through 27. [[theory/g2_divergence/L4868_single_odd_move_original_price/_index|L4868 treats the distinct one-letter availability problem]]; it is context rather than a premise.

## Roadmap

The stated result is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] keeps actual occurrence, complete timing and the escaping-lag branches separate. No strictly weaker keystone is claimed.

## How to verify

Read the exact statement and [proof](_proof.md). From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4871_original_word_edit_constraints/evidence/main.py
```

The [[theory/g2_divergence/L4871_original_word_edit_constraints/evidence/_index|evidence scope]] states the exact finite domain and its limits.
