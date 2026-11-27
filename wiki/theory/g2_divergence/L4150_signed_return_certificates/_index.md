---
name: theory/g2_divergence/L4150_signed_return_certificates
title: "Signed return certificates at the original seed"
desc: "Constant weighted deposit columns give an exact original-seed divisibility, with full scalar content and explicit nonvanishing conditions."
tags: []
sources: []
id: L4150
statement: |
  Let a finite alphabet of shortcut 3x+1 parity words have common length
  L>=1, odd count O, P=3^O, Q=2^L, and transformed deposits e_x.
  Suppose K words of m>=1 letters occur, with overlaps allowed, at times
  t_i of one positive integer orbit in z=x+1 coordinates. If integers
  gamma_i and kappa satisfy sum_i gamma_i e_(i,r)=kappa for every r<m,
  then Q^m divides N=(P-Q)sum_i gamma_i z_(t_i)+kappa.
  Write 2^t_i z_(t_i)=3^o_i z_0+E_i and t_*=max_i t_i. Then
  A=(P-Q)sum_i gamma_i 3^o_i 2^(t_*-t_i) and
  B=(P-Q)sum_i gamma_i E_i 2^(t_*-t_i)+kappa 2^t_*
  satisfy A z_0+B=2^t_* N. If (A,B)!=(0,0), put g=gcd(A,B),
  a=A/g, b=B/g and M=max(0,t_*+mL-v_2(g)). Then 2^M divides a z_0+b.
  For nonzero evaluation, M-log_2(|a|+|b|)<=log_2(z_0).
  A primitive form has an integer zero only if |a|=1; a primitive
  nonzero constant form has no zero. If kappa=0, the odd factor P-Q
  can instead be omitted throughout the starting expression and pullback.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:20:23Z
---

# Signed return certificates at the original seed

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4150_signed_return_certificates/_proof|_proof]]: Constant weighted deposit columns give an exact original-seed divisibility, with full scalar content and explicit nonvanishing conditions.

***

**Standing.** Author-recorded proof, tier 0.
No independent examination or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) states the exact scope and controls.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/_index|The signed-return argument uses this result
while retaining the original fixed-seed occurrence and height obligations]].
This partial result is not a strictly weaker keystone classification.

## Roadmap

The stated proposition is proved at author standing.
The remaining [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|supply question concerns useful nonzero
forms on one positive integer orbit]], not a stronger verification tier for
this statement.

**How to verify.** Read the [proof](_proof.md).
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence/_index|The shared exact evidence replays the stated
finite witnesses and controls]]. Infinite conclusions rest on the written
argument and are not inferred from finite samples.
