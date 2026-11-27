---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/formal_controls
title: Formal and topological scope controls
desc: |
  Exact first tests of pd-boundary, real-tail confinement and shadow-frequency shortcuts, without positive-integer realization claims.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Formal and topological scope controls

***

Formal tapes must remain separate from positive integer histories.
[[theory/g2_divergence/L4326_formal_h2_tail_interval/_index|L4326 gives a full interval of real tail values at shallow pd starts]];
even a fixed proper closed fractional window fails on that formal H2 class.
[[theory/g2_divergence/L4327_formal_no_h2_zero_liminf/_index|L4327 gives no-H2 tapes of lower one-frequency zero]];
the full shadow cover alone supplies no positive lower-frequency bound.
Their proofs and exact first tests are retained with these claims.

## Topological pd boundaries

In binary sequence space let P_d consist of tapes whose initial one-run
has exact finite length d and for which every future run length d_h obeys
3*d_h-2h<=3d. The initial condition is a clopen cylinder, and each forbidden
future finite run defines an open cylinder. Thus P_d is closed.

Given any finite prefix of a member of P_d, choose a later position h and
extend with a run of floor(d+2h/3)+1 ones. This preserves the prefix but
violates the pd inequality. Hence P_d has empty interior. Every member is
therefore a boundary point, and the finite union of P_d for d<=V is also
closed with empty interior. Boundary membership alone supplies no new
arithmetic constraint.

Topological adjacency is not arithmetic adjacency of positive integers.
For instance z=4 is globally pd of depth two, while both adjacent integers
3 and 5 have every future depth at most one. Their complete convergent
orbits are checked in `util/formal_controls.py`. Thus mere boundary
membership does not imply a nearby integer violating the future depth
threshold. A different modular-neighbour criterion would need its own
definition and bridge to the fixed source.

These arguments reject only the stated formal or topological shortcuts.
They do not refute a divergence-conditioned replacement using the
positive-source growth inequality, nor identify a real tail with a
two-adic completion. No such replacement is proved here.
