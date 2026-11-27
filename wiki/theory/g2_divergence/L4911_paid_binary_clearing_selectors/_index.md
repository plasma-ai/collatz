---
name: theory/g2_divergence/L4911_paid_binary_clearing_selectors
title: "Paid binary clearing with bounded and growing cofactors"
desc: "A literal paid full-envelope-zero selector has a convergent high-precision regime and a growing-cofactor regime."
tags: []
sources: []
id: L4911
statement: |
  For the positive shortcut map put d,D as in L4909 and
  J(x)=2^d(x)*oddpart(x+1)^9. Let n>=2^55 satisfy
  n=71071 mod497664, b=floor(log2 n), R=59049,
  q=(4131n-1213)/2048. For any integer K with
  ceil((3b+9)/5)<=K<=b-20, let 0<=i<2^K solve q+Ri=0 mod2^K,
  and set m=(272n-419)/243+2^15*i, y=q+Ri, u=y/2^K.
  Then m is a positive integer of depth six, d(n)=5,
  J(m)<J(n)/32, T^15(m)=y by the literal word111111010100110,
  T^(15+K)(m)=u, D(y)=0, and
  2^(b+1-K)<u<2^(b-K+3). If K=b-20, every such m reaches 1.
  If K=ceil((3b+9)/5), then u tends to infinity as n tends to infinity
  through the stated cylinder. These are separate original sources, not a
  cofinal output theorem at one fixed source.
status: proved
tier: 0
depends_on: [L4909]
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T13:03:38Z
---

# Paid binary clearing with bounded and growing cofactors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4911_paid_binary_clearing_selectors/_proof|_proof]]: A literal paid full-envelope-zero selector has a convergent high-precision regime and a growing-cofactor regime.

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

**Dependency roles.** [[theory/g2_divergence/L4909_full_depth_envelope_certificates/_index|L4909 supplies the full-depth cutoff and even-head identity]].
