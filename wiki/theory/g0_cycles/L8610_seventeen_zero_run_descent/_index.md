---
name: theory/g0_cycles/L8610_seventeen_zero_run_descent
desc: "A three-state count transfer gives strict ordinary descent when every zero run ends at label one."
tags: []
sources: []
id: L8610
statement: |
  Put R_s=(1^s,2,2), for s in {0,1,2}. Suppose the primitive
  exponent word of a positive ordinary odd 3x+1 cycle is a cyclic
  concatenation of these blocks, and its label word is a nonempty
  cyclic concatenation of 1, 2 and 0^c1, with c>=1. The three-state
  literal construction in the proof gives a positive nontrivial
  ordinary target with the same presented counts K,A. Each generator
  1 loses one exponent above one, each generator 2 loses none, and
  each generator 0^c1 loses three. A positive closed source in this
  language necessarily contains a label one, so the target's primitive
  rank (A-K, number of exponents above one) strictly decreases.
  The same construction on a positive rational source has reduced
  denominator dividing the source's reduced denominator. In particular
  the displayed V7 source has a primitive target of counts (58,92)
  with 24 rather than 34 exponents above one. No coverage of arbitrary
  paired source words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:15:00Z
updated: 2026-10-27T23:02:02Z
---

# theory/g0_cycles/L8610_seventeen_zero_run_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8610_seventeen_zero_run_descent/_proof|_proof]]: Seven affine identities, arbitrary zero-run composition, full-conductor integrality and original primitive rank.

[[theory/g0_cycles/L8610_seventeen_zero_run_descent/evidence/_index|evidence/]]: Exact replay of the seven identities, arbitrary-run generators, V7 target and native cycle controls.

***

**Standing.** Author-recorded proof and exact executable checks, tier 0.
There is no independent examination or whole-pillar conclusion.

The construction uses slope class seventeen and seven explicit edges.
It supplies the [non-one return argument](../../../research/g0_cycles/nonone_returns/_index.md)
with a closed family covering arbitrary mixtures of labels one and two,
and arbitrarily long zero runs provided each ends at label one.
This is a conditional ordinary descent, not an exhibited nontrivial
ordinary cycle.

The rational fixture V7 is rejected by the specific components in
[[theory/g0_cycles/L2934_paired_count_transfer_component/_index|the eight-state count-transfer construction]]
and
[[theory/g0_cycles/L2930_paired_phase_state_descent/_index|the phase-state construction with slope class twenty-nine]].
Its accepted target here does not change either dictionary's rejection.
These components cannot be spliced by a uniform affine identity because
the slope class modulo powers of two and three is invariant.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8610_seventeen_zero_run_descent/evidence/main.py
```

## Roadmap

The stated restricted-language construction is complete at author standing.
Zero runs followed by label two, arbitrary paired coverage and the
ordinary cyclic selector remain open in the linked research argument.
