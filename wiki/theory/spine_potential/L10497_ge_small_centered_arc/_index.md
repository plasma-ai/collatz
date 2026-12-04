---
name: theory/spine_potential/L10497_ge_small_centered_arc
title: "A smaller centered arc excludes rational-power orbits"
desc: "An elementary eight-pattern exclusion for a smaller centered arc."
tags: []
sources: []
id: L10497
statement: |
  For every nonzero real eta, there are infinitely many n>=0 such that
  ||eta(243/128)^n||>4/1215, where ||.|| denotes distance to the nearest
  integer. This excludes the closed centered arc of width 8/1215, not
  the width 2/243 required for the all-coset binary recurrence exclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# A smaller centered arc excludes rational-power orbits

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10497_ge_small_centered_arc/_proof|_proof]]: An elementary eight-pattern exclusion for a smaller centered arc.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

The smaller-arc result forces recurring finite patterns but supplies no growing-length fit or height-controlled form for GE_bin.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
