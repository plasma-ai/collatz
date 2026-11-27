---
name: theory/models_computation/L10903_light_binary_window_selection
title: "Light selection from binary noncollision"
desc: "A computable relation-avoiding word refutes a bounded-mass supplier while leaving weighted spanning with growing mass open."
tags: []
sources: []
id: L10903
statement: |
  For every aperiodic binary word w whose length-n windows at starts
  0,...,floor(15n/2) are pairwise distinct for every sufficiently large n,
  and for every real C, there exist integers L>=1,T>=0 and a nonzero
  integer vector c supported on 0,...,T with both signed masses at most
  127, such that sum_i c_i w_(i+j) is independent of j for 0<=j<L and
  7L>log2(max(sum max(c_i,0),sum max(-c_i,0)))
      +T log2(243/128)+C.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Light selection from binary noncollision

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10903_light_binary_window_selection/_refutation|_refutation]]: A computable relation-avoiding word refutes a bounded-mass supplier while leaving weighted spanning with growing mass open.

***

This is the light supplier (LWB), with a fixed signed-mass cap. Its
refutation constructs a computable aperiodic binary word excluding even
mass floor(L/32) at every sufficiently large length in a linear span.

It is different from [[theory/models_computation/L10901_weighted_binary_window_selection/_index|L10901's last weighted spanning minimum]],
which allows growing mass and asks for a liminf along normal indices.
That statement remains open. The constructed word is not shown to come
from one infinite positive ordinary source.

## Roadmap

The word-only light supplier is refuted. The replacement must use
additional source structure or allow growing coefficient mass while
paying actual nonzero evaluation; the latter is frozen in
[[research/models_computation/source_sensitive_nonvanishing/quotient_lifts|the quotient-lift proposal]].

**Verification.** Author-recorded, tier 0. No independent examination or
Lean proof is claimed. The [refutation](_refutation.md) gives the mathematical
argument. The finite inputs and checks are retained in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the shared exact evidence]]. From the repository
root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`.
The executable checks supplement the argument; they do not construct an
infinite positive ordinary source.
