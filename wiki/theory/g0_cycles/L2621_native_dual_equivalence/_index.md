---
name: theory/g0_cycles/L2621_native_dual_equivalence
desc: Below one third of the graph modulus, native-cycle absence is equivalent to a sharp capacity certificate with total charge below two.
tags: []
sources: []
id: L2621
statement: |
  For dyadic d, a graph vertex L<4d, and S_L from L2614 with
  the sharp rational weight of L2617, S_L has no literal native cycle
  if and only if there are rational beta>=0 and p with U(beta,p)<2.
  When no native cycle exists, beta=48*max(1,|S_L|)/7 and rational
  p can achieve U=0. Every nontrivial positive integer odd cycle embeds
  natively at a sufficiently large dyadic scale. Hence the restricted
  uniform certificate assertion is equivalent to L526.
status: proved
tier: 0
depends_on: [L2614, L2617]
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2621_native_dual_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2621_native_dual_equivalence/_proof|_proof]]: Native cycles are exactly the obstruction to a sharp capacity certificate below one third of the graph modulus.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [proof](_proof.md) gives the conventions, argument and scope.

**Dependency roles.** [[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614 supplies the graph and capacity inequality]]; [[theory/g0_cycles/L2617_summable_unit_weight/_index|L2617 supplies native negative cost and the nonnative positive-carry margin]].

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered-capacity sketch]]
states the full route, controls and exact remaining gap. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|evidence entry point]]
reconstructs the finite instances with exact arithmetic.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py
```

Read the proof as well: the finite checks do not replace its universal deductions.

## Roadmap

The equivalence and explicit conditional multiplier are proved. A uniform potential construction remains the whole native-cycle gap; this result does not supply one.
