---
name: theory/g2_divergence/native_remainder/L9162_reduced_shadow_transport
title: L9162 Fully reduced shadows follow both literal integer branches
desc: The actual rational shadow has an exact reduced numerator, odd denominator and exit congruence; its odd reset retains the unpaid valuation.
tags: []
sources: []
id: L9162
statement: |
  Let S(z)=3z/2 for even z and S(z)=(z+1)/2 for odd z. Fix ordinary
  integers r,R>=2, z(t)=S^t(r), Y(t)=S^t(R), and
  k(t)=O_z(0,t)-O_Y(0,t), where O counts even states before the endpoint.
  Put Q=3^max(-k,0), P=13Qz-128*3^max(k,0)Y, g=gcd(|P|,13Q),
  n=P/g, d=13Q/g, and a=n/d. Then n/d is fully reduced, d is odd,
  z-a=(128/13)3^kY, and v2(z-a)=7+v2(Y). For the actual branch bits
  b=1_{z even}, e=1_{Y even}, k'=k+b-e, the next shadow is
  a'=S(a)-(64/13)3^k'(1-e), using S on odd-denominator rationals.
  Its full reduction is given by the same gcd formula at the next clock.
  The native words of z and a agree for exactly 7+v2(Y) letters.
  If z(t) has an infinite continuation in the language formed by
  M_0=1101110 and M_1=1110110, starting at phase h=t mod 7, its
  shadow's legal exit length L_h(a) is at least 7+v2(Y), with equality
  unless h+7+v2(Y) is congruent to 2 modulo 7. At that choice position
  there is no asserted finite upper bound for the additional legal length.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:36:24Z
---

# L9162 Fully reduced shadows follow both literal integer branches

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9162_reduced_shadow_transport/_proof|_proof]]: Full rational reduction preserves the exact ordinary-output congruence and exposes the branch-dependent reset.

***

The [[theory/g2_divergence/native_remainder/L9162_reduced_shadow_transport/_proof|proof]]
also identifies the off-block coordinate used by L9156 and the exact
odd-output reset. A finite source guard supports only comparisons inside
that guard.

**Standing.** Author-recorded, tier 0. The proof and finite controls have
no independent examination or formal verification. This is an identity
and exit comparison, not a source-paid upper cancellation estimate.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/reduced_shadow_renewal/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

**Research role and roadmap.** The
[[research/g2_native_remainder/reduced_shadow_renewal/coupling|joint renewal argument]]
keeps the unbounded count, height and product obligations on this same pair.
