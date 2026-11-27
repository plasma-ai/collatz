---
name: theory/g2_divergence/L9406_nonpositive_level_amplitude_trap
title: "Nonpositive-level integer amplitude trapping"
desc: "An integer parity slack traps relative amplitude until positive-level exit, but neither capture coverage nor control after exit follows."
tags: []
sources: []
id: L9406
statement: |
  Let a>=3 be odd, h=1/(a-2), and T_a(z)=z/2 for even z,
  (az+1)/2 for odd z. For positive integers x,y and integer k<=0,
  put Q=a^k(y+h)/(x+h), e=x mod2, delta=y mod2,
  x'=T_a(x), y'=T_a(y), k'=k+e-delta.
  If Q<=1 then a^k'(y'+h)/(x'+h)<=1.
  Thus on one actual positive integer pair, a Q<=1 state with k<0
  keeps Q<=1 until and including the first subsequent k>0 state,
  or forever if no such state occurs. No capture or exit bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:08:25Z
updated: 2026-10-28T20:56:13Z
---

# Nonpositive-level integer amplitude trapping

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9406_nonpositive_level_amplitude_trap/_proof|_proof]]: Four shifted branch cases isolate the ordinary integer parity slack.

***

**Standing.** Author-recorded proof, tier 0; no independent or Lean warrant.
The [proof](_proof.md) uses integer parity in the source-odd/output-even case.
It applies also to positive five and supplies no positive-three recurrence law.

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_returns|The paid-return sketch retains a source-preserving positive exit and the missing original-history bound]].
[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_index|The proposed bound after positive exit is false on original-paid pairs]].
This does not affect the one-step trap proved here.

**How to verify.** Read the four branch cases in the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared exact evidence]], whose local tests and native controls do not infer a universal supplier.

## Roadmap

The one-step statement is proved. Capture coverage and positive excursions
remain construction obligations, outside this claim.
