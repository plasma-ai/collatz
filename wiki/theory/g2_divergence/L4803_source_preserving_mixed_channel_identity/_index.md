---
name: theory/g2_divergence/L4803_source_preserving_mixed_channel_identity
title: "Exact mixed forcing retains a second component of energy N"
desc: "A unitary root-cycle lift retains the antipodal constraint and both forcing endpoints; its minimum-energy solution differs from the actual graph by energy N per root."
tags: []
sources: []
id: L4803
statement: |
  Let (a,c) be (3,1), (3,-1), or (5,1), and let x_t be one positive
  integer orbit of T(x)=x/2 for even x and (a*x+c)/2 for odd x.
  Write n=x_0, F_N=sum_(t<N)s^t u^x_t, and define the linear operator
  L_a,c by L_a,c(u^m)=u^T(m).
  For q>=4 put Q=2^q, L=2^(q-2), and choose one primitive multiplication-by-a
  cycle u_j of Q-th roots. Put f_j=F_N(s,u_j), g_j=F_N(s,-u_j),
  (C v)_j=u_j^c v_(j+1), h=(f+g+C(f-g))/2, k=(f+g-C(f-g))/2.
  Then (f,g) to (h,k) is unitary, h_j=L_a,c F_N(s,u_j^2),
  k_j=sum_(t<N)(-1)^x_t s^t u_j^(2*x_(t+1)), and
  s h_j=F_N(s,u_j^2)-u_j^(2*n)+s^N u_j^(2*x_N).
  For fixed h the minimum-energy lift is ((h+C* h)/2,(h-C* h)/2).
  The time-integrated squared distance of the actual pair from this lift is NL.
  The actual antipodal relation g_j=f_(j+L/2) is preserved by the minimum lift,
  so it does not remove this second component.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:26:53Z
---

# Exact mixed forcing retains a second component of energy N

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4803_source_preserving_mixed_channel_identity/_proof|_proof]]: A unitary root-cycle lift retains the antipodal constraint and both forcing endpoints; its minimum-energy solution differs from the actual graph by energy N per root.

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
