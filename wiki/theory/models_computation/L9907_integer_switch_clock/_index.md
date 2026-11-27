---
name: theory/models_computation/L9907_integer_switch_clock
title: "An integer switch clock pays every compatible block edge"
desc: "A high-resolution binary height restores a positive switching margin; the signed clock has no proved uniform lower bound."
tags: []
sources: []
id: "L9907"
statement: "For positive integers t, let its predecessor be (128t+d)/243 when the unique d in {8,9} making this integral exists. Let B(t) be the number of successive predecessors and r(t) the number of digit changes in that history ordered from its root to t, with r=0 for histories of length zero or one. These functions are total. The integer R(t)=bitlen(t^100)-200B(t)+105r(t) satisfies R(t)-R(t')>=2 whenever 128t'=243t-d with d in {8,9} and t,t'>0 integers. No common lower bound for R is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:57:18Z
---

# An integer switch clock pays every compatible block edge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9907_integer_switch_clock/_proof|_proof]]: Unique decreasing predecessors define a finite history, and an exact power inequality bounds the height increment.

***

**Statement.** For positive integers t, let its predecessor be (128t+d)/243 when the unique d in {8,9} making this integral exists. Let B(t) be the number of successive predecessors and r(t) the number of digit changes in that history ordered from its root to t, with r=0 for histories of length zero or one. These functions are total. The integer R(t)=bitlen(t^100)-200B(t)+105r(t) satisfies R(t)-R(t')>=2 whenever 128t'=243t-d with d in {8,9} and t,t'>0 integers. No common lower bound for R is asserted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
and uses no termination premise. The quantity is integer-valued but signed;
its common lower bound remains open. There is no natural global rank,
independent examination, Lean construction, or proof of GE_bin.

[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/switch_arithmetic|The switch-arithmetic route states the exact missing lower bound]]
and the failures of two alternative switching budgets.
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/block_words|The native block arithmetic identifies this partial map with the interior of GE_bin chains]].

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py --part switch_words`
from the repository root. The finite minimum in that replay is not a
uniform bound over all positive integers.

## Roadmap

The payment statement is closed at author standing. Proving a common
lower bound is a separate open sufficient condition for GE_bin.
