---
name: theory/g2_divergence/L4756_periodic_endpoint_immediate_exits
title: Three periodic endpoint families with immediate exits
desc: Uniform low dyadic residues force the first future block out of D in three explicit repeated-past progressions.
tags: []
sources: []
id: L4756
statement: |
  Put D={z>=4:v_2(z) in {2,3}} and f_d(z)=(3^d*z+2^d)/2^(d+1).
  For each word w on {2,3}, define T_w=sum(d+1), O_w=sum(d),
  E_empty=0 and E_wd=3^d*E_w+2^(T_w+d). For a nonempty u,
  put t=T_u, o=O_u, Q=3^o-2^t, and
  Y_n=(C*3^(n*o)-E_u)/Q. In each of the three progressions
  (u,C,n)=(23,76,15+44*j), (233,2512,33+47*j),
  (233,2044,37+47*j), for every integer j>=0,
  Y_n is a positive integer in D and its first P5 block exits D.
  Thus fut(Y_n)=0, where fut counts the time of complete blocks
  whose endpoints stay in D and does not count the exiting block.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:41:20Z
updated: 2026-12-09T08:08:24Z
---

# Three periodic endpoint families with immediate exits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4756_periodic_endpoint_immediate_exits/_proof|_proof]]: Exact modular powers establish integrality and constant low residues, followed by one literal block calculation.

***

**Standing.** Author-recorded proof, tier 0; no independent review or
Lean warrant. The statement excludes full P5 joint hits at these
endpoints, but does not exclude a later return to D.

The [proof](_proof.md) uses one fixed progression in each row and a
uniform modular identity, rather than extrapolating from a finite cover.
The roots R_n=(C2^(nt)-E_u)/(3^o-2^t) are positive integers and
lead to Y_n through the prescribed repeated past. The statement does not
assert that every such endpoint is a literal first boundary.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/parameter_covers|parameter covers]]
retain three other progressions and check six literal boundary fixtures,
including their distinct time-to-odd ratios. No unrestricted boundary
coverage follows from these three families.

## Roadmap

The stated immediate-exit modular identities on three repeated-past progressions are closed at author standing (tier 0; no independent review or Lean formalization). Excluding later returns to $D$ and covering general boundary families in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/parameter_covers|the parameter-covers note]] remain open.
