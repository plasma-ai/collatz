---
name: theory/g2_divergence/L4910_nine_paid_companion_envelopes
title: "Nine paid companions can all have large full envelopes"
desc: "Nine literal sources paid at one shallow present-dominated original have unbounded minimum full output envelope."
tags: []
sources: []
id: L4910
statement: |
  For the positive shortcut Collatz map define d,D as in L4909 and
  J(x)=2^d(x)*oddpart(x+1)^9. Set R=59049, M=1003833,
  A=305021877. For every integer H>=1024 let c_H be the odd
  representative of 2^(-H) modulo M in [1,2M), put
  q_H=c_H*2^H-A, n_H=(2048q_H+1213)/4131, and
  m_{H,i}=(272n_H-419)/243+2^15*i for 0<=i<=8.
  These are positive integers, n_H=71071 mod497664 and n_H=1 mod3,
  d(n_H)=5, D(n_H)=15, d(m_{H,i})=6, and
  J(m_{H,i})<J(n_H)/64. Each m_{H,i} follows the literal word
  111111010100110 to q_H+R*i at time 15. Nevertheless
  min_{0<=i<=8} D(q_H+R*i)>=3H-925.
status: proved
tier: 0
depends_on: [L4909]
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T13:03:38Z
---

# Nine paid companions can all have large full envelopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4910_nine_paid_companion_envelopes/_proof|_proof]]: Nine literal sources paid at one shallow present-dominated original have unbounded minimum full output envelope.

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
