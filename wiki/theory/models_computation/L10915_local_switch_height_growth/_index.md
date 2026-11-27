---
name: theory/models_computation/L10915_local_switch_height_growth
title: "Uniform local switch-height growth"
desc: "An ordinary native root family produces unbounded jumps of the fully priced switch ratio, without refuting a global uniform bound."
tags: []
sources: []
id: L10915
statement: |
  There is a finite K such that on every complete-root native history,
  appending one edge that creates a new switch, after at least one earlier
  switch, multiplies Z=M^2/(4096^r P^3) by at most K.
status: refuted
tier: 0
depends_on: ["L10906"]
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Uniform local switch-height growth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10915_local_switch_height_growth/_refutation|_refutation]]: An ordinary native root family produces unbounded jumps of the fully priced switch ratio, without refuting a global uniform bound.

***

The ratio Z is defined using the entire primitive tuple and nonunit
product of [[theory/models_computation/L10906_boundary_run_content/_index|L10906]].
The source is unchanged before and after each compared switch.

## Roadmap

The bounded local multiplier is refuted. The counterexamples have
growing roots, so they leave USU-half and CSU-log open. A global
source-height argument remains necessary.

## Verification

Author-recorded, tier 0. No independent examination or Lean proof is claimed. The [complete argument](_refutation.md) records its exact scope. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
