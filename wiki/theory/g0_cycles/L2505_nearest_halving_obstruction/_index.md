---
name: theory/g0_cycles/L2505_nearest_halving_obstruction
desc: >-
  L2505: nearest integral halving cannot return literal forcing in the normalized mixed balanced domain.
tags: []
sources: []
id: L2505
statement: >-
  Let a positive literal unit source have normalized balanced
  forcing f_i=2^q_i with q_i>=0, min q_i=0, and balanced labels
  epsilon_i in {1,2}, both occurring. There is no vector s of integers
  with |s_i|<=1 for which x'=(x-s)/2 has odd coordinate denominators
  and f'=(f-Ms)/2 has positive power-of-two entries.
status: proved
tier: 0
depends_on: [L2494]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2505_nearest_halving_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2505_nearest_halving_obstruction/_proof|_proof]]: Argument and scope for L2505.

***

The [proof](_proof.md) gives the argument.

**Dependency role.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] supplies the balanced
row formula. This excludes only the stated nearest-halving window.
Wider coupled corrections have a separate exact finite search in
the [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|evidence]].

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated nearest-halving obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Constructing wider coupled literal returns or a strict stabilized-norm supplier in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
