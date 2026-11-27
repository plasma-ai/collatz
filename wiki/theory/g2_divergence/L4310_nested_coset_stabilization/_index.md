---
name: theory/g2_divergence/L4310_nested_coset_stabilization
title: Fixed-front nested combs stabilize to one coset's tails
desc: |
  Four integer divisor sequences stabilize; subsequent bank extensions select dyadic tails of one full genuine coset, with an exact limiting primitive optimum.
tags: []
sources: []
id: L4310
statement: |
  Let z_t be one ordinary positive shifted shortcut 3x+1 orbit.
  Suppose distinct values at cuts tau_0<tau_1<t_1<t_2<... satisfy
  v2(z_(tau_0)-z_(tau_1))=k,
  v2(z_(tau_1)-z_(t_j))=k'>k and
  v2(z_(t_i)-z_(t_j))>k' for i!=j.
  Set B_n=(tau_0,tau_1,t_1,...,t_n), N_n=t_n, n>=2.
  At scale 2^N_n let d_n and d_del,n be the positive genuine
  multiplier generators before and after deleting tau_0; let g_n
  and g_del,n be their positive value-difference gcds.
  These four sequences eventually stabilize, with d_n,d_del,n odd.
  After stabilization q=g_del*d_del/(g*d)>0 has v2(q)=e=k'-k,
  and the genuine singleton residues satisfy
  r_n=2^(N_(n+1)-N_n)*r_(n+1) modulo q.
  Fix a stabilized bank with terminal scale N_*, and write its full
  genuine first-failure coset as F_y=a(1,-z_0)+epsilon*y*W_*,
  y in r_*+qZ, as in L4308. At any later scale N_*+Delta,
  the complete image is exactly the subset of these F_y with
  2^(e+Delta) dividing y. If m_* is the least positive odd part
  of abs(F_y(z_0))/gcd(F_y) over nonzero evaluations, and
  Q(B)=sup 2^v2(F_primitive(z_0))/(|A_primitive|+|B_primitive|),
  then Q(B_n) is eventually nonincreasing and converges to
  W_*(z_0)/((|W_*A|+|W_*B|)*m_*).
  No bound on the last stabilization time or on moving front cuts
  is asserted.
status: proved
tier: 0
depends_on: [L4308]
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:21:53Z
---

# Fixed-front nested combs stabilize to one coset's tails

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4310_nested_coset_stabilization/_proof|_proof]]: A proof using odd genuine generators, residue transport, a fixed content modulus and a uniform height error estimate.

***

**Standing.** Author-recorded proof, tier 0; no independent review or
Lean warrant. The [proof](_proof.md) keeps every prime of content and
the full original prefixes.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/_index|Finite evidence]]
checks nested-bank transport and a completely optimized example.
Finite plateaus do not certify the final stabilization of an infinite
history; that conclusion uses the divisor argument.

## Roadmap

This closes repeated extension with two fixed front cuts. It leaves
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/_index|the moving-bank height selection]]
open. Adding cuts before stabilization can substantially change the
coset. The result says nothing uniform about how long that can take.
