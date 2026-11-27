---
name: theory/g2_divergence/L4311_primitive_prefix_pullback
title: Exact primitive content and height under prefix pullback
desc: |
  Pulling a primitive local affine form to its original integer source gains only capped two- and three-primary content, with an exact weighted surplus formula.
tags: []
sources: []
id: L4311
statement: |
  Let 2^t z_t=A z_0+E be an actual shifted shortcut 3x+1 prefix
  of one ordinary positive integer, with A=3^O, P=A/2^t,
  R=E/2^t. For any primitive integer pair (u,v), put
  L=u*z_t+v and F=(A*u,E*u+2^t*v).
  With v_p(0)=infinity inside capped valuations,
  gcd(F)=2^min(t,v2(u))*3^min(O,v3(L)).
  If L!=0, the primitive pullback satisfies
  2^v2(F_primitive(z_0))/(|F_primitive,A|+|F_primitive,B|)
  =3^min(O,v3(L))*2^v2(L)/(P*|u|+|R*u+v|).
  If L=0, then u=+/-1, v=-u*z_t and F=u*A*(1,-z_0).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:21:53Z
---

# Exact primitive content and height under prefix pullback

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4311_primitive_prefix_pullback/_proof|_proof]]: Direct coefficient gcd elimination and cancellation of its exact dyadic precision cost.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is elementary prime-by-prime elimination. No independent review or
Lean warrant is retained.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/_index|Finite evidence]]
replays the formula, zero-evaluation exclusions and both control maps.

## Roadmap

This is the exact functional needed to compare forms at moving local
sources with their original source. It supplies no useful occurrence or
height bound. The three-primary factor depends on the local evaluation,
so it cannot be replaced by the valuation of the orbit value.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/front_transport|The deletion analysis]]
retains the remaining fixed-source selection problem.
