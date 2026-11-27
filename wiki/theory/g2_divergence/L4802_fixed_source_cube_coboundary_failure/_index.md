---
name: theory/g2_divergence/L4802_fixed_source_cube_coboundary_failure
title: "A complete integer source has no integrable pure cube-corrector"
desc: "The time-averaged transfer debt of the fixed source 16 has zero mean and a nonzero cube-fixed-point obstruction, forcing a nonzero innovation in its additive repair."
tags: []
sources: []
id: L4802
statement: |
  For the shortcut orbit of 16 set
  F(s,u)=u^16+s u^8+s^2 u^4+s^3 u^2 and
  H(s,u)=u^8+s u^4+s^2 u^2+s^3 u.
  Let b(s,u)=log(1+|H(s,u)|^2)-log(1+|F(s,u)|^2)
  and f(u)=integral_s b(s,u). Then integral_u f=0, f(-1)>2/5,
  and there is no C in L1(T) with f(u)=C(u)-C(u^3) almost everywhere.
  There is likewise no joint L1(T^2) corrector for b.
  For P h(u)=(1/3)sum_(v^3=u)h(v), U h(u)=h(u^3), the uniformly convergent
  series A=sum_(j>=1)P^j f gives D=f+A-U A with P D=0 and D nonzero.
  Thus ||sum_(j<k) U^j D||_2^2=k||D||_2^2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:26:53Z
---

# A complete integer source has no integrable pure cube-corrector

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4802_fixed_source_cube_coboundary_failure/_proof|_proof]]: The time-averaged transfer debt of the fixed source 16 has zero mean and a nonzero cube-fixed-point obstruction, forcing a nonzero innovation in its additive repair.

***

**Standing.** Author-recorded proof, tier 0; no independent examination
or formal verification is claimed. This is a scoped result for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/_index|same-source mixed logarithmic construction]],
not a proof or refutation of its uniform estimate or of L528.

The [proof](_proof.md) gives the exact hypotheses and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|local evidence]] records the finite
arithmetic controls and any required interval calculation separately
from the infinite reasoning.

## Roadmap

The stated proposition is complete at author standing. Its application
to the uniform mass supplier remains open on the linked research page.
