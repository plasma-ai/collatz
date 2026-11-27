---
name: theory/models_computation/source_elimination/L13146_adjacent_one_block_minimum
title: "An adjacent native pair without a one-block response"
desc: "An exact ordinary root cutoff proves a global one-block minimum while the adjacent state decreases in one native O step."
tags: []
sources: []
id: "L13146"
statement: "For the positive ordinary N defined by the binary-lift formula in the proof, put X=2^N, n=(512X-1129)/729, x=(2^26X-131171006)/3^12 and y=x+1. Both x and y are native cut12 states from y0=(16384X-29567)/6561, at inverse clock N+26 from3^N-1. They satisfy x=1 modulo3 and y=2 modulo3. Every native E^a O^v from x, a>=0 and v>=1, ends at a value at least x; the empty word attains x and pure E words cannot decrease it. The legal right step O(y)=(2x+1)/3 is strictly below x and strictly above the unchanged original n. Thus this ordered pair has no no-larger response in the at-most-one-odd-block class. No unrestricted word or all-clock exclusion is asserted."
status: "proved"
tier: 0
depends_on: ["L13113"]
created: "2026-10-30T14:04:58Z"
updated: 2026-10-30T14:07:07Z
---

# An adjacent native pair without a one-block response

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13146_adjacent_one_block_minimum/_proof|_proof]]: An exact ordinary root cutoff proves a global one-block minimum while the adjacent state decreases in one native O step.

***

The [complete proof](_proof.md) and exact finite checks are author-recorded, tier0. No independent review, keystone or Collatz conclusion is claimed.

**Dependency role.** [[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_index|The first-integer result supplies the prescribed ordinary source and native connection to its least entry]]. The new cut12 states and cutoff are reconstructed here.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/_index|The research owner states the original-price acquisition gap and the scope of the tested repairs]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/evidence/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/evidence/_index|The evidence contract separates unrestricted proof bridges from finite panels]].

## Roadmap

The stated obstruction is complete at author standing. A source-dependent native response construction with a total original-price invariant remains open.
