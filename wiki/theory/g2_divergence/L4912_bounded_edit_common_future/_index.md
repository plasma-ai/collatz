---
name: theory/g2_divergence/L4912_bounded_edit_common_future
title: "Bounded parity edits characterize a common future"
desc: "A quantitative ordinary-integer bound makes bounded-edit supply from a fixed proper-height bank equivalent to a cheaper common future."
tags: []
sources: []
id: L4912
statement: |
  Let w_x(r) be the first r parity letters of the positive shortcut
  Collatz orbit from x. Let n,m be positive integers with disjoint
  forward orbits, and let C be an integer with max(n,m)+1<=2^C.
  If w_n(r) and w_m(s) have Levenshtein distance k, then
  max(r,s)<(5/3)(C+1)((8/5)^(k+1)-1).
  Consequently, for J(x)=2^v2(x+1)*oddpart(x+1)^9 and
  B(n)={m>0:J(m)<J(n)}, the following are equivalent:
  (a) there are a fixed k and unbounded r admitting some m in B(n)
  and s with Levenshtein distance between w_n(r),w_m(s) at most k;
  (b) some m in B(n) has a common forward state with n.
  An edit is one parity-letter insertion, deletion or substitution.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T13:03:38Z
---

# Bounded parity edits characterize a common future

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4912_bounded_edit_common_future/_proof|_proof]]: A quantitative ordinary-integer bound makes bounded-edit supply from a fixed proper-height bank equivalent to a cheaper common future.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
includes its finite computational obligations where stated. No independent
examination, grade or Lean warrant is asserted.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence/_index|exact evidence for the stated finite obligations]].
Finite fixtures do not replace the all-parameter deductions in the proof.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/_index|original-source argument]] retains the separate
cofinal acquisition, actual continuation and full-envelope obligations.
No conclusion proving or refuting L528 is claimed.
