---
name: theory/g2_divergence/L9402_fixed_prefix_certificate_price
title: "Fixed-prefix lifts cannot buy arbitrarily many useful depth certificates"
desc: "On a fixed ordinary prefix ray, the original-floor and terminal-height costs bound every nonmerged lift that can pay a common-window certificate."
tags: []
sources: []
id: L9402
statement: |
  Fix positive integers n0>m0 and a time t>=0 for their shortcut
  3x+1 orbits. Let a=3^q_x(t), c=3^q_y(t),
  b=T^t(n0)>0, d=T^t(m0)>0. The lifted originals
  n_z=n0+2^t z, m_z=m0+2^t z, z>=0 integer, have the same
  length-t parity prefixes and current states x_z=az+b, y_z=cz+d.
  Put K=|a-c|+|b-d|. If K=0 all these states are merged.
  Otherwise put eta=min(1,c/a,d/b)>0. For a nonmerged lift,
  let L=v2(|x_z-y_z|). Fix V>=0. If some 0<=s<L has
  T^j(x_z)>=n_z for 0<=j<=s and
  (T^s(y_z)+1)^3<=2^(V+2s), then, for z>=1,
  z<=4*2^V*K^2/(eta*2^t)^3. In particular only finitely many
  nonmerged lifts on this fixed ray can meet these conditions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:10:19Z
---

# Fixed-prefix lifts cannot buy arbitrarily many useful depth certificates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9402_fixed_prefix_certificate_price/_proof|_proof]]: On a fixed ordinary prefix ray, the original-floor and terminal-height costs bound every nonmerged lift that can pay a common-window certificate.

***

**Standing.** Author-recorded proof, tier 0; no independent or
formal warrant. The [proof](_proof.md) retains the new original's price
for each lifted pair.

**Construction role.** This bounds a proposed way of buying the
terminal condition of
[[theory/g2_divergence/L9401_finite_agreement_depth_certificate/_index|the common-window consumer]].
It does not exclude variable prefix lengths, unbounded levels or
renewal on one existing ordinary pair.

## Roadmap

The fixed-ray bound is proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/common_windows|paid-window construction retains exact lifts that lose their new original floor before paying the certificate]].
No general ordinary-transport obstruction follows.
