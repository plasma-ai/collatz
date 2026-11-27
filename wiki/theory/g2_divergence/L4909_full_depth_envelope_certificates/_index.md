---
name: theory/g2_divergence/L4909_full_depth_envelope_certificates
title: "Finite certificates for the full depth envelope"
desc: "Positive ternary growth gives a finite full-envelope cutoff and an exact even-head identity."
tags: []
sources: []
id: L4909
statement: |
  For T(x)=x/2 on even positive integers and T(x)=(3x+1)/2 on odd
  positive integers, put d(x)=v2(x+1) and
  D(x)=max_{s>=0}(3d(T^s x)-2s). This maximum is finite and attained,
  and D(x)<=3 log2(x+1). For every k>=0 and positive integer u,
  D(2^k u)=max(0,D(u)-2k). In particular (u+1)^3<=2^(2k)
  implies D(2^k u)=0. More generally, if B is the maximum observed
  score through clock t on an orbit from n, and x=T^t(n) satisfies
  (x+1)^3<=2^(2t+B), then D(n)=B.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T13:03:38Z
---

# Finite certificates for the full depth envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4909_full_depth_envelope_certificates/_proof|_proof]]: Positive ternary growth gives a finite full-envelope cutoff and an exact even-head identity.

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
