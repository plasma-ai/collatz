---
name: theory/models_computation/L10910_bounded_run_noncollision_words
title: "Computable bounded-run words without early collisions"
desc: "Bounded runs do not force close repeated windows: a computable binary word avoids all early collisions at every length at least 64."
tags: []
sources: []
id: L10910
statement: |
  There exists a computable infinite binary word w with no 000 or 111
  such that, for every integer n>=64 and every 0<=i<j<=floor(15n/2),
  the length-n words starting at i and j differ. The word is aperiodic.
  This is a statement about words, without an ordinary integer source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Computable bounded-run words without early collisions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10910_bounded_run_noncollision_words/_proof|_proof]]: Bounded runs do not force close repeated windows: a computable binary word avoids all early collisions at every length at least 64.

***

Windows may overlap. The conclusion is simultaneous at every n>=64,
not only a sparse sequence of lengths. It refutes a bounded-run,
word-only supplier of the close repetitions needed by the native
source comparison.

## Roadmap

The word-level construction is complete. The distinct question of an
integrality-forced repetition property remains open; see
[[research/models_computation/source_sensitive_nonvanishing/complexity_limits|the exact repetition price]].

## Verification

Author-recorded, tier 0. No independent examination or Lean proof is claimed. The [complete argument](_proof.md) records its exact scope. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
