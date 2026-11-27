---
name: theory/g2_divergence/L4671_finite_carry_transfer
title: Finite carry states and conditional H2 transfer
desc: Two conditional depth-envelope estimates for globally finite states or cofinal nonzero-state
  returns of one fixed pair.
tags: []
sources: []
id: L4671
statement: 'Let x_t,y_t be fixed positive integer shortcut Collatz orbits,

  Delta_t=O_y(t)-O_x(t), and b_t=y_t+1-(43/64)3^Delta_t(x_t+1).

  Write d(v)=v2(v+1) and D(v)=sup_(s>=0)(3d(T^s(v))-2s).

  If (Delta_t,b_t) lies in a finite set F at every clock, then

  D(y_t)<=D(x_t)+5|F| for every t; divergent H2 input gives divergent

  H2 output. Alternatively suppose these states lie in a finite set F

  of N states with nonzero intercepts at increasing clocks t_i only.

  Put E_i=sup_(j>=i)(6(N+1)(t_(j+1)-t_j)-2(t_j-t_i)). Then

  D(y_(t_i))<=3E_i/4. Divergent input and finite liminf E_i again give

  divergent H2 output, without constraints between the selected clocks.'
status: proved
tier: 0
depends_on:
- L4506
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T18:21:31Z
---

# Finite carry states and conditional H2 transfer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4671_finite_carry_transfer/_proof|_proof]]: Complete binary and ternary guards and the no-repetition bound inside an output odd run.

***

All proofs and computations on these pages are author-recorded, tier 0.
No independent review or formal verification is asserted. A theorem whose
hypotheses include a carry-return condition proves the conditional implication
only; none of these pages supplies that condition for every divergent H2 orbit.


Read the [complete argument](_proof.md) for the exact hypotheses and scope.
\n**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 turns cofinally bounded full depth envelopes into H2]].

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter places this result among ordinary positive-orbit obstructions]].

## How to verify

Read the proof. The [[theory/g2_divergence/L4673_paid_translate_bank_escape/evidence/_index|shared exact evidence]] replays the specified
finite guards, cycles, prices and positive completions. It does not replace
the quantified deductions in the proof or supply an infinite input orbit.

## Roadmap

The stated result is complete at author standing. The
[[research/g2_original_source_carry/_index|original-source sketch separates the proved consumers from the missing arbitrary-H2 recurrence and complete gap bound]].
