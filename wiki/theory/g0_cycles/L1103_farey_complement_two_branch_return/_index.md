---
name: theory/g0_cycles/L1103_farey_complement_two_branch_return
title: "The complementary Farey window need not have two return types"
desc: "The exact return map at A=27,K=17 has three accumulated shortcut/odd-step types and retains the original monodromy."
tags: []
sources: []
id: "L1103"
statement: "For every coprime pair K<A<2K with A/K>log_2(3), let Ah-Ku=1 with 1<=h<K and assume u/h<log_2(3). The first return of r -> r+A mod K to the window {0,...,K-h-1}, assigning to each step from r the shortcut length floor((r+A)/K), has at most two distinct accumulated (shortcut length, number of steps) pairs."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# The complementary Farey window need not have two return types

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1103_farey_complement_two_branch_return/_refutation|_refutation]]: Complete author argument with its hypotheses, controls, and remaining scope limits.

[[theory/g0_cycles/L1103_farey_complement_two_branch_return/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks, with finite scope explicit.

***

## Statement

For every coprime pair K<A<2K with A/K>log_2(3), let Ah-Ku=1 with 1<=h<K and assume u/h<log_2(3). The first return of r -> r+A mod K to the window {0,...,K-h-1}, assigning to each step from r the shortcut length floor((r+A)/K), has at most two distinct accumulated (shortcut length, number of steps) pairs.

## Standing and scope

Author-recorded refutation, tier 0. No independent verification or Lean warrant is asserted.
The argument is in [_refutation.md](_refutation.md).

The counterexample concerns this particular window, not every Euclidean
induction interval. Keeping all three branches repairs the return map,
but grouping alone preserves the full product 3^K/2^A and its conductor.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1103_farey_complement_two_branch_return/evidence/main.py
```

The entry point re-executes the geometry checks in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
Finite checks have the stated scope and do not replace the unbounded deductions.

## Roadmap

The stated refutation has no remaining mathematical obligation.
[[research/g0_cycles/integer_cycle_divisibility/_index|The whole-cycle sketch]]
still lacks a uniform operation preserving positive integer closure.
