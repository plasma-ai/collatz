---
name: theory/g2_divergence/L4801_dyadic_logarithmic_correlation_identity
title: "An exact dyadic correlation budget for logarithmic mass"
desc: "Root pairing expresses graph logarithmic mass as a terminal residue mass minus nonnegative correlated Jensen credits."
tags: []
sources: []
id: L4801
statement: |
  Let x_0,...,x_(N-1) be nonnegative integers, F_N=sum_(t<N)s^t u^x_t,
  M_N=integral log(1+|F_N|^2), and define
  A_(q,r)(s,u)=sum_(t<N,x_t=r mod 2^q) s^t u^((x_t-r)/2^q),
  B_q=integral log(1+sum_(r<2^q)|A_(q,r)|^2).
  Writing E_r=A_(q+1,r), O_r=A_(q+1,r+2^q), put
  H=1+sum_r(|E_r(s,v)|^2+|O_r(s,v)|^2),
  Z=2 Re(sqrt(v) sum_r O_r(s,v) conjugate(E_r(s,v))),
  J_q=-(1/2) integral log(1-Z^2/H^2).
  Then J_q>=0, B_q=B_(q+1)-J_q, and M_N=B_Q-sum_(q<Q)J_q.
  If the x_t are distinct and 2^Q>max_t x_t, B_Q=log(N+1), and all J_q for q>=Q vanish.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:26:53Z
---

# An exact dyadic correlation budget for logarithmic mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4801_dyadic_logarithmic_correlation_identity/_proof|_proof]]: Root pairing expresses graph logarithmic mass as a terminal residue mass minus nonnegative correlated Jensen credits.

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
